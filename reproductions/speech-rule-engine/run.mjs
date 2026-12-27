/* AI author: Codex (OpenAI). Local TeX → MathML → SRE experiment. */
import fs from 'node:fs';
import {performance} from 'node:perf_hooks';
import sre from 'speech-rule-engine';
import {mathjax} from 'mathjax-full/js/mathjax.js';
import {TeX} from 'mathjax-full/js/input/tex.js';
import 'mathjax-full/js/input/tex/ams/AmsConfiguration.js';
import {liteAdaptor} from 'mathjax-full/js/adaptors/liteAdaptor.js';
import {RegisterHTMLHandler} from 'mathjax-full/js/handlers/html.js';
import {SerializedMmlVisitor} from 'mathjax-full/js/core/MmlTree/SerializedMmlVisitor.js';
RegisterHTMLHandler(liteAdaptor());
const doc = mathjax.document('', {InputJax: new TeX({packages: ['base', 'ams']})});
const visitor = new SerializedMmlVisitor();
const corpus = JSON.parse(fs.readFileSync(process.argv[2] ?? '../../corpus/cases.json'));
const results = [];
for (const language of ['en', 'de']) {
  for (const domain of ['mathspeak', 'clearspeak']) {
    const method = `sre-${domain}`;
    const setupStart = performance.now();
    const style = 'default';
    await sre.setupEngine({locale: language, domain, style, modality: 'speech', markup: 'none'});
    await sre.engineReady();
    const setup_ms = performance.now() - setupStart;
    for (const item of corpus.cases) {
      const base = {case_id: item.id, language, method, scope: 'none', setup_ms, style};
      if (item.input.format !== 'latex') {
        results.push({...base, status: 'unsupported', transcript: '', reason: `Requires standalone LaTeX; got ${item.input.format}`});
        continue;
      }
      let mathml = '';
      const start = performance.now();
      try {
        const root = doc.convert(item.input.text, {end: 20});
        mathml = visitor.visitTree(root);
        if (/<merror\b/.test(mathml)) throw new Error('MathJax produced merror');
        const extraction_ms = performance.now() - start;
        const speechStart = performance.now();
        const transcript = sre.toSpeech(mathml);
        const elapsed_ms = performance.now() - speechStart;
        results.push({...base, status: transcript ? 'ok' : 'error', transcript, mathml, extraction_ms, elapsed_ms});
      } catch (error) {
        results.push({...base, status: 'error', transcript: '', extraction_ms: performance.now() - start, mathml, reason: String(error)});
      }
    }
  }
}
console.log(JSON.stringify({attribution: 'AI author: Codex (OpenAI)', version: {mathjax: '3.2.2', sre: '4.1.6'}, results}, null, 2));
