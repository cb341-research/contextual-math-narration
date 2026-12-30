// AI author: Codex (OpenAI). The spoken strings are read from actual E08 results.
#import "/docs/templates/academic-article.typ": academic-article, article-title, abstract, reading-row, reading-rule
#show: academic-article.with(title: "Structural speech and algebraic structure sense")

#let data = json("results.json")
#let record(id) = data.cases.find(r => r.id == id)
#let formulas = (
  quadratic: [$ x = frac(-b plus.minus sqrt(b^2 - 4 a c), 2 a) $],
  "figure-a": [$ 1 - frac(1,n+2) - lr((1-frac(1,n+2))) = frac(1,110) $],
  "figure-c": [$ 1-frac(1,n+3)-1+frac(1,n+3)=frac(1,72) $],
  "figure-y": [$ lr((frac(1,4)-frac(x,x-1))) - x=6+lr((frac(1,4)-frac(x,x-1))) $],
  "figure-x": [$ frac(1,4)-frac(x,x-1)-x=5+lr((frac(1,4)-frac(x,x-1))) $],
  "bars-unresolved": [$ abs(A)=3 $],
  "bars-set": [$ abs(A)=3 $],
  "bars-matrix": [$ abs(A)=3 $],
)
#let paper = "https://doi.org/10.1007/s10649-025-10394-0"
#let demo = "https://daisy.github.io/MathCATDemo/"
#let comparison(id, label, reader-context: none, comment: none) = {
  let r = record(id)
  block(width: 100%, sticky: true, above: 1em, below: 0.5em)[
    #heading(level: 2, numbering: none, label)
    #if reader-context != none { reader-context }
    #align(center, formulas.at(id))
    #align(center, text(size: 9pt, r.source))
  ]
  reading-rule(sticky: true)
  for output in r.engine_outputs {
    reading-row(output.style, output.transcript, spoken: true)
  }
  reading-row("Reader-aware", r.authored_reading, spoken: true)
  if r.optional_hint != none {
    reading-row("Optional hint", r.optional_hint)
  }
  // Analytical prose is formatted as math where symbolic expressions occur.
  if comment != none { reading-row("Assessment", comment) }
  reading-rule()
}

#article-title(
  [Structural speech and algebraic structure sense],
  subtitle: [MathCAT as a baseline for contextual mathematical transcription],
  credits: [Dani Bengl (research direction) #linebreak()
    Codex (OpenAI) (AI author) #linebreak()
    M02-E08 · 30 December 2026],
)
#abstract[
  We evaluate MathCAT 0.7.2 on eight prepared MathML inputs using two speech
  styles, including a quadratic formula, four algebraic equations from Maffia,
  Manolino and Miragliotta (2025), and three matched probes of ambiguous notation.
  All sixteen calls succeeded. We compare engine speech, authored reconstruction
  and optional mathematical guidance. PDF acquisition, live language-model
  realization and learner evaluation remain untested.
]

= Method and reading objectives

The same structured input was rendered with SimpleSpeak and ClearSpeak in English
at their default settings. The transcriptions below are verbatim engine outputs,
including pronunciation spellings, numerical digits and punctuation. Reader-aware
readings and hints were authored independently for comparison. The cases illustrate
information that can be delivered by the engine, evidence needed for semantic
grounding, and the influence of a declared mathematical task. The exact MathML and
recorded outputs are retained in #link("results.json")[the experiment data].

= Nested mathematical structure

The #link(demo)[official MathCAT demo] begins with the quadratic formula. The reader
profile in this example requests explicit grouping, audio-only reconstruction and
beginning-algebra vocabulary.

#comparison(
  "quadratic", [Quadratic formula],
  reader-context: [Declared context. The coefficients $a$, $b$ and $c$ are real, with
    $a != 0$.],
  comment: [SimpleSpeak explicitly delimits the root and fraction. ClearSpeak names
    the numerator and denominator. Pronunciation spellings such as “eigh” need a
    text-realization policy for prose. The discriminant condition is a derived
    claim in the declared real-number context.],
)

= Algebraic structure sense

#link(paper)[Maffia, Manolino and Miragliotta (2025)], pp. 66–75, examine one
experienced blind solver using editable LaTeX and speech. Their Figure 1 displays
LaTeX, Lambda code and conventional notation. The participant uses an overview,
selective rereading and algebraic manipulation to recognize useful substructures.
Figure 2 supplies the equation-solving tasks.

For the following four cases, the declared profile is an audio-only reader with
beginning-algebra familiarity who wishes to reconstruct the expression independently
with explicit grouping. Hints are available on request. The order follows Figure 1.

#comparison(
  "figure-a", [Equation A],
  comment: [The two repeated quantities cancel for $n != -2$. The equation would
    require $0 = frac(1,110)$ and has no solution. Disclosing the conclusion would
    change the independent-solving task.],
)
#comparison(
  "figure-c", [Equation C],
  comment: [Recognizing opposite terms requires algebraic structure sense. For
    $n != -3$, cancellation gives $0 = frac(1,72)$, so no solution exists.],
)
#comparison(
  "figure-y", [Equation Y],
  comment: [Provided $x != 1$, subtracting the repeated grouped quantity from both
    sides gives $-x=6$, hence $x=-6$. Explicit parentheses make the group apparent.],
)
#comparison(
  "figure-x", [Equation X],
  comment: [The first expression has no enclosing parentheses around its repeated
    group. Recognizing the equivalent additive structure is an algebraic judgment.
    For $x != 1$, it gives $-x=5$, hence $x=-5$.],
)

= Context-dependent notation

A formula can have the same visible representation while carrying different
meanings. The following matched conditions preserve the displayed expression and
change preceding evidence and explicit MathML intent. The reader requests a concise,
audio-only semantic reading.

#comparison(
  "bars-unresolved", [Unresolved meaning],
  reader-context: [No preceding mathematical definition. Mathematical familiarity is
    unspecified.],
  comment: [Both styles commit to the determinant. The source provides insufficient
    evidence to establish this interpretation.],
)
#comparison(
  "bars-set", [Set context],
  reader-context: [Earlier statement. $A$ is a finite set. Declared familiarity:
    beginning algebra. Explicit MathML intent: cardinality.],
  comment: [The preceding definition licenses cardinality. The annotation is authored
    ground truth; automatic intent inference remains untested.],
)
#comparison(
  "bars-matrix", [Matrix context],
  reader-context: [Earlier statement. $A$ is a square matrix and the bars denote its
    determinant. Declared familiarity: linear algebra. Explicit MathML intent:
    determinant.],
  comment: [The preceding definition licenses the determinant interpretation.],
)

= Implications for document-to-text

A validated MathML expression can be sent directly to the local MathCAT adapter.
Prior context supplies evidence for notation, hypotheses and intended use. The
declared reader task determines whether to render structural boundaries, explain
meaning, or provide a cue to a useful transformation. An automated semantic check
must establish that any derived claims and meaning commitments are justified.
Editorial realization can use adjacent prose to avoid repeated explanation and
improve reading flow. The experiment establishes the performance of the structural
stage on these fixtures. Evaluation of the wider contextual pipeline and the
learning benefit of optional hints remains open.

= References

Maffia, A., Manolino, C., and Miragliotta, E. (2025). There is more to algebra
than meets the eye: the case of blindness. _Educational Studies in Mathematics_,
119(1), 63–77. #link(paper)[DOI: 10.1007/s10649-025-10394-0].

Soiffer, N., and MathCAT contributors. MathCAT, version 0.7.2.
#link("https://crates.io/crates/mathcat/0.7.2")[Pinned engine release].
#link("https://daisy.github.io/MathCAT/users.html")[User guide].

#link("README.md")[Experiment record] · #link("index.html")[Interactive comparison]
