// AI author: Codex (OpenAI). Research direction: Dani Bengl.
#import "../experiments/M02-E05-linear-algebra/passage.typ": passage, alternative
#set document(title: "Contextual transcription of linear algebra", author: ("Codex (OpenAI)",))
#set page(paper: "a4", margin: (x: 40mm, top: 30mm, bottom: 35mm), numbering: "1",
  footer: context align(center, text(size: 9pt, counter(page).display("1"))))
#set text(font: "New Computer Modern", size: 11pt, lang: "en", fill: black, fallback: false, overhang: false)
#set par(justify: true, leading: 0.65em, spacing: 0.65em, first-line-indent: 1em)
#set heading(numbering: "1.1")
#show heading: set par(justify: false, first-line-indent: 0pt)
#show heading: set text(hyphenate: false)
#show heading.where(level: 1): set text(size: 14pt, weight: "bold")
#show heading.where(level: 2): set text(size: 11pt, weight: "bold")
#show math.equation: set text(font: "New Computer Modern Math")
#set math.equation(numbering: "(1)")
#show figure.caption: set text(size: 9pt)
#show figure.caption: set par(justify: false, first-line-indent: 0pt)
#show link: underline
#let experiment = "../experiments/M02-E05-linear-algebra/"
#let comparison = read(experiment + "responses.txt").trim().split("\n\n").slice(1).map(p => {
  let (id, ..lines) = p.split("\n")
  (id: id, speech: lines.join(" "))
})
#let response(id) = comparison.find(r => r.id == id).speech
#let transcript(label, speech) = block(
  width: 100%,
  breakable: false,
  fill: luma(96%),
  stroke: (left: 0.7pt + black),
  inset: (x: 7pt, y: 4.5pt),
  above: 0.5em,
  below: 0.5em,
)[
  #set par(justify: false, first-line-indent: 0pt)
  #strong(label). #speech
]
#let spoken(id, label) = transcript(label, response(id))
#let comparisons(target) = {
  spoken(target + " C0", [#target · C0 · Target alone])
  spoken(target + " C1", [#target · C1 · Local context])
  spoken(target + " C2", [#target · C2 · Full preceding context])
}
#let script(file) = read(experiment + file).trim().split("\n\n").slice(1).map(p => {
  let (id, ..words) = p.split(" ")
  (id: id.trim("."), speech: words.join(" "))
})
#let formula-led = script("formula-led.txt")
#let context-led = script("context-led.txt")
#let source-block(body, keep-with-transcript: true) = block(
  sticky: keep-with-transcript, above: 1em, below: 0.5em,
)[
  #set par(first-line-indent: 0pt)
  #body
]
#let citation(n, url) = link(url)[[#n]]
#let refs = (
  (1, "Mejía-Ramos, Fuller, Weber, Rhoads and Samkoff (2012)", "An assessment model for proof comprehension in undergraduate mathematics. Educational Studies in Mathematics 79, 3–18.", "https://doi.org/10.1007/s10649-011-9349-7", "DOI: 10.1007/s10649-011-9349-7"),
  (2, "Leron (1983)", "Structuring mathematical proofs. American Mathematical Monthly 90, 174–185.", "https://doi.org/10.2307/2975544", "DOI: 10.2307/2975544"),
  (3, "Hodds, Alcock and Inglis (2014)", "Self-explanation training improves proof comprehension. Journal for Research in Mathematics Education 45, 62–101.", "https://doi.org/10.5951/jresematheduc.45.1.0062", "DOI: 10.5951/jresematheduc.45.1.0062"),
  (4, "Duval (2006)", "A cognitive analysis of problems of comprehension in a learning of mathematics. Educational Studies in Mathematics 61, 103–131.", "https://doi.org/10.1007/s10649-006-0400-z", "DOI: 10.1007/s10649-006-0400-z"),
  (5, "Ainsworth (2006)", "DeFT: A conceptual framework for considering learning with multiple representations. Learning and Instruction 16, 183–198.", "https://doi.org/10.1016/j.learninstruc.2006.03.001", "DOI: 10.1016/j.learninstruc.2006.03.001"),
  (6, "Alcock (2012)", "How to Study for a Mathematics Degree. Oxford University Press. ISBN 9780199661329.", "https://blog.oup.com/2013/01/how-to-study-undergraduate-mathematics/", "Publisher-hosted author commentary"),
  (7, "Clinton-Lisell (2023)", "Does reading while listening to text improve comprehension compared to reading only? A systematic review and meta-analysis. Educational Research: Theory and Practice 34, 133–155.", "https://files.eric.ed.gov/fulltext/EJ1403866.pdf", "Open full text (ERIC)"),
  (8, "Jeung, Chandler and Sweller (1997)", "The role of visual indicators in dual sensory mode instruction. Educational Psychology 17, 329–345.", "https://doi.org/10.1080/0144341970170307", "DOI: 10.1080/0144341970170307"),
)
#let cite(n) = citation(n, refs.at(n - 1).at(3))

#align(center)[
  #text(size: 14pt, weight: "bold")[Contextual transcription of linear algebra]
  #v(0.5em)
  An exploratory study of least squares and projection #linebreak()
  Research direction: Dani Bengl #linebreak()
  AI author: Codex (OpenAI) #linebreak()
  29 December 2026
]
#block(inset: (x: 7mm))[
  #set par(first-line-indent: 0pt)
  #align(center)[*Abstract*]
  Can a transcript exploit the order and development of a mathematical argument to help a student read it? We construct a sustained exposition of least squares, orthogonal projection and change of basis. Four expressions are examined with three amounts of preceding context, including a matched alternative in which the identical idempotence equation describes an oblique projection. Two complete narration scripts preserve the sequence of the exposition while adopting different levels of abstraction. The comparisons suggest where literal reconstruction, context grounding and explanation of a proof's purpose each become useful. This is M02-E05, an exploratory authored comparison of 13 short responses and two continuous scripts. The assessment is by their author; independent model and learner evaluation remain pending.
]

= The research problem

Mathematical reading involves recovering the roles of objects and the purpose of each successive statement. An expression such as $P^2=P$ conveys a property of a map; preceding discourse establishes whether it concerns a best approximation, a projection along a chosen complement, or another idempotent operator. A useful spoken passage should carry the information that makes that property meaningful at the current point in the argument.

Mejía-Ramos et al. (2012) propose dimensions of proof comprehension covering statement meanings, inferential links, proof strategy, modular structure and transfer #cite(1). Leron's (1983) hierarchical presentation of proofs draws on structured programming #cite(2). We use these ideas to distinguish local decoding from following a longer argument. Hodds et al. (2014) investigate students' own explanations of proof steps #cite(3). Their #link("https://www.lancaster.ac.uk/~prendivs/accessible/math111/dot3.html")[free training exercises] suggest a practical assessment activity. A transcript could supply selected warrants or prompt a reader to generate them.

Duval (2006) and Ainsworth (2006) investigate conversion and coordination between representations #cite(4) #cite(5). A learner who sees the matrix while listening can use the spoken explanation to connect the algebra with the geometric object. The appropriate amount of detail remains empirical. Alcock's study guide (2012) explicitly addresses mathematical study skills #cite(6). Evidence from reading while listening to ordinary text and dual-sensory geometry instruction motivates controlled tests of listening pace and visual attention #cite(7) #cite(8).

= Experimental material and conditions

The source in Section 3 is an original short chapter. It follows an actual mathematical problem across several changes of representation: a minimization, normal equations, a map, a proof of its properties, a numerical calculation and a basis transformation. The selected targets T1 through T4 are successive points in this discourse.

For each target, the instruction and the displayed source are held fixed. C0 supplies the target alone, C1 supplies the immediately preceding block, and C2 supplies every preceding block. For T3 we also supply a different C2 prefix in @alternative-context. The narration should help a sighted undergraduate follow the target in at most 100 words. The full instruction and the exact textual responses are retained in the experiment record. All inputs and outputs are authored development material. A local Ollama check returned an empty model list; independent provider trials remain pending.

= Source and transcripts: least squares and projection <source>

Read the mathematical source in order, followed by the shaded transcript blocks. The context-led script explains the current step's meaning and role, and the formula-led script supports reconstruction of the notation and computation. At T1–T4, three additional transcript blocks show how the allowed preceding context affects the reading. Each block contains one complete candidate that can be read aloud directly.

#let observations = (
  T1: [
    C0 retains the expression's structure and positive-definiteness argument. C1 connects the equation to the residual condition in S2; C2 recovers the minimization objective of S1 and the meaning of the unknown. In particular, a learner can separate the coefficient vector from the ambient fitted point. The C2 response explains the construction but leaves the exact factor order visible in the displayed formula. If reconstruction with eyes closed were required, that omission would matter.

    The evidence chain has three links: S1 establishes independent spanning columns and the fitting objective, S2 derives orthogonality, and T1 solves the resulting system. The final formula has a computational reading and a role in the minimization proof.
  ],
  T2: [
    C1 already has the map and residual definitions in S3. The longer prefix adds the least-squares origin and the interpretation of the Gram matrix. Here nearby context is adequate for the central geometric meaning. This observation motivates retrieval by mathematical dependency alongside sliding-window context.
  ],
  T3: [
    The local statement S4 establishes the fixed-point property on $U$. The deeper prefix S3 supplies the image condition. Both are used in the justification of idempotence. The full contextual response can therefore connect the algebraic assertion to the completed geometric action. This is a concrete proof dependency, which would be lost if the transcript simply told the learner that the formula meant multiplication twice.
  ],
  T4: [
    The immediate prefix explains the new and old coefficients. The longer prefix identifies $P$ as the least-squares projection, so the equality becomes a statement of invariance under the choice of spanning basis. The transcript must keep the coefficient change separate from the ambient map. A learner can hear why the symbol on the right is the same operator introduced earlier in the exposition.
  ],
)
#let target-equations = (
  T1: [$ A^T A x = A^T b, quad x = (A^T A)^(-1) A^T b. $],
  T2: [$ P^T = P, quad ker(P) = U^perp. $],
  T3: [$ P^2 = P. $],
  T4: [$ y = S^(-1) x, quad B(B^T B)^(-1) B^T = P. $],
)
#for (index, segment) in passage.enumerate() {
  let current = context-led.at(index)
  let reconstruction = formula-led.at(index)
  assert.eq(current.id, reconstruction.id)
  // The numerical source spans several displays, which may flow across a page.
  source-block(segment, keep-with-transcript: current.id != "S5")
  transcript([#current.id · Context-led transcript], current.speech)
  transcript([#current.id · Formula-led transcript], reconstruction.speech)
  if current.id in observations {
    heading(level: 2)[#current.id — context comparison]
    // Repeat the target display without a new equation number for direct comparison.
    block(sticky: true, above: 0.3em, below: 0.3em)[
      #set math.equation(numbering: none)
      #target-equations.at(current.id)
    ]
    comparisons(current.id)
    observations.at(current.id)
  }
}

#figure(
  align(center, block(width: 112mm, height: 36mm)[
    #place(top + left, dx: 8mm, dy: 1mm, [$y in RR^n$])
    #place(top + left, dx: 79mm, dy: 1mm, [$x in RR^n$])
    #place(top + left, dx: 39mm, dy: 27mm, [$p in U subset.eq RR^m$])
    #place(top + left, dx: 32mm, dy: 4mm, line(end: (44mm, 0mm), stroke: 0.6pt))
    #place(top + left, dx: 76mm, dy: 4mm, line(end: (-2.5mm, -1.4mm), stroke: 0.6pt))
    #place(top + left, dx: 76mm, dy: 4mm, line(end: (-2.5mm, 1.4mm), stroke: 0.6pt))
    #place(top + left, dx: 51mm, dy: -1mm, [$S$])
    #place(top + left, dx: 20mm, dy: 9mm, line(end: (20mm, 15mm), stroke: 0.6pt))
    #place(top + left, dx: 40mm, dy: 24mm, line(end: (-3mm, -0.6mm), stroke: 0.6pt))
    #place(top + left, dx: 40mm, dy: 24mm, line(end: (-1.5mm, -2.8mm), stroke: 0.6pt))
    #place(top + left, dx: 25mm, dy: 16mm, [$B$])
    #place(top + left, dx: 89mm, dy: 9mm, line(end: (-20mm, 15mm), stroke: 0.6pt))
    #place(top + left, dx: 69mm, dy: 24mm, line(end: (3mm, -0.6mm), stroke: 0.6pt))
    #place(top + left, dx: 69mm, dy: 24mm, line(end: (1.5mm, -2.8mm), stroke: 0.6pt))
    #place(top + left, dx: 83mm, dy: 16mm, [$A$])
  ]),
  caption: [The two representations of the same fitted vector. The upper arrow changes coefficients, and both downward arrows form the ambient vector. The paths agree because $B=A S$.],
)

= Matched context substitution <alternative-context>

To make the role of context explicit, replace the preceding exposition of T3 with the following independent passage. S4 and the target are held verbatim. The plane is the same numerical plane used in S5 of the original exposition. This matched condition has one transcript, immediately after T3.

#for (index, segment) in alternative.enumerate() {
  if index == alternative.len() - 1 {
    source-block(segment)
  } else {
    block(above: 0.7em, below: 0.7em)[
      #set par(first-line-indent: 0pt)
      #segment
    ]
  }
}
#spoken("T3 C2 alternative", [T3 · C2 · Alternative preceding context])

For the input $b=(2,1,0)^T$ from S5, the orthogonal projection is $p=(5/3,4/3,1/3)^T$. The alternative map sends it to $q=(2,1,1)^T$, so its residual is $(0,0,-1)^T$. This follows by direct multiplication with the alternative matrix. The distance to $p$ has squared value $1/3$, whereas the distance to $q$ has squared value $1$. Both maps are idempotent. The nearest-point claim is licensed only by the Euclidean orthogonal projection context.

#figure(
  align(center, block(width: 105mm, height: 48mm)[
    #place(top + left, dx: 9mm, dy: 37mm, line(end: (88mm, 0mm), stroke: 0.6pt))
    #place(top + left, dx: 35mm, dy: 10mm, line(end: (0mm, 27mm), stroke: 0.8pt))
    #place(top + left, dx: 35mm, dy: 10mm, line(end: (38.18mm, 27mm), stroke: (paint: black, thickness: 0.8pt, dash: "dashed")))
    #place(top + left, dx: 35mm, dy: 33mm, line(end: (4mm, 0mm), stroke: 0.5pt))
    #place(top + left, dx: 39mm, dy: 33mm, line(end: (0mm, 4mm), stroke: 0.5pt))
    #place(top + left, dx: 33.8mm, dy: 8.8mm, circle(radius: 1.2mm, fill: black))
    #place(top + left, dx: 33.8mm, dy: 35.8mm, circle(radius: 1.2mm, fill: black))
    #place(top + left, dx: 71.98mm, dy: 35.8mm, circle(radius: 1.2mm, fill: black))
    #place(top + left, dx: 31mm, dy: 1mm, [$b$])
    #place(top + left, dx: 30mm, dy: 40mm, [$p$])
    #place(top + left, dx: 71mm, dy: 40mm, [$q$])
    #place(top + left, dx: 4mm, dy: 20mm, [$b-p$])
    #place(top + left, dx: 61mm, dy: 16mm, [$b-q$])
    #place(top + left, dx: 91mm, dy: 39mm, [$U$])
  ]),
  caption: [Cross-section through the input and its two projections. The horizontal line lies in the plane $U$. The solid segment is perpendicular to $U$; the dashed segment is parallel to the chosen complementary direction. The lengths are proportional to the calculated residuals.],
)

= What changes in the transcript?

The following retrospective author review records the strongest semantic content explicitly voiced in each condition. Full arithmetic reconstruction often requires an additional reading goal. The comparison concerns the availability of context-dependent information and the actual candidate text; it supplies no statistical estimate of model quality.

#block(breakable: false)[
  #set par(justify: false, first-line-indent: 0pt)
  #table(
    columns: (10mm, 40mm, 40mm, 40mm),
    stroke: none, inset: 4pt,
    table.hline(),
    table.header([*ID*], [*C0 Target*], [*C1 Local*], [*C2 Prefix*]),
    table.hline(),
    [T1], [Solve system; inverse justification], [Residual condition; normal equations], [Unique fit; coordinates versus ambient vector],
    [T2], [Symmetry and kernel], [Nearest point and orthogonal residual], [Least-squares origin; Gram matrix],
    [T3], [Idempotence], [Fixed points; missing image warrant flagged], [Image and fixed points; orthogonal projection],
    [T4], [Inverse and factors], [Relating coordinate lists], [Invariance of the fitted point and map],
    table.hline(),
  )
]

The retrospective claim audit records 7 of 16 selected units explicitly expressed with C0, 11 with C1, and 16 with C2. These counts describe the authored readings, including deliberate deferrals where the context was insufficient. They do not estimate independent model performance. The arithmetic check also verifies the example fit, both projection matrices and the basis transformation using exact rational arithmetic.

We can now distinguish three sources of context: definitions that ground the symbols, dependencies that supply the proof warrants, and discourse goals that explain why the statement matters. A context window containing every previous word is one baseline. A dependency-aware approach could carry forward the current problem, active assumptions, map definitions and verified claims. S3 is important for T3 even though it is separated by other statements.

= Evaluation beyond isolated equation reading

A useful evaluation should ask learners to do mathematics with the source and transcript. We propose three classes of tasks, each with a concrete expected answer for this chapter.

*Grounding.* Explain what $x$, $p$ and $r$ represent and their dimensions for the numerical fit. The expected answer is two coefficients, a three-dimensional fitted vector and a three-dimensional residual. Ask why the matrix being inverted exists. Column independence implies strict positive definiteness of the Gram matrix.

*Proof comprehension.* Justify idempotence using two earlier claims. Its image lies in $U$ and every vector of $U$ is fixed. Then ask whether idempotence alone implies orthogonality, using the alternative projection. The expected answer is negative, with the complement or nonsymmetric matrix as evidence.

*Transfer.* If instead $S=mat(2,0;0,1)$, predict the new coefficients and fitted vector before calculating. The answer is $y=(1/6,4/3)^T$, with the same $p$. This prompt requires the learner to transfer the coordinate-change argument to a new basis.

The source-equivalent and context-led readings could be compared with equal study time, matched prior knowledge, and a separate condition requiring students to generate their own explanations. An independent reviewer should assess the transcripts' mathematical fidelity before measuring learner responses. For a sighted reader, the availability of the displayed formula is a key experimental condition.

= References

#for (n, author, detail, url, label) in refs {
  block(breakable: false, above: 0.6em, below: 0.6em)[
    #set par(first-line-indent: 0pt)
    [#n] #author. #detail #linebreak()
    #link(url)[#label]
  ]
}
