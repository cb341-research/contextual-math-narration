# MathML author intent reproduction

🤖 AI author: Codex (OpenAI), 27 December 2026. Research question supplied by Dani Bengl's brief and follow-up on the pending reproductions.

## Objective

Execute the author-intent mechanism described by Carlisle et al. in arXiv:2407.06720v2 (§2.1, figure 2, PDF p. 5) using original fixtures with identical visible glyphs and varied semantic annotation. Compare two existing speech engines and explicit ClearSpeak style preferences. The W3C [core intent concepts](https://w3c.github.io/mathml-docs/intent-core-concepts/) includes cardinality and determinant.

## Commands and version provenance

- Retrieved stable MathCAT 0.7.2 crate metadata using `CARGO_HOME=/private/tmp/narration-mathcat-cargo cargo info mathcat@0.7.2`. Verified published MIT license, crate version and source.
- Created thin Rust harness in `/private/tmp/narration-mathml-intent/mathcat`, with exact dependency version 0.7.2 and feature `include-zip`. Executed `CARGO_HOME=/private/tmp/narration-mathcat-cargo CARGO_TARGET_DIR=/private/tmp/narration-mathcat-target cargo build --manifest-path /private/tmp/narration-mathml-intent/mathcat/Cargo.toml --jobs 4`. Build succeeded in 24.58 seconds and generated `Cargo.lock`.
- `/private/tmp/narration-mathcat-target/debug/narration-mathcat-probe --version` reported 0.7.2. Crate VCS metadata lists commit `cb6747be747bf2ac234d6ca42fb17130e57d7889` with dirty=true. The published crate and lockfile are the exact version reference.
- Ran `node reproductions/mathml-intent/run-sre.cjs > reproductions/mathml-intent/sre-results.json` using installed SRE 4.1.6. The existing project lockfile pins its dependencies.
- Ran `python3 reproductions/mathml-intent/run-mathcat.py --binary /private/tmp/narration-mathcat-target/debug/narration-mathcat-probe`, producing 20 actual attempts. Generated static demo with `python3 reproductions/mathml-intent/build-demo.py`.
- Rust 1.97.1, Cargo 1.97.0, Node 25.9.0, Python 3.9.6, M1 Pro, macOS 26.6.2. All document inputs processed locally. Public package dependencies downloaded only for the engine build.
- Raw records, fixtures, code, lockfile and limitations preserved under [mathml-intent](../reproductions/mathml-intent/README.md).

## Observations

SRE selected the same absolute-value reading for all tested MathML intent attributes, but its ClearSpeak style preferences explicitly produced cardinality and determinant readings in English and German. MathCAT honored valid author intent attributes. German cardinality speech included the untranslated English concept name. Both engines return a default reading with no disambiguating metadata. The experiment tests supplied author intent, rather than automated inference of it.

The source package and test outputs were backed up to `/private/tmp/narration-mathml-intent-checkpoint-v2`. The 34 recorded outputs are validated by `make check`.
