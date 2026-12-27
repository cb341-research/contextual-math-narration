"""Common-input benchmark. AI author: Codex (OpenAI)."""
import argparse
from collections import defaultdict
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import platform
import re
import statistics
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from core.verbalizer import contextual, literal

ATTRIBUTION = 'AI author: Codex (OpenAI)'


def probe(row):
    """Targeted lexical probes, insufficient to establish semantic accuracy."""
    case = row['case_id']
    en = row['language'] == 'en'
    text = row['transcript'].casefold()
    checks = []
    if row['status'] != 'ok':
        return checks

    def check(name, pattern):
        checks.append({'probe': name, 'outcome': 'pass' if re.search(pattern, text) else 'fail', 'pattern': pattern})

    if case in ('c01', 'c03'):
        check('explicit kernel', r'\bkernel\b' if en else r'\bkern\b')
        check('explicit image', r'\bimage\b' if en else r'\bbild\b')
        if case == 'c01':
            check('explicit direct sum', r'\bdirect sum\b' if en else r'\bdirekte summe\b')
    if case in ('c04', 'c05', 'c06', 'c07'):
        patterns = {
            'c04': r'\b(?:cardinality|elements?)\b' if en else r'\b(?:mächtigkeit|kardinalität|elemente)\b',
            'c05': r'\bdeterminant\b' if en else r'\bdeterminante\b',
            'c06': r'\babsolute ?value\b' if en else r'\b(?:absolutbetrag|betrag)\b',
            'c07': r'\b(?:ambiguous|ambiguity|unclear|unspecified)\b' if en else r'\b(?:mehrdeutig|unklar|unbestimmt|mehrdeutigkeit)\b',
        }
        check('document-appropriate bar interpretation or explicit ambiguity', patterns[case])
    if case in ('c08', 'c09'):
        quantifiers = ((r'for all|for every|every', r'there (?:exists|is)|some') if en else
                       (r'für alle|für jedes|jedes', r'es (?:gibt|existiert)|mindestens ein'))
        universal, existential = quantifiers
        if case == 'c08':
            check('universal before existential', f'(?:{universal}).*(?:{existential})')
        else:
            negation = r'not|no' if en else r'nicht|kein'
            check('negation, existential, universal order', f'(?:{negation}).*(?:{existential}).*(?:{universal})')
    if case == 'c11':
        check('distinct values', r'\b(?:distinct|unique|duplicates?)\b' if en else r'\b(?:unterschiedlichen?|einzigartig\w*|duplikate)\b')
        check('first occurrence order', r'\b(?:first occurrence|original order|insertion order)\b' if en else r'\b(?:ersten auftretens|ursprünglichen reihenfolge|einfügereihenfolge)\b')
    return checks


def independent_rows(corpus, sre_rows):
    structural = {(row['case_id'], row['language']): row['transcript'] for row in sre_rows
                  if row['method'] == 'sre-mathspeak' and row['status'] == 'ok'}
    results = []
    for item in corpus['cases']:
        for language in ('en', 'de'):
            source = item['input'].get('text_de', item['input']['text']) if language == 'de' else item['input']['text']
            localized_input = dict(item, input=dict(item['input'], text=source))
            base = {'case_id': item['id'], 'language': language, 'status': 'ok'}
            start = time.perf_counter_ns()
            transcript = literal(source, language)
            results.append(dict(base, scope='none', method='literal', transcript=transcript,
                                elapsed_ms=(time.perf_counter_ns() - start) / 1e6))
            for scope in ('none', 'neighbor', 'prior'):
                start = time.perf_counter_ns()
                transcript, decision = contextual(localized_input, language, scope, structural.get((item['id'], language)))
                results.append(dict(base, scope=scope, method='contextual', transcript=transcript,
                                    decision=decision, elapsed_ms=(time.perf_counter_ns() - start) / 1e6))
    return results


def summarize(results):
    groups = defaultdict(list)
    for row in results:
        groups[(row['method'], row['language'], row['scope'])].append(row)
    summary = []
    for (method, language, scope), rows in sorted(groups.items()):
        emitted = [row for row in rows if row['status'] == 'ok']
        times = [row['elapsed_ms'] for row in emitted if row.get('elapsed_ms') is not None]
        checks = [check for row in emitted for check in row['checks']]
        summary.append({'method': method, 'language': language, 'scope': scope, 'count': len(rows),
                        'ok': len(emitted), 'unsupported': sum(row['status'] == 'unsupported' for row in rows),
                        'error': sum(row['status'] == 'error' for row in rows),
                        'median_words': statistics.median(row['words'] for row in emitted) if emitted else None,
                        'median_elapsed_ms': statistics.median(times) if times else None,
                        'probe_pass': sum(check['outcome'] == 'pass' for check in checks), 'probe_total': len(checks)})
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--no-sre', action='store_true')
    parser.add_argument('--include-ollama', action='store_true', help='Merge existing model outputs; does not run a model')
    options = parser.parse_args()
    corpus_path = ROOT / 'corpus/cases.json'
    corpus_raw = corpus_path.read_bytes()
    corpus = json.loads(corpus_raw)
    sre_rows = []
    status = 'not run'
    if not options.no_sre:
        command = ['node', str(ROOT / 'reproductions/speech-rule-engine/run.mjs'), str(corpus_path)]
        try:
            run = subprocess.run(command, check=True, capture_output=True, text=True, cwd=ROOT)
            sre_data = json.loads(run.stdout)
            (ROOT / 'benchmarks/sre-results.json').write_text(json.dumps(sre_data, ensure_ascii=False, indent=2) + '\n')
            sre_rows = sre_data['results']
            status = 'run'
        except (OSError, subprocess.CalledProcessError, ValueError) as exc:
            raise SystemExit(f'SRE failed: {exc}. Set up pinned dependencies or pass --no-sre.')
    results = independent_rows(corpus, sre_rows) + sre_rows
    if options.include_ollama:
        path = ROOT / 'benchmarks/ollama-results.json'
        results.extend(json.loads(path.read_text())['results'])
    for row in results:
        row['words'] = len(row['transcript'].split())
        row['checks'] = probe(row)
    data = {'attribution': ATTRIBUTION, 'created_utc': datetime.now(timezone.utc).isoformat(),
            'corpus_sha256': hashlib.sha256(corpus_raw).hexdigest(), 'methods': {'sre': status},
            'environment': {'python': platform.python_version(), 'architecture': platform.machine(),
                            'macos': platform.mac_ver()[0], 'node': subprocess.getoutput('node --version')},
            'metric_notes': {'status': 'ok = transcript emitted, regardless of semantic quality',
                             'words': 'Whitespace-separated token count',
                             'elapsed_ms': 'Wall-clock invocation; SRE setup/extraction measured separately; contextual fallback uses already generated SRE output; Ollama is HTTP end-to-end generation',
                             'checks': 'Targeted lexical probes; pass/fail does not establish semantic accuracy',
                             'scope': 'none = no preceding text; neighbor = immediately preceding; prior = prior definitions + neighboring prose'},
            'results': results, 'summary': summarize(results)}
    (ROOT / 'benchmarks/results.json').write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
    print(f"Recorded {len(results)} attempted outputs ({sum(x['status']=='ok' for x in results)} emitted), {len(corpus['cases'])} cases")


if __name__ == '__main__':
    main()
