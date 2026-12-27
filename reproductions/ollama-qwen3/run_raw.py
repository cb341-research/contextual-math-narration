"""Local-only Qwen3 raw ChatML recovery pilot. AI author: Codex (OpenAI)."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile
import time
import urllib.request

ROOT = Path(__file__).resolve().parents[2]
HOST = 'http://127.0.0.1:11435'
MODEL = 'qwen3:4b'
OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}))
PROMPT = '''/no_think
Write a spoken mathematical or technical transcript in {language}. Preserve every claim, condition, quantifier scope, operation and logical dependency. Use supplied preceding context to resolve ambiguous notation. If a symbol is ambiguous, explicitly retain its notation and state the ambiguity. Do not infer new mathematical assumptions. Return only the transcript, without commentary, markdown or reasoning.
Preceding context:
{context}
Source ({format}):
{source}'''


def request(path, data=None, timeout=30):
    payload = json.dumps(data).encode() if data is not None else None
    req = urllib.request.Request(HOST + path, data=payload, headers={'Content-Type': 'application/json'})
    return OPENER.open(req, timeout=timeout)


RAW_CHATML = "<|im_start|>user\n{user}<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\nTranscript: "


def generate(item, language, scope):
    context = '\n'.join([item['context']['prior'][language], item['context']['neighboring'][language]]) if scope == 'prior' else ''
    prompt = PROMPT.format(language='English' if language == 'en' else 'Swiss Standard German',
                           context=context or '(none)', format=item['input']['format'],
                           source=item['input'].get('text_de', item['input']['text']) if language == 'de' else item['input']['text'])
    prompt = RAW_CHATML.format(user=prompt)
    base = {'case_id': item['id'], 'language': language, 'scope': scope, 'method': 'ollama-qwen3-4b-raw', 'prompt': prompt}
    start = time.perf_counter()
    parts = []
    first_token_ms = None
    final = {}
    try:
        payload = {'model': MODEL, 'prompt': prompt, 'stream': True, 'raw': True,
                   'options': {'temperature': 0, 'seed': 42, 'num_predict': 120, 'num_ctx': 2048, 'stop': ['<|im_end|>', '<|im_start|>']}, 'keep_alive': '5m'}
        with request('/api/generate', payload, timeout=90) as stream:
            for line in stream:
                final = json.loads(line)
                if final.get('error'):
                    raise RuntimeError(final['error'])
                piece = final.get('response', '')
                if piece and first_token_ms is None:
                    first_token_ms = (time.perf_counter() - start) * 1000
                parts.append(piece)
        if not final.get('done'):
            raise RuntimeError('Stream ended before done')
        transcript = ''.join(parts).strip()
        reason = final.get('done_reason')
        transport_status = 'ok' if transcript and reason == 'stop' else 'error'
        has_format_error = ('</think>' in transcript or '<think>' in transcript or 'Explanation:' in transcript)
        status = 'ok' if transport_status == 'ok' and not has_format_error else 'error'
        validation = ('format_error' if transport_status == 'ok' and has_format_error else
                      'incomplete_generation' if transport_status == 'error' else 'accepted_interface')
        return dict(base, status=status, transport_status=transport_status, validation=validation,
                    transcript=transcript, elapsed_ms=(time.perf_counter()-start)*1000,
                    first_token_ms=first_token_ms, done_reason=reason,
                    model_metrics={name: final.get(name) for name in ('total_duration','load_duration','prompt_eval_count','prompt_eval_duration','eval_count','eval_duration')})
    except Exception as exc:
        return dict(base, status='error', transcript=''.join(parts).strip(), elapsed_ms=(time.perf_counter()-start)*1000,
                    first_token_ms=first_token_ms, reason=str(exc))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--start-server', action='store_true', help='Start/stop isolated loopback-only server; never pull models')
    parser.add_argument('--corpus', default=str(ROOT / 'corpus/cases.json'))
    parser.add_argument('--cases', nargs='+', default=['c04', 'c06'])
    parser.add_argument('--scopes', nargs='+', default=['none', 'prior'], choices=['none', 'prior'])
    parser.add_argument('--languages', nargs='+', default=['en', 'de'], choices=['en', 'de'])
    parser.add_argument('--output', default=str(ROOT / 'benchmarks/ollama-raw-results.json'))
    args = parser.parse_args()
    output = Path(args.output).resolve()
    corpus_bytes = Path(args.corpus).read_bytes()
    corpus = json.loads(corpus_bytes)
    result = {'attribution': 'AI author: Codex (OpenAI)', 'model': MODEL, 'endpoint': HOST,
              'corpus_sha256': hashlib.sha256(corpus_bytes).hexdigest(), 'prompt_template': PROMPT, 'raw_chatml_template': RAW_CHATML,
              'options': {'raw':True,'temperature':0,'seed':42,'num_predict':120,'num_ctx':2048,'stop':['<|im_end|>','<|im_start|>']}, 'results': []}
    server = None
    with tempfile.TemporaryDirectory(prefix='contextual-ollama-') as scratch:
        try:
            if args.start_server:
                env = dict(os.environ, OLLAMA_HOST='127.0.0.1:11435', OLLAMA_NO_CLOUD='1', OLLAMA_TMPDIR=scratch)
                log = Path(scratch) / 'server.log'
                with log.open('wb') as stream:
                    server = subprocess.Popen(['ollama', 'serve'], env=env, stdout=stream, stderr=subprocess.STDOUT)
                for _ in range(60):
                    try:
                        with request('/api/version', timeout=1) as response:
                            result['runtime'] = json.load(response)
                        break
                    except OSError:
                        if server.poll() is not None:
                            raise RuntimeError('Local server stopped: ' + log.read_text(errors='replace')[-3000:])
                        time.sleep(.5)
                else:
                    raise RuntimeError('Local server did not respond within 30 seconds')
            with request('/api/tags') as response:
                models = json.load(response)['models']
            matches = [model for model in models if model['name'] == MODEL]
            if not matches:
                raise RuntimeError(f'{MODEL} missing; no model download attempted')
            result['model_metadata'] = matches[0]
            for item in corpus['cases']:
                if item['id'] not in args.cases:
                    continue
                for language in args.languages:
                    for scope in args.scopes:
                        row = generate(item, language, scope)
                        result['results'].append(row)
                        print(item['id'], language, scope, row['status'], row.get('done_reason'), flush=True)
                        output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
        except Exception as exc:
            result['error'] = str(exc)
            print(result['error'])
        finally:
            if server is not None and server.poll() is None:
                server.terminate()
                try:
                    server.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    server.kill()
            output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')


if __name__ == '__main__':
    main()
