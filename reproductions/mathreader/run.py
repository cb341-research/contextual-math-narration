"""Run pinned upstream MathReader splitter, T5 and chunker on local corpus. AI author: Codex (OpenAI)."""
import argparse
import ast
import hashlib
import json
from pathlib import Path
import re
import tempfile
import time

REVISION = '1faeb6ddde2d2eccd05a78ffbec8fafc054169b6'
SOURCE_SHA256 = '13c936401759ec39d88b6a00e580aa5f500b85271e02f070595861897a7b94ec'
MODEL_REVISION = '49d71c2d8c7649b17e2f5afcbd3bdd5360ce8b2f'
MODEL_SHA256 = '631b2c4c2e1ff3e7d7b8d956a8574f5bb0bb988c132a7e44a5d284a2762b0cdc'


def load_functions(path):
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != SOURCE_SHA256:
        raise ValueError('MathReader source SHA-256 does not match pinned revision')
    tree = ast.parse(raw, filename=str(path))
    names = {'T5_inference', 'postprocessing_T5', 'extract_text_and_latex', 'process_latex_in_list', 'split_sentence_into_chunks'}
    nodes = [node for node in tree.body if (isinstance(node, ast.FunctionDef) and node.name in names)
             or (isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name) and node.targets[0].id == 'latex_pattern')]
    assert len(nodes) == len(names) + 1
    scope = {'re': re}
    exec(compile(ast.Module(body=nodes, type_ignores=[]), str(path), 'exec'), scope)
    return scope


def setup_t5(scope, model_dir):
    import torch
    import transformers
    from transformers import T5ForConditionalGeneration, T5Tokenizer

    model_hash = hashlib.sha256((model_dir / 'model.safetensors').read_bytes()).hexdigest()
    if model_hash != MODEL_SHA256:
        raise ValueError('Model weights do not match pinned SHA-256')
    torch.set_num_threads(2)
    start = time.perf_counter()
    scope['device'] = torch.device('cpu')
    scope['tokenizer'] = T5Tokenizer.from_pretrained(model_dir, local_files_only=True)
    scope['model'] = T5ForConditionalGeneration.from_pretrained(model_dir, local_files_only=True, use_safetensors=True)
    scope['model'].to(scope['device'])
    scope['model'].eval()
    return {'torch': torch.__version__, 'transformers': transformers.__version__, 'device': 'cpu', 'threads': 2,
            'model_revision': MODEL_REVISION, 'weights_sha256': model_hash,
            'model_setup_ms': (time.perf_counter()-start)*1000}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', type=Path, required=True)
    parser.add_argument('--model-dir', type=Path, help='Pinned local safetensors checkpoint; omit to run splitter/chunker and postprocessing only')
    parser.add_argument('--corpus', type=Path, default=Path('corpus/cases.json'))
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--cases', nargs='+', default=['c01','c03','c04','c05','c06','c07','c08','c10','c12'])
    args = parser.parse_args()
    scope = load_functions(args.source)
    corpus_bytes = args.corpus.read_bytes()
    corpus = json.loads(corpus_bytes)
    result = {'attribution': 'AI author: Codex (OpenAI)', 'source_revision': REVISION, 'source_sha256': SOURCE_SHA256,
              'corpus_sha256': hashlib.sha256(corpus_bytes).hexdigest(),
              'mode': 'upstream functions, real pinned T5' if args.model_dir else 'upstream functions, T5 not run', 'results': [], 'edge_cases': []}
    if args.model_dir:
        result['runtime'] = setup_t5(scope, args.model_dir)
    extract = scope['extract_text_and_latex']
    chunk = scope['split_sentence_into_chunks']
    original_inference = scope['T5_inference']
    calls = []

    def traced_inference(text, model, tokenizer):
        start = time.perf_counter()
        raw = original_inference(text, model, tokenizer)
        calls.append({'formula_input': text, 'decoded_with_special_tokens': raw,
                      'elapsed_ms': (time.perf_counter()-start)*1000})
        return raw

    scope['T5_inference'] = traced_inference
    with tempfile.TemporaryDirectory(prefix='mathreader-mmd-') as scratch:
        mmd = Path(scratch)/'case.mmd'
        for case in corpus['cases']:
            if case['id'] not in args.cases or case['input']['format'] != 'latex':
                continue
            scopes = ['none','prior'] if case['id'] in ('c04','c05','c06','c07') else ['prior']
            for context_scope in scopes:
                preceding = '\n'.join((case['context']['prior']['en'],case['context']['neighboring']['en'])) if context_scope == 'prior' else ''
                document = preceding + '\n' + r'\(' + case['input']['text'] + r'\)'
                mmd.write_text(document)
                start = time.perf_counter()
                segments = extract(mmd)
                row = {'case_id': case['id'], 'language': 'en', 'scope': context_scope, 'mmd_input': document,
                       'split_segments': segments, 'split_ms': (time.perf_counter()-start)*1000,
                       'formula_segment_count': sum(bool(re.match(scope['latex_pattern'], segment)) for segment in segments)}
                if args.model_dir:
                    calls.clear()
                    start = time.perf_counter()
                    spoken = scope['process_latex_in_list'](segments)
                    row['translation_ms'] = (time.perf_counter()-start)*1000
                    row['model_calls'] = calls.copy()
                    row['segments_after_translation'] = spoken
                    # Exactly the upstream post-join cleanup, applied in our wrapper.
                    joined = ' '.join(spoken).replace('\n\n','   ').replace('*',' ').replace('#',' ').replace('_','')
                    row['chunks'] = chunk(joined)
                    row['status'] = 'ok' if calls and any(spoken[i].strip() for i,s in enumerate(segments) if re.match(scope['latex_pattern'],s)) else 'error'
                else:
                    row['status'] = 'split_only'
                result['results'].append(row)
                print(case['id'], context_scope, row['status'], flush=True)
                args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n')
        probes = [('inline',r'Before \(x=3\) after.'), ('display',r'Before \[x=3\] after.'),
                  ('multiline','Before \\[x=3\n+y\\] after.'),('dollar-delimited','Before $x=3$ after.'),
                  ('tex-environment',r'Before \begin{equation}x=3\end{equation} after.')]
        for name, text in probes:
            mmd.write_text(text)
            segments=extract(mmd)
            result['edge_cases'].append({'probe': name,'mmd_input': text,'segments': segments,
                                         'formula_segment_count':sum(bool(re.match(scope['latex_pattern'],s)) for s in segments)})
    result['postprocessing_probes']=[{'input':text,'result':scope['postprocessing_T5'](text)} for text in
                                    ('<pad> x equals three</s>','x equals three','<pad> x equals three')]
    result['chunking_probe']={'input':'For every real number x there exists a real number y greater than x.',
                             'chunks':chunk('For every real number x there exists a real number y greater than x.')}
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n')


if __name__ == '__main__':
    main()
