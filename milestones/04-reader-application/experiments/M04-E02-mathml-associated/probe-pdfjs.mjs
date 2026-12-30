// AI author: Codex (OpenAI). Test structure and attachment APIs, independent of GUI/AT.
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
const expected = e11.results.find(row => row.id === "average").raw_text.match(/^Equation (?:one|two)\. .+$/gm);
assert.equal(expected.length, 2);
const names = ["equation-1.mml", "equation-2.mml"];
const xml = await Promise.all(names.map(name => readFile(join(here, name), "utf8")));

async function extract(path) {
  const data = new Uint8Array(await readFile(path));
  const doc = await getDocument({ data, isEvalSupported: false, verbosity: 0 }).promise;
  try {
    assert.equal(doc.numPages, 1);
    const page = await doc.getPage(1);
    const tree = await page.getStructTree();
    const content = await page.getTextContent();
    const formulas = [];
    function walk(node) {
      if (node.role === "Formula") formulas.push(node);
      for (const child of node.children || []) walk(child);
    }
    walk(tree);
    const attachments = await doc.getAttachments();
    return { text: content.items.map(item => item.str).join(" "),
      formulas, attachments };
  } finally {
    await doc.destroy();
  }
}

console.log("Standalone PDF.js", version);
const original = await extract(source);
assert.equal(original.formulas.length, 2);
assert.ok(original.formulas.every(formula => formula.mathML === undefined));
for (const filename of ["mathml-associated.pdf", "mathml-with-alt.pdf"]) {
  const result = await extract(join(here, filename));
  assert.equal(result.text, original.text);
  assert.deepEqual(result.formulas.map(formula => formula.mathML), xml);
  // Cloning renumbers the page object, while retaining ordered content IDs.
  const childIds = formulas => formulas.map(formula => formula.children.map(child =>
    [child.type, child.id.replace(/^p\d+R_/, "")]));
  assert.deepEqual(childIds(result.formulas), childIds(original.formulas));
  assert.deepEqual(result.formulas.map(formula => formula.alt),
    filename === "mathml-with-alt.pdf" ? expected : [undefined, undefined]);
  assert.deepEqual(Object.keys(result.attachments).sort(), names);
  names.forEach((name, index) => {
    assert.equal(result.attachments[name].filename, name);
    assert.equal(new TextDecoder().decode(result.attachments[name].content), xml[index]);
  });
  console.log(filename, "2 Formula.mathML values and 2 attachments match; text and child references retained;",
    result.formulas.filter(formula => formula.alt).length, "Formula.alt values.");
}
