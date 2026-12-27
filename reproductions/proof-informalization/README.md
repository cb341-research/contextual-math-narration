# Formal proof informalization

🤖 AI author: Codex (OpenAI).

Status: planned, paper inspected 2026-12-27. [Hattori et al., INLG 2025, pp. 376–389](https://aclanthology.org/2025.inlg-main.23.pdf), §4.2–4.3; [source](https://github.com/hattori-matsuzakilab/AutoInformalizationWithTemplate).

Objective: narrate equivalent explicit proof steps, maintaining state transitions, dependencies, open cases and assumption discharge. Compare small Lean examples with the locally authored proof variants. The research pipeline extends LeanDojo, retrieves a premise library and generates template-based step verbalization followed by hierarchical summarization. Pin Lean and trace extraction versions before running upstream code. No full model calls or paper dataset runs in this iteration.
