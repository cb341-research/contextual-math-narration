"""Pinned upstream FormulaSpeech demux and lexical WER probes. AI author: Codex (OpenAI)."""
import argparse
import ast
import hashlib
import json
from pathlib import Path
import re
import time
from typing import List, Tuple

REVISION = '8d6d9aac1f1f3990de46b2d918b3c25430f27931'
SOURCES = {'evaluation/utils.py': '427c414b9536e0f8a4b4d9729f4339c8657eab0bb94b439bdcb885aac303f70e',
           'inference/inference.py': 'b6ec029c57730868ff4a59fc6cff0a14b5819456a5922529151b2c98da22e302'}


def checked_tree(source_root, name):
    raw = (source_root / name).read_bytes()
    if hashlib.sha256(raw).hexdigest() != SOURCES[name]:
        raise ValueError(f'Unverified source: {name}')
    return ast.parse(raw, filename=name)


def load_functions(source_root):
    utils = checked_tree(source_root, 'evaluation/utils.py')
    inference = checked_tree(source_root, 'inference/inference.py')
    names = {'normalize_text','compute_wer','_levenshtein_distance'}
    functions = [n for n in utils.body if isinstance(n,ast.FunctionDef) and n.name in names]
    cls = next(n for n in inference.body if isinstance(n,ast.ClassDef) and n.name=='FormulaSpeechInference')
    demux = next(n for n in cls.body if isinstance(n,ast.FunctionDef) and n.name=='extract_audio_tokens')
    scope = {'re':re, 'List':List, 'Tuple':Tuple}
    assert len(functions) == len(names)
    exec(compile(ast.Module(body=functions+[demux],type_ignores=[]),'pinned source functions','exec'),scope)
    return scope


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source-root',type=Path,required=True)
    parser.add_argument('--corpus',type=Path,default=Path('corpus/cases.json'))
    parser.add_argument('--baseline',type=Path,default=Path('benchmarks/results.json'))
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    scope=load_functions(args.source_root)
    demux=scope['extract_audio_tokens']
    wer=scope['compute_wer']
    norm=scope['normalize_text']
    corpus_bytes=args.corpus.read_bytes()
    corpus=json.loads(corpus_bytes)
    baseline_bytes=args.baseline.read_bytes()
    baseline=json.loads(baseline_bytes)
    corpus_hash=hashlib.sha256(corpus_bytes).hexdigest()
    if baseline['corpus_sha256'] != corpus_hash:
        raise ValueError('Corpus/baseline hash mismatch')
    baseline_rows={(r['case_id'],r['language'],r['method'],r['scope']):r for r in baseline['results'] if r['status']=='ok'}
    result={'attribution':'AI author: Codex (OpenAI)','source_revision':REVISION,'source_hashes':SOURCES,
            'corpus_sha256':corpus_hash,'baseline_sha256':hashlib.sha256(baseline_bytes).hexdigest(),
            'mode':'pinned pure upstream functions on synthetic token markers and existing explicit transcripts; no model generation, token decoding, audio or ASR',
            'demux_results':[],'transcript_metric_results':[],'metric_edge_cases':[]}
    for case in corpus['cases']:
        if case['id'] not in ('c01','c04','c05','c06','c07','c08','c09','c10','c12','c17'):
            continue
        for language in ('en','de'):
            reference=case['references'][language]['contextual']
            words=reference.split()
            marker='<|audio_10|>'
            stream=words[0]+' '+marker+' '+' '.join(words[1:])+' <|audio_21|>'
            start=time.perf_counter()
            text,tokens=demux(None,stream)
            elapsed=(time.perf_counter()-start)*1000
            result['demux_results'].append({'case_id':case['id'],'language':language,'reference':reference,
                                          'synthetic_interleaved_input':stream,'clean_text':text,'audio_tokens':tokens,
                                          'elapsed_ms':elapsed,'token_order_preserved':tokens==[marker,'<|audio_21|>'],
                                          'word_boundaries_preserved':text==reference,
                                          'wer_on_demux_text':wer(reference,text,'en')})
            for method,context in [('literal','none'),('sre-mathspeak','none'),('sre-clearspeak','none'),('contextual','none'),('contextual','prior')]:
                row=baseline_rows.get((case['id'],language,method,context))
                if not row:
                    continue
                hypothesis=row['transcript']
                start=time.perf_counter()
                score=wer(reference,hypothesis,'en')
                result['transcript_metric_results'].append({'case_id':case['id'],'language':language,'method':method,'scope':context,
                    'reference':reference,'hypothesis':hypothesis,'upstream_wer':score,
                    'elapsed_ms':(time.perf_counter()-start)*1000,
                    'warning':'lexical difference between authored and candidate transcripts, not observed speech or fidelity; de uses English-style normalization outside upstream supported ASR languages'})
    probes=[('symbol-loss','|A| = 3','A = 3'),('negation-loss','There does not exist a largest real number.','There does exist a largest real number.'),
            ('equivalent-paraphrase','The cardinality of A is equal to three.','A contains three elements.'),
            ('capped-insertions','three','three extra extra extra extra'),('german-symbol-loss','|A| ist 3','A ist 3')]
    for name,reference,hypothesis in probes:
        result['metric_edge_cases'].append({'probe':name,'reference':reference,'hypothesis':hypothesis,
                                           'normalized_reference':norm(reference,'en'),'normalized_hypothesis':norm(hypothesis,'en'),
                                           'wer':wer(reference,hypothesis,'en')})
    args.output.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print('demux:',len(result['demux_results']),'transcript metric rows:',len(result['transcript_metric_results']),'edge:',len(result['metric_edge_cases']))


if __name__=='__main__':
    main()
