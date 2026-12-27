// Authored smoke-test harness by Codex (OpenAI). Upstream lexicon by Pavel Ievlev.
const { trySpeakSimpleFormula } = require("./upstream/lexicon.js");
const cases = [
  { id: "index", expression: "x_n", context: "Let [F] denote the nth term." },
  { id: "limit", expression: "x_n → x", context: "We have [F] as n grows." },
  { id: "complexity", expression: "O(n log n)", context: "The running time is [F]." },
  { id: "bars-set", expression: "|A|", context: "A is a finite set. Its size is [F]." },
  { id: "bars-matrix", expression: "|A|", context: "A is a square matrix. Its determinant is [F]." },
  { id: "bars-scalar", expression: "|A|", context: "A is a real number. Its absolute value is [F]." },
  { id: "prime", expression: "f'", context: "We defined [F] to be the derivative of f." },
  { id: "prime-alternate", expression: "f'", context: "We defined [F] to be a second map distinct from f." },
  { id: "projection", expression: "V=ker(T)⊕im(T)", kind: "display", context: "T is a projection." },
  { id: "quantifier", expression: "∀x∃y x≤y", kind: "display", context: "The variables range over the real numbers." },
  { id: "norm", expression: "‖x‖", context: "The Euclidean norm is [F]." }
];
const results = cases.flatMap(example => ["en", "de"].map(language => {
  const result = trySpeakSimpleFormula({
    kind: example.kind || "inline",
    styledText: example.expression,
    context: example.context
  }, {stylePreset: "natural", extraInstructions: language === "de" ? "Speak in German" : ""});
  return {...example, language, status: result === null ? "deferred_to_vision" : "transcribed", result};
}));
console.log(JSON.stringify({
  attribution: "Codex (OpenAI), harness and cases; Pavel Ievlev, upstream lexicon",
  upstream: "ievlevpn/zotero-tts-for-math@v0.2.13", node: process.version, results
}, null, 2));
