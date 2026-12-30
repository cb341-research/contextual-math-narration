// AI author: Codex (OpenAI). Standalone Mozilla PDF.js extraction/API probe.
// This tests the library's document API, not Firefox, Zotero or an actual AT.
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const moduleName = process.argv[2]
  ? pathToFileURL(resolve(process.argv[2])).href
  : "pdfjs-dist/legacy/build/pdf.mjs";
const { getDocument, version } = await import(moduleName);
const m02 = resolve(here, "../../../02-math-to-text/experiments");
const source = join(m02, "M02-E06-reader-aware-pipeline/source.pdf");
const e11 = JSON.parse(await readFile(join(m02, "M02-E11-whole-document-baseline/results.json"), "utf8"));
const average = e11.results.find(result => result.id === "average");
const expected = average.raw_text.match(/^Equation (?:one|two)\. .+$/gm);
assert.equal(expected.length, 2);

async function extract(path) {
  const data = new Uint8Array(await readFile(path));
  const task = getDocument({ data, isEvalSupported: false, verbosity: 0 });
  const doc = await task.promise;
  try {
    assert.equal(doc.numPages, 1);
    const page = await doc.getPage(1);
    const content = await page.getTextContent();
    const tree = await page.getStructTree();
    const annotations = await page.getAnnotations({ intent: "display" });
    const nodes = [];
    function walk(node) {
      nodes.push(node);
      for (const child of node.children || []) {
        walk(child);
      }
    }
    walk(tree);
    return {
      text: content.items.map(item => item.str).join(" ").replace(/\s+/g, " ").trim(),
      nodes,
      annotations,
    };
  } finally {
    await doc.destroy();
  }
}

const baseline = await extract(source);
console.log("Standalone PDF.js", version);
for (const filename of [
  "formula-alt.pdf",
  "span-actualtext.pdf",
  "tag-span-actualtext.pdf",
  "click-to-reveal.pdf",
  "shadow-negative.pdf",
]) {
  const result = await extract(join(here, filename));
  const count = expected.map(body => result.text.split(body).length - 1);
  assert.deepEqual(count, filename === "shadow-negative.pdf" ? [1, 1] : [0, 0]);
  assert.equal(result.nodes.filter(node => node.role === "Formula").length, 2);
  if (filename === "shadow-negative.pdf") {
    assert.equal(result.text, [baseline.text, ...expected].join(" "));
  } else {
    assert.equal(result.text, baseline.text);
  }

  const formulaAlt = result.nodes.filter(node => node.role === "Formula" && node.alt).map(node => node.alt);
  const spanAlt = result.nodes.filter(node => node.role === "Span" && node.alt).map(node => node.alt);
  const highlights = result.annotations.filter(annotation => annotation.subtype === "Highlight");
  const popups = result.annotations.filter(annotation => annotation.subtype === "Popup");
  assert.deepEqual(formulaAlt, filename === "formula-alt.pdf" ? expected : []);
  assert.deepEqual(spanAlt, filename === "tag-span-actualtext.pdf" ? expected : []);
  assert.deepEqual(highlights.map(annotation => annotation.contentsObj.str), filename === "click-to-reveal.pdf" ? expected : []);
  assert.deepEqual(popups.map(annotation => annotation.contentsObj.str), filename === "click-to-reveal.pdf" ? expected : []);
  console.log(filename, "text occurrence counts", count,
    "Formula a11y descriptions", formulaAlt.length, "Span a11y descriptions", spanAlt.length,
    "Highlight/Popup", highlights.length, popups.length);
}
