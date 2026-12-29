// AI author: Codex (OpenAI). Research direction and article reference: Dani Bengl.
#set document(title: "Transcription as a tool for reading mathematics", author: ("Codex (OpenAI)",))
#set page(paper: "a4", margin: (x: 40mm, top: 30mm, bottom: 35mm), numbering: "1",
  footer: context align(center, text(size: 9pt, counter(page).display("1"))))
#set text(font: "New Computer Modern", size: 11pt, lang: "en", fill: black, fallback: false, overhang: false)
#set par(justify: true, leading: 0.65em, spacing: 0.65em, first-line-indent: 1em)
#set heading(numbering: "1.1")
#show heading: set par(justify: false)
#show heading: set text(hyphenate: false)
#show heading.where(level: 1): set text(size: 14pt, weight: "bold")
#show heading.where(level: 2): set text(size: 11pt, weight: "bold")
#show math.equation: set text(font: "New Computer Modern Math")
#set math.equation(numbering: "(1)")
#set raw(theme: none)
#show raw: set text(font: "DejaVu Sans Mono", size: 9pt, fallback: false)
#show figure.caption: set text(size: 9pt)
#show figure.caption: set par(justify: false, first-line-indent: 0pt)
#set figure(supplement: [Figure], numbering: "1")
#show link: set text(fill: black)
#let atlas = json("examples.json")
#let source(c) = atlas.cases.find(item => item.id == c).source
#let diagram(path) = {
  let svg = read(path).replace(regex("<text[^>]*>AI-authored figure · Codex \\(OpenAI\\)</text>"), "")
  image(bytes(svg), format: "svg", width: 100%)
}
#let reading(goal, script, use) = block(breakable: false, above: 0.45em, below: 0.45em)[
  #set par(first-line-indent: 0pt)
  #v(0.3em)
  #strong(goal). “#script” #use
]
#let node(body) = block(width: 100%, stroke: 0.5pt, inset: 4pt, align(center, body))

#align(center)[
  #text(size: 14pt, weight: "bold")[Transcription as a tool for reading mathematics]
  #v(0.65em)
  Research direction: Dani Bengl #linebreak()
  AI author: Codex (OpenAI) #linebreak()
  29 December 2026
]
#v(0.5em)
#block(inset: (x: 7mm))[
  #set par(first-line-indent: 0pt)
  #align(center)[*Abstract*]
  Mathematical documents communicate through formulas, prose, diagrams, proofs and algorithms. A linear transcript can restate the source, expose its structure, or support a specific act of mathematical reading. We develop a task-based account of these possibilities, informed by research on representation conversion, proof comprehension, self-explanation and multimedia learning. Nine worked cases illustrate what a learner might need to hear, how the reading changes with the task, and how its usefulness could be tested. The cases include original material, a supplied proof diagram, and selected formulas from a supplied research article. The proposed learning objectives and transcripts are development material for M02. No new learner study or provider performance measurements have been collected.
]

= Introduction

A student who hears a mathematical formula read aloud may still need to make sense of its notation, recover its computational structure, relate it to a preceding definition, or discover why the author places it at that particular point in a proof. A different student may already know the formula and want to recover a technique or refresh a theorem before an exercise. The usefulness of a transcript therefore depends on what the reader is trying to accomplish.

For example, consider the equation

$ M' = P^(-1) M P. $ <eq-basis>

An account of the order of multiplication helps reconstruct the expression. An account of the two coordinate systems explains its meaning. A worked example allows a student to execute the map. A question about why the inverse occurs activates conceptual reasoning. All four can help the same reader at different moments. Sections 3 and 4 develop such readings with explicit source assumptions and concrete learner tasks.

The research aim is to investigate when a task-directed transcript enables a sighted university mathematics learner to work more effectively with the document. An exact reading remains useful when a listener needs an independently reconstructible representation. A visual guide can exploit continued access to the original formula or figure. A teaching intervention may add examples, questions or warranted explanations; these additions should be identifiable so that a listener can distinguish the document's claims from the study aid.

== Scope and provenance

The existing M02 development collection contains #atlas.cases.len() families and #atlas.cases.map(c => c.candidates.len()).sum() bilingual candidate readings, with definitions, evidence and mathematical counterparts. It provides the source examples A01, S01, G01, G03, G04, G09, G13 and P03 used below. The original candidate data, including diagnostic controls, remain available for benchmarking. This paper concentrates on candidate readings with a plausible learning purpose. Illustrations and prompts in this paper are original AI-authored proposals.

The research article supplied by Dani Bengl, _A $C^1$ Counterexample to the Entropy Conjecture_ (OpenAI, 25 September 2026), serves as a layout reference and as the source for @sec-article. Its selected equations and preceding explanations were inspected locally; the paper's proposed mathematical result has not been independently verified in this project. The supplied change-of-basis and proof-tree images remain preserved as original sources. The latter is a crop matching Dani Bengl's _Exploring notations for proofs_.

= Mathematical reading as a learned activity

== Representation and mathematical language

Duval distinguishes operations performed within a representational system from changes between representational systems @duval2006registers. A verbal explanation of a symbolic expression is an instance of the latter. Ainsworth's multiple-representation framework considers how different representations can supply complementary information, help constrain interpretation, or contribute to integrated understanding @ainsworth2006deft. In our setting, a learner may see a diagram while hearing a description that selects a particular relationship. The relationship between these representations is part of the instructional task.

Pimm's _Speaking Mathematically_ examines classroom mathematics as linguistic communication, including mathematical talk, the register of mathematics and the syntax of written forms @pimm1987speaking. Its chapters 4 and 6–8 are especially relevant starting points for studying why a string of notation cannot always be spoken as ordinary prose. The ETS _Guidelines for Test Readers_ give practical procedures for verbal grouping, complex fractions, distinguishing letter case and connecting equation labels to defined symbols @etsmathreading. The NCAM mathematical image-description guidelines supply corresponding procedures for graphs, diagrams, geometry and expressions @ncam2026mathdescriptions. These training resources make human source description a concrete skill to study.

== Proof reading and explanatory levels

A particularly relevant model describes proof comprehension at both the statement level and the level of the entire argument @mejiaramos2012proofcomprehension. Its dimensions include understanding mathematical terms, the roles of particular statements, the inferential connections between them, the principal idea of a proof, the organization of major stages, the deployment of a method elsewhere, and its relationship to examples. These dimensions suggest different possible objectives for narration. A description that permits reconstruction of individual inferences and a brief explanation of the proof strategy may answer different assessment questions.

Weber and Mejía-Ramos interviewed nine research mathematicians about reading published proofs @weber2011proofreading. Their account describes detailed and modular reading and emphasizes interest in obtaining insight and reusable techniques. Leron's proposal for hierarchical proof presentation explicitly draws inspiration from structured programming @leron1983structuredproofs. It offers a close precedent for a reader being able to move between a proof overview and its local justifications.

There is also empirical work on how students can acquire these skills. Hodds, Alcock and Inglis investigated instruction in generating explanations that link steps of a proof @hodds2014selfexplanation. Their three experiments reported improved comprehension after the training; the first reports an effect size of $d = 0.95$. The associated free #link("https://www.lancaster.ac.uk/~prendivs/accessible/math111/dot3.html")[self-explanation exercises] provide an unusually concrete teaching resource. Students practice explaining the logical connections themselves. A generated question that asks a student to identify the warrant for a step may therefore be a useful hypothesis for a reader tool. Supplying the warrant immediately and prompting the learner to derive it are distinct instructional conditions.

== Study strategies and programming

Alcock's _How to Study for a Mathematics Degree_ is a mathematics-specific study guide centered on the transition to abstract undergraduate study @alcock2012mathdegree. Schwer's freely available guide proposes staged reading, working through definitions and reasoning, making examples, and reflecting on understanding @schwer2026readingmath. Both motivate offering different kinds of support at different points in the reader's study process. A transcript can make a reading pass easier to initiate, while an example or a retrieval question can give the learner something active to do.

The parallel with programming is particularly explicit. Aalto University's introductory programming course includes a module on predicting what code will do, tracing state and control flow, and explaining behaviour in ordinary language @aalto2026programreading. Hermans's _The Programmer's Brain_ offers a practical text on the cognitive processes involved in reading and understanding code @hermans2021programmersbrain. Program comprehension consequently provides an additional source of teaching techniques: identify a contract, trace a small input, explain an invariant, test a boundary, and compare implementations. @sec-algorithm applies these techniques to a short search algorithm.

== Evidence about reading and listening together

The benefits of simultaneous reading and listening should be treated as an empirical question for mathematical material. Clinton-Lisell's meta-analysis of 30 studies involving 1,945 participants reports a small overall comprehension effect ($g = 0.18$) and an uncertain effect in self-paced conditions ($g = 0.06$ with a 95 per cent confidence interval from $-0.07$ to $0.19$) @clintonlisell2023readinglistening. This primarily concerns ordinary text. It leaves open the effect of hearing mathematical explanation while studying a symbolic representation.

A more directly related study by Jeung, Chandler and Sweller reports that the success of combining audio with visual geometry material depends on the visual search required, with synchronized visual indicators important under high-search conditions @jeung1997visualindicators. Leung, Low and Sweller's research on learning from words and equations, consulted at abstract level, suggests that notation familiarity and redundant verbal elaboration can change the relative instructional value of a verbal or equation-based format @leung1997equationswords. These studies motivate varying the learner's prior knowledge, the amount of explanation and the availability of source-linked cues. They also motivate a compact transcript option and learner-controlled pauses.

= What a transcription can help a learner do

A narration policy should answer three questions before generating text. What does the source establish? What does the learner presently want to accomplish? Which information must the learner be able to recover from the available representation? In particular, a visual cue such as “follow the lower branch” has a different function from a complete verbal description that permits the branch to be redrawn.

We propose the following reading objectives as starting categories for M02. The categories are task descriptions, and a reading can serve several of them. Their relevance and relative value require observation of learners.

#block[
#set par(justify: false, first-line-indent: 0pt)
#set text(hyphenate: false)
#table(
  columns: (38mm, 92mm),
  inset: (x: 3pt, y: 3pt),
  align: left + horizon,
  stroke: (x: none, y: none),
  table.hline(), table.header([*Reading objective*], [*Example of the corresponding task*]), table.hline(),
  [Orientation], [Identify the document section's goal and the role of the displayed object.],
  [Notation grounding], [Identify the object, operation, units, domain and local definitions of its symbols.],
  [Reconstruction], [Recover grouping, indices, branch conditions, arrows or table values.],
  [Visual guidance], [Find the relevant location and follow an informative visual path.],
  [Semantic interpretation], [State the mathematical claim or relationship in ordinary language.],
  [Execution], [Perform a calculation, follow an algorithm or predict a state change.],
  [Justification], [Identify the reason a step follows, and the assumptions on which it depends.],
  [Illustration], [Work through a small example, boundary case or a different representation.],
  [Organization], [Explain how the parts of a construction or proof contribute to the goal.],
  [Application and transfer], [Select a method and apply it to a related problem.],
  [Retrieval and reflection], [Recall a definition, explain a step independently, or check what remains unclear.],
  table.hline(),
)
]

For each objective we distinguish the evidence available to the transformation from the presentation style. A source-equivalent reading expresses the source's meanings, including established conditions. A source-linked guide can make an explicit mathematical relationship or location salient. A labelled illustration can introduce a small new instance or equivalent representation. A learner prompt asks the listener to produce an explanation or answer. The last two are instructional activities layered over a transcript; they have their own fidelity and usefulness checks.

One model of a study session is a sequence of reading passes. First, map the document and identify the claim. During detailed reading, synchronize selected explanations with the formulas and figures. After a proof or worked problem, ask the learner to reconstruct a claim from memory or reuse a technique. A student who already knows a definition can skip its explanation. Another student can ask for a precise definition or a concrete example. The following cases make these choices explicit.

= Worked examples of useful readings

== Reading an inverse symbol (A01)

Suppose the preceding text declares a bijection $f: X arrow.r Y$ and the current expression is

$ f^(-1)(y), quad y in Y. $ <eq-inverse>

An inverse symbol is particularly useful for distinguishing the intended mathematical operation from the way it is pronounced. The preceding bijection determines the inverse-function meaning. Another document might establish a reciprocal or preimage convention, so the transformation must locate the relevant definition before elaborating the symbol.

#reading([Notation grounding], [$f$ is a bijection from $X$ to $Y$. The inverse function takes an element of $Y$ back to its unique original element in $X$.], [Use this when a learner has forgotten the direction and domain of the inverse.])
#reading([Semantic reading], [The unique element of $X$ whose image under $f$ is $y$.], [Use this when the learner already recognizes the symbol and needs its meaning in the argument.])
#reading([Worked illustration], [For a separate example, take the function $t$ maps to twice $t$ plus one on the real numbers. The inverse at seven asks which input produced seven. That input is three.], [This is an introduced example; it makes inverse evaluation concrete. The learner can check it by computing the forward map at three.])
#reading([Concept contrast], [The inverse function undoes a mapping. The reciprocal, by comparison, takes one divided by a function value. A preimage of a set collects all points mapped into that set.], [Present this only as an explicit terminology comparison when the learner wants to distinguish the conventions.])
#reading([Retrieval prompt], [Look away from the formula. Which set does the inverse function take its inputs from, and what makes its output unique?], [The expected answer identifies $Y$ and the bijection. A learner should answer before replaying the explanation.])

A transcription system can offer an unresolved structural reading when the notation has no established convention. Under the stipulated bijection, however, a semantic reading is valuable because the symbol can be replaced by a meaningful mathematical claim. A reconstruction test could ask the reader to write $f^(-1)(y)$; a meaning test would instead ask for the defining relation $f(x)=y$ and uniqueness of $x$.

== Nested fractions and working memory (S01)

Let $x,y,z in RR$ with $y,z != 0$. Consider

$ f(x,y,z) = frac(1 + frac(x,y), z). $ <eq-fraction>

A long verbal string can lose the grouping encoded by two fraction bars. A detailed audio-only description can preserve the grouping. A sighted learner can instead use a selective spatial cue to identify the outer structure. A procedure can order the arithmetic operations. These are all useful transformations of the same source.

#reading([Exact reconstruction], [A fraction with numerator one plus the fraction with numerator $x$ and denominator $y$, and outer denominator $z$. Both $y$ and $z$ must be nonzero.], [Use when the learner wants to write the expression from speech alone. The test is reconstruction of both denominators and the conditions.])
#reading([Visual guidance], [Look at the longer fraction bar. Everything above it is the numerator; the smaller fraction appears inside that numerator. The single symbol below the longer bar divides the entire numerator.], [Use while the diagram is visible. The learner points at the two fraction bars and identifies the outer denominator.])
#reading([Procedure], [First divide $x$ by $y$. Add one to that result. Finally divide the whole result by $z$.], [Use when the learner wants order of operations rather than a symbolic inventory.])
#reading([Chunked reading], [Call the inner quotient $u$. The rest of the expression is one plus $u$, all divided by $z$.], [Introduces a temporary variable for an equivalent computation. The learner can reconstruct the original formula by substituting the inner quotient back for $u$.])
#reading([Worked illustration], [For an example with inputs six, three and three: the inner quotient is two, the numerator becomes three, and the full fraction evaluates to one.], [This makes each computational stage observable with concrete values.])
#reading([Hypothesis check], [Before evaluating, check both denominators. If either is zero, the displayed definition does not specify a real value.], [Use when the learner is reasoning about the domain. Ask which values cannot be used as the second and third inputs.])

The original M01 extraction fixture lost explicit fraction delimiters. A transcript generated from that flattened representation must flag the unavailable grouping. The useful teaching additions above require the full structured source. The exact and procedure readings could be compared in a learner-paced task that measures numerator reconstruction and computational accuracy separately.

== Visualizing a function (G03)

The function in @fig-square is defined on $[-2,2]$ by $y=x^2$. The figure simultaneously displays its general shape, symmetry, extremum and rates of change. Each may be the most relevant feature for a different mathematical question.

#figure(diagram("figures/square-plot.svg"), caption: [The graph of the square function on the stated domain.]) <fig-square>

#reading([Spatial overview], [The horizontal axis represents input. The vertical axis represents the square of that input. The graph descends from the left to its lowest point at the origin and rises on the right.], [This orients the learner to the display and its axes.])
#reading([Pattern-focused guide], [Compare points equally far from zero on the two sides. Their heights match. This is the even symmetry of the square function.], [Use in a lesson about even functions. The reader can test the symmetry by choosing inputs negative one and positive one.])
#reading([Local concept], [At the origin the function attains its minimum value, zero. Moving away from the origin in either direction gives a nonnegative and eventually larger squared value.], [Use when discussing minima and monotonicity on subintervals.])
#reading([Translate representation], [The equal heights at opposite inputs express the identity that squaring a number and squaring its negative give the same result.], [Use to relate the drawn symmetry to the symbolic statement $f(-x)=f(x)$.])
#reading([Transfer prompt], [Imagine moving the same parabola two units upwards. Which properties of the previous graph would still hold, and what would the new minimum be?], [The learner considers $x^2+2$ on the same domain. Even symmetry remains, and the minimum becomes two. This is an explicit variation of the source.])

Each reading has a distinct target. A high-level shape description can support orientation, an axis-by-axis description can support reconstruction, and a relationship-focused description can aid concept formation. An author’s teaching emphasis is often unavailable; the learner's selected question supplies a practical focus.

== Following the arrows of a coordinate transformation (G01)

@eq-basis relates two coordinate matrices of the same linear transformation. The supplied diagram is redrawn in @fig-basis. The starting point is a vector whose coordinates are expressed in the new basis; multiplication by $P$ converts those coordinates to the standard basis. Multiplication by $M$ executes the map there, and multiplication by $P^(-1)$ converts back.

#figure(block(width: 100%)[
  #set par(justify: false, first-line-indent: 0pt)
  #grid(columns: (45mm, 40mm, 45mm), align: center + horizon, row-gutter: 4pt,
    node[Vector in #linebreak() new basis], [Multiply by $P$ #linebreak() $arrow.r.long$], node[Vector in #linebreak() standard basis],
    [Multiply by #linebreak() $M' = P^(-1) M P$ #linebreak() $arrow.b$], [], [Multiply by $M$ #linebreak() $arrow.b$],
    node[Transformed in #linebreak() new basis], [Multiply by $P^(-1)$ #linebreak() $arrow.l.long$], node[Transformed in #linebreak() standard basis],
  )
], caption: [Change of basis, redrawn from the supplied visual source.]) <fig-basis>

#reading([Guided navigation], [Start in the upper-left box. Follow the upper horizontal arrow, then the right-hand vertical arrow, then the lower arrow back to the left. The endpoint is also reached by the direct vertical arrow on the left.], [The purpose is to direct visual attention to the graph topology and the two routes.])
#reading([Operational reading], [Convert from new coordinates to standard coordinates. Apply the transformation in standard coordinates. Convert the transformed vector back into the new basis.], [This can be used as a checklist while performing a calculation.])
#reading([Conceptual reading], [The coordinate matrix changes because the coordinate system changes. Both routes describe the same underlying linear transformation, applied to the same vector.], [This expresses the commutative relationship without requiring the reader to hold every arrow label in memory.])
#reading([Explanation of composition], [When multiplying a column vector by a product of matrices, apply the factors from right to left. The rightmost matrix $P$ acts first, the middle matrix $M$ acts second, and the inverse of $P$ acts last.], [Use when the ambiguity is the relation between the written product order and execution order.])

For a worked example, choose

$ P=mat(2,0;0,1), quad M=mat(1,1;0,1). $

An introduced numeric reading might say: “Take the new-basis coordinate vector with entries one and two. Multiplying by $P$ gives entries two and two. Applying $M$ gives four and two. Returning to the new basis gives two and two.” The equivalent direct matrix is

$ M'=mat(1,1/2;0,1). $

A transfer question is to ask the reader to repeat the calculation with a different initial vector. A conceptual check asks why the inverse of $P$ is needed and which transformation is being represented. The explicit narrative path is useful for a sighted learner; the matrix equation still supplies precise mathematical notation for the calculation. The actual author’s intended emphasis in the original supplied image is unknown.

== Reading a proof at different scales (G04)

The proof-tree crop in @fig-proof shows the reverse inclusion in set distributivity and takes the forward inclusion as the other premise of equality introduction. The forward derivation lies outside the crop. Its ultimate equality is

$ A inter (B union C) = (A inter B) union (A inter C). $ <eq-distribution>

#figure(image("sources/proof-tree-user.png", width: 100%), caption: [Original supplied proof-tree crop from the set-distributivity proof.]) <fig-proof>

This example is closely related to the proof comprehension dimensions of @mejiaramos2012proofcomprehension. The listener may want the statement, proof strategy, branch dependencies or justifications. A tree communicates parallel branches simultaneously. A speech sequence must establish which assumptions are active and when each branch returns to the shared conclusion.

#reading([Overall statement], [The intersection of $A$ with the union of $B$ and $C$ equals the union of the two intersections.], [A short reminder for a learner who already knows the theorem.])
#reading([Proof roadmap], [Prove that each side is contained in the other. The displayed reverse direction starts from membership in the union of two intersections and treats the two possible cases separately. Both cases produce membership in the left-hand set.], [This communicates the proof organization and the role of the cropped argument.])
#reading([Local reasoning], [In the first branch, the assumed element belongs to both $A$ and $B$. Membership in $B$ implies membership in the union of $B$ and $C$. Combining this with membership in $A$ establishes membership in the left-hand intersection.], [Use to work through the justification of a single branch.])
#reading([Parallel pattern], [The second branch repeats the same pattern using $C$. Look for the two identical conclusions directly above the long inference line. The shared conclusion permits the elimination of the union-membership case split.], [Source-linked reading that highlights the visual parallelism and the inferential role it plays.])
#reading([Logical status], [The memberships at the tops of the branches are temporary case assumptions. Once both branches establish the common conclusion, those assumptions are discharged. The original membership assumption is then discharged to establish the reverse inclusion.], [Useful when a learner can follow the steps but cannot identify their logical status.])
#reading([Self-explanation prompt], [Pause at the inference combining the two branches. Which assumptions are still available, and why does the conclusion hold whichever case occurred? Explain it before listening to the next step.], [The learner generates the warrant. A reviewer checks the common conclusion and the case-discharge distinction.])
#reading([Method transfer], [Consider the corresponding relation when $B$ union $C$ is replaced by a union of three sets. What stays the same in the proof strategy, and what additional branch is needed?], [A labelled extension asks the learner to adapt the proof by adding the third case.])

A conventional spoken listing of all inference rule names could serve detailed proof checking. The modular reading supports the acquisition of a reusable proof technique. A useful study system might offer both in sequence, or pause and let the learner choose how far to expand a step.

== Probability and conditional reasoning (G09)

In @fig-prob the two levels of branch probabilities refer to a first event $A$ and a second event $B$. Suppose each edge probability is conditional on the preceding path. Then the probabilities associated with a complete path are obtained by multiplying along it.

#figure(diagram("figures/g09.svg"), caption: [Probability tree with two branching stages.]) <fig-prob>

#reading([Reading the labels], [The first split has probabilities zero point six for $A$ and zero point four for its complement. The conditional probabilities of $B$ are zero point eight after $A$ and zero point three after its complement.], [Use to recover the data needed for a calculation.])
#reading([Path guidance], [To find the probability of both $A$ and $B$, follow the upper branch at the first split and the upper branch at the second split. Multiply those labels.], [The learner identifies the particular route to use.])
#reading([Calculation], [The probability of the joint event is zero point six times zero point eight, which is zero point four eight.], [This supplies an evaluation of the path product.])
#reading([Combining representations], [The event $B$ can occur along two different paths. Add their probabilities, zero point six times zero point eight and zero point four times zero point three. The total is zero point six.], [Connects the tree to the law of total probability.])
#reading([Interpretation check], [Before using a branch label, ask what has already been conditioned on. The zero point eight after $A$ is the probability of $B$ given $A$.], [The learner can compare a conditional, a joint probability and a marginal by describing which portion of the tree each uses.])
#reading([Extension prompt], [If you have observed $B$, which fraction of its total probability came from the path through $A$?], [This is a new posterior-probability question. Its answer is $0.48/0.6=0.8$.])

The tree and its verbal accounts have complementary functions. The drawing exposes paths and branches; the explanation can identify the particular probability operation or condition needed for a problem. The task can be assessed by asking the learner to select the path or justify the denominator, rather than repeat a phrase from the narration.

== Interpreting a table for a question (G13)

@fig-table displays exam outcomes for two equally sized groups. Different questions concern cell values, row proportions or column proportions. A reader may benefit from a narration that selects the relevant denominator and explains what the result measures.

#figure(diagram("figures/g13.svg"), caption: [Contingency table with group counts and marginal totals.]) <fig-table>

#reading([Data retrieval], [Group $A$ records twelve passes and eight failures. Group $B$ records eighteen passes and two failures. Each group contains twenty people.], [This provides the four cell counts and the row totals.])
#reading([Group comparison], [Of the twenty people in group $A$, twelve passed. Of the twenty in group $B$, eighteen passed. The two pass rates are sixty and ninety percent.], [Use when comparing group performance.])
#reading([Denominator guide], [If the question is about the people who passed, move to the pass column and its total of thirty. Twelve of these thirty are from group $A$.], [The relevant conditioning set is made explicit and linked to a visual location.])
#reading([Derived comparison], [Group $B$ has a pass rate thirty percentage points higher than group $A$. Its pass rate is one and a half times that of group $A$.], [Provides two mathematically supported comparison measures. Their meanings and units differ.])
#reading([Independent practice], [Choose a cell and say two sensible percentages it could help compute. State the denominator for each.], [For the twelve passes in $A$, a possible answer is twelve out of twenty and twelve out of thirty.])

This case illustrates why the relevant task should be known before deciding which visual content to mention. A narration of all cells helps reconstruct the table. A concise question-focused guide may improve the learner's ability to reason about the intended proportion without reading every label.

== Reading an algorithm (P03) <sec-algorithm>

Let a finite integer list be sorted in nondecreasing order. The following code returns its lower-bound index for a target. The code is taken from the original P03 development example and was previously checked on illustrative inputs.

#figure(raw(source("P03").code, block: true), kind: raw, supplement: [Listing], caption: [Python lower-bound search.])

#reading([Input-output contract], [Return the index of the first value at least as large as the target. If there is no such value, return the length of the list.], [Useful for a caller who needs to know what the result means without following the loop.])
#reading([Control flow], [Keep two boundary indices. While the left boundary is smaller than the right boundary, inspect the midpoint. Move the left boundary past the midpoint if its value is too small; otherwise move the right boundary to the midpoint.], [Useful for implementation and step reconstruction.])
#reading([Trace a concrete input], [Use the ordered list one, three, three, seven and target three. The first midpoint is index two. Its value is three, so move the upper boundary to index two. Index one is considered next and then index zero. The returned boundary is index one.], [The reader traces the half-open interval and observes the treatment of duplicate values.])
#reading([Invariant], [Throughout the loop, all valid indices before the left boundary have values below the target, and all valid indices at or beyond the right boundary have values at least the target.], [This explains why the final common boundary is meaningful. The learner can justify the two updates using the sorting assumption.])
#reading([Boundary and use], [If the target exceeds the largest value, the boundary reaches the length of the list. When inserting a target into a sorted list, this index identifies where the target can be placed before existing equal values.], [Useful for edge cases and applying the method.])
#reading([Prediction exercise], [Predict the returned index for the list one, three, three, seven and target four. Explain what the two boundaries mean immediately before termination.], [The answer is index three. Ask the learner to generate the trace before revealing it, as in the Aalto code-reading exercise pattern.])

The numerical contract, invariant and trace are all valuable explanations of the same source. This analogy also provides a method for checking candidate descriptions through selected program executions. Mathematical examples similarly allow reconstruction, computation and theorem-application tests, while general mathematical claims require their own warrant.

== Reading a research construction in context (supplied article) <sec-article>

The supplied article presents a more demanding use case than isolated notation. In Section 2.1, its equation (4) states that for a finite family of smooth functions $beta_ℓ$ and $q >= 1$,

$ forall t in [76,77] quad exists ℓ in {1,dots.h,q} quad beta_(ℓ)(t) = 1. $ <eq-coverage>

The preceding text states that each function has values between zero and one and is supported in a short interval contained in $(74,80)$. The statement establishes pointwise coverage of the target clock interval by the family of full-strength readouts. The channel witnessing the existence claim may depend on the clock value.

#reading([Exact semantic translation], [For every clock reading from seventy-six through seventy-seven, at least one of the finitely many channel functions has value one at that reading.], [Use when the learner is interpreting the quantified condition.])
#reading([Context reminder], [Each channel is supported in a short interval, but their full-strength portions collectively cover the entire target interval.], [Use when the learner needs to relate the condition to the preceding definition of the family.])
#reading([Conceptual guide], [Imagine moving along the clock interval. At each reading, some channel must be fully active. You may encounter a different channel as you continue along the interval.], [Use to build a picture of pointwise coverage. No particular covering family is supplied by the narration.])
#reading([Quantifier check], [At one clock reading, can you use a different channel from the one chosen at another reading? Explain how the order of the two quantifiers determines your answer.], [This tests understanding of the quantified relationship. Both quantifiers remain within their stated domains.])

The source subsequently defines a map by a rule for a clock coordinate $t$, a main sphere coordinate $z$, and register coordinates $v_ℓ$. Its equation (10), transcribed here from the selected passage, is

$ t' &= t + h(t,z) quad ("mod" 100), \
  z' &= z^2 + 20 sum_(ℓ=1)^q overline(beta)_(ℓ)(t) S(v_ℓ), \
  v'_ℓ &= a(t) S(v_ℓ) + U_(ℓ)(t,z), quad 1 <= ℓ <= q. $ <eq-update>

#figure(block(width: 100%)[
  #set par(justify: false, first-line-indent: 0pt)
  #set text(hyphenate: false)
  #grid(columns: (30mm, 3mm, 30mm, 3mm, 30mm, 3mm, 31mm), align: center + horizon,
    node[Reset #linebreak() $t in [2,5]$ #linebreak() $v'_ℓ = 0$], [$arrow.r$],
    node[Preparation #linebreak() $t in (8,12)$ #linebreak() add $U_(ℓ)(t,z)$], [$arrow.r$],
    node[Possible delay #linebreak() $t in (48,52)$], [$arrow.r$],
    node[Readout #linebreak() $t in (74,80)$ #linebreak() add aligned terms to $z^2$],
  )
  #v(3pt)
  #align(center)[$a(t)=L$ throughout preparation, delay and readout.]
], caption: [Clock stages, redrawn schematically from Figure 1 of the supplied research article.]) <fig-clock>

The passage immediately after the equations specifies that $z'=infinity$ when $z=infinity$ and that every right-hand side uses the preceding state. Thus the unit of transcription for these examples includes the introductory prose, equations and those explicit clarifications. It ends before the discussion of continuous differentiability. There is no reliance on the article's later proof of orbit classification or entropy.

#reading([Orientation], [This is the construction's state update. One coordinate advances a clock, one is transformed by squaring plus selected register contributions, and each register is updated through a gain and an input.], [A research-paper reader can use this as a high-level map before reading the three displayed equations.])
#reading([Precise execution order], [Start with the old clock, old main coordinate and all old registers. Evaluate all three kinds of right-hand side from this saved state. Then assign the next clock, next main coordinate and next registers simultaneously. At infinity, the main coordinate stays at infinity.], [The learner can reconstruct a correct simultaneous update and identify the special case.])
#reading([Symbol re-grounding], [The coefficient depending on clock time selects the register contributions added to the squared main coordinate. The register update has a gain acting through the map $S$ and an input supplied by the prediction series.], [Use when the reader has lost track of the defined symbols in a dense construction.])
#reading([Mechanism narrative], [During a complete passage the registers are reset, prepared, potentially delayed and read out. The clock advance can slow near one part of the interval. The construction schedules contributions for the later readout.], [This summarizes the earlier construction description and the clock-interval sequence redrawn in @fig-clock.])

The same passage explains that a signal inserted at time $i+1$, for a readout at time $i+m$, experiences $m-1$ intervening gains. If the register remains in its linear region and the gain is $L$ on those updates, the compensation is

$ L^(1-m) L^(m-1) = 1. $ <eq-compensation>

#reading([Justification], [The initial coefficient compensates for the number of later gains. There are $m$ minus one gains by a factor of capital $L$, which cancels a factor of capital $L$ to the power one minus $m$. This argument requires that those gains act linearly.], [A local explanatory transcript connects the apparently arbitrary exponent to the timing argument.])
#reading([Conditional status], [The timing calculation explains the intended compensation under the linearity and prediction assumptions. The remaining work is to establish that the actual registers and clock satisfy those assumptions when the signal is read.], [Useful when reading an unfinished portion of the proof. It marks which part is an explanation of the construction and which part still requires justification.])
#reading([Concrete timing illustration], [For a hypothetical delay of three steps, a newly inserted signal receives two intervening gains. Its initial coefficient is the reciprocal of $L$ squared; multiplying twice by $L$ restores unit scaling under the stated assumptions.], [The learner can check the exponent calculation without following the full infinite prediction series. This is an introduced example.])
#reading([Research-reading prompt], [Which conditions must be proved before the timing formula can be used in an argument about actual orbits? Locate the statements that promise those justifications, and decide which you would need to revisit.], [An explicit task for reading the construction critically: identify the predicted-clock agreement and the linear-register bound from the selected discussion.])

This is a concrete illustration of another use of narration: reconstruct the role of a displayed formula in a longer mathematical argument. A formula-wise verbalizer may render the exponent correctly and still omit its timing role. A task-directed reading can connect the exponent to the number of gains, distinguish an intended mechanism from a proved invariant, and help the reader formulate the next question. The source article itself provides such explanatory prose near the formulas; the proposed transcripts explore how to make that relationship accessible in a reading session.

= From useful readings to experiments

== A task-conditioned transcript contract

The preceding examples are intended as hypotheses about what readers may need. A useful research artifact records, for each reading, the source location and permitted context; the mathematical claims licensed by the source; the learning objective; the reader's prior knowledge and visual access; and the text to present. Each explanatory addition or question is identified by its role. The evaluation should be able to tell whether a reader learned a relationship, recalled a condition, executed a procedure, or understood a proof step.

For the inverse notation, the reconstruction task and the semantic task have different answer criteria. For the probability tree, the learner may need to identify a conditional probability, compute a joint probability or explain a denominator. For the research article, a valuable task is to explain why the coefficient compensates for the gains and to specify the assumptions required for that explanation. These objectives should be fixed before evaluating candidate transcripts.

== Proposed comparisons

The active M02 work can first examine whether task-conditioned instructions produce faithful, useful candidate text. Use matched source passages with known context; request the reading objective independently and compare output against a prewritten claim list and learner task. Examples introduced by the transcript should have their own mathematical verification.

An eventual learner study could use a within-participant or counterbalanced between-participant design with comparable, unfamiliar passages. Core conditions are (i) original visual text with ordinary study time, (ii) original visual text with a faithful read-aloud transcript, (iii) original visual text with a task-focused reading, and (iv) original visual text with a targeted prompt to explain or calculate independently. Where appropriate, add synchronized highlighting or a text-only transcript condition to isolate visual guidance from speech. Fix or record the voice, pace, amount of time, ability to pause and participant familiarity with the notation. The hypothesis that any of these conditions improves comprehension remains open.

Assessment can be organized by objective: symbol and formula reconstruction; meaning and applicability; procedural accuracy; proof-comprehension questions; and transfer to a closely related example. Collect immediate task performance and, for selected objectives, delayed retrieval. The reader's subjective usefulness ratings and time spent navigating the original document add context to the performance outcomes. Each transcript should first pass a separate semantic fidelity review so that better scores cannot be attributed to a supplied incorrect claim or an unlabelled answer to the assessment question.

The machine-facing comparison in M02 and independent transcript validation in M03 remain the first measurable steps. A later learner study will be a separate pedagogical experiment. The existing 43-case collection supplies development material for the first stage, and the present article motivates additional purpose-specific cases and assessment prompts.

= Practical reading list

A reader or researcher who wishes to learn this skill directly can start with the following books and resources. The list separates material for learning mathematics, teaching explanations, and designing accessible representations. Detailed source locators and limitations are recorded in the project literature notes.

- *Learning to read mathematics.* Alcock's _How to Study for a Mathematics Degree_ @alcock2012mathdegree and Schwer's free _How to Read Mathematics? A Study Guide_ @schwer2026readingmath. Practice an overview pass, explain definitions, trace examples, and work through proof steps.
- *Reading and explaining proofs.* Leron's structured proof presentation @leron1983structuredproofs, the proof comprehension framework @mejiaramos2012proofcomprehension, and Hodds, Alcock and Inglis's free #link("https://www.lancaster.ac.uk/~prendivs/accessible/math111/dot3.html")[proof self-explanation booklet] associated with their training research @hodds2014selfexplanation.
- *Speaking mathematics and describing visuals.* Pimm's _Speaking Mathematically_ @pimm1987speaking, the ETS mathematics reading section @etsmathreading and the NCAM mathematics description guidelines @ncam2026mathdescriptions. The latter two are practical reference specifications with worked examples.
- *Reading code.* Hermans's _The Programmer's Brain_ @hermans2021programmersbrain and the free Aalto programming lesson on reading, tracing and explaining programs @aalto2026programreading. Their goals and exercises suggest analogous mathematical study activities.

= Conclusion

A transcription can preserve a source in a linear linguistic form, help a sighted learner navigate its visual structure, or support mathematical activities that go beyond listening. The most promising research direction is to make the learner's objective explicit, derive readings from the available source evidence, and test their value through the corresponding task. The literature gives established constructs for representation conversion, multiple representations and proof comprehension, plus practical ways to train self-explanation. Those constructs offer a foundation for a rigorous investigation of contextual mathematical narration.

#bibliography("../../../references.bib", style: "ieee", title: [References])
