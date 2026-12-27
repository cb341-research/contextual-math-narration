"""PDF text extraction probe. AI author: Codex (OpenAI)."""
import hashlib
import json
from pathlib import Path
import subprocess
import time
import unicodedata

HERE = Path(__file__).resolve().parent


def run(*args):
    return subprocess.run(args, cwd=HERE, check=True, capture_output=True, text=True)


start = time.perf_counter()
run('typst', 'compile', 'sample.typ', 'sample.pdf')
compile_ms = (time.perf_counter() - start) * 1000
outputs = []
for mode, flags in [('plain', []), ('layout', ['-layout']), ('raw', ['-raw'])]:
    start = time.perf_counter()
    text = run('pdftotext', *flags, 'sample.pdf', '-').stdout
    elapsed_ms = (time.perf_counter() - start) * 1000
    (HERE / f'{mode}.txt').write_text(text)
    normalized = unicodedata.normalize('NFKC', text)
    outputs.append({'mode': mode, 'elapsed_ms': elapsed_ms, 'output': f'{mode}.txt',
                    'direct_sum_glyph_present': '⊕' in text,
                    'quantifiers_present': '∀' in text and '∃' in text,
                    'explicit_fraction_separator_present': '/' in normalized or '⁄' in normalized})

result = {'attribution': 'AI author: Codex (OpenAI)', 'pdf_sha256': hashlib.sha256((HERE / 'sample.pdf').read_bytes()).hexdigest(),
          'typst': run('typst', '--version').stdout.strip(), 'poppler': run('pdftotext','-v').stderr.splitlines()[0],
          'compile_ms': compile_ms, 'outputs': outputs}
(HERE / 'extraction-results.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps(result, indent=2))
