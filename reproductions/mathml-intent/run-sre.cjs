/* AI author: Codex (OpenAI). Native SRE preference and MathML intent smoke test. */
const fs = require('node:fs');
const { createRequire } = require('node:module');
const path = require('node:path');
const { performance } = require('node:perf_hooks');
const requireBaseline = createRequire(path.join(__dirname, '../speech-rule-engine/package.json'));
const sre = requireBaseline('speech-rule-engine');
const version = requireBaseline('speech-rule-engine/package.json').version;
const { cases } = JSON.parse(fs.readFileSync(path.join(__dirname, 'fixtures.json'), 'utf8'));

async function main() {
  const results = [];
  const configurations = [
    { style: 'default', fixtures: cases },
    { style: 'AbsoluteValue_Cardinality', fixtures: [cases[0]] },
    { style: 'AbsoluteValue_Determinant', fixtures: [cases[0]] },
  ];
  for (const language of ['en', 'de']) {
    for (const { style, fixtures } of configurations) {
      const started = performance.now();
      await sre.setupEngine({ locale: language, domain: 'clearspeak', style, modality: 'speech', markup: 'none' });
      await sre.engineReady();
      const setup_ms = performance.now() - started;
      for (const fixture of fixtures) {
        const begin = performance.now();
        const base = { engine: 'sre', version, language, style, case_id: fixture.id, setup_ms };
        try {
          const transcript = sre.toSpeech(fixture.mathml);
          results.push({ ...base, transcript, elapsed_ms: performance.now() - begin, status: transcript ? 'ok' : 'error' });
        } catch (error) {
          results.push({ ...base, transcript: '', elapsed_ms: performance.now() - begin, status: 'error', error: String(error) });
        }
      }
    }
  }
  console.log(JSON.stringify({ attribution: 'Codex (OpenAI), AI author', runtime: process.version, version, results }, null, 2));
}

main().catch(error => { console.error(error); process.exitCode = 1; });
