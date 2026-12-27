#!/usr/bin/env python3
"""Instrument the pinned source proof, run Lean, validate branch-local states.

AI author: Codex (OpenAI). Source proof: Dani Bengl, December 2026.
"""
import argparse
import hashlib
import json
import re
import subprocess
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = Path("/Users/cb341/p/math-writeups/exploring-notations-for-proofs/SetDistributivity.lean")
TOOLCHAIN = "+leanprover/lean4:v4.35.0"

# Independently authored bilingual templates for the exact tactic source lines.
# They describe actions with their observed context; they are not model outputs.
NARRATION = {
    17: ("Apply function extensionality to the equality of two set predicates.", "Wende Funktionsextensionalität auf die Gleichheit zweier Mengenprädikate an."),
    18: ("Choose an arbitrary element x of the common element type.", "Wähle ein beliebiges Element x des gemeinsamen Elementtyps."),
    19: ("Use propositional extensionality: show equivalence of the two membership propositions.", "Verwende aussagenlogische Extensionalität: Zeige die Äquivalenz der beiden Zugehörigkeitsaussagen."),
    20: ("Split the equivalence into a forward and a reverse implication.", "Zerlege die Äquivalenz in die Vorwärts- und die Rückwärtsimplikation."),
    21: ("For the forward implication assume that x belongs to the left set.", "Nimm für die Vorwärtsimplikation an, dass x zur linken Menge gehört."),
    22: ("Unfold the left membership assumption into A membership and a B-or-C disjunction.", "Entfalte die linke Zugehörigkeitsannahme in A-Zugehörigkeit und eine B-oder-C-Disjunktion."),
    23: ("Unfold the right membership goal into the disjunction of two conjunctions.", "Entfalte das rechte Zugehörigkeitsziel in eine Disjunktion zweier Konjunktionen."),
    24: ("Separate the conjunction into the A hypothesis and the B-or-C hypothesis.", "Zerlege die Konjunktion in die A-Annahme und die B-oder-C-Annahme."),
    26: ("Distinguish the two cases of the disjunction, retaining A membership in both.", "Unterscheide die zwei Fälle der Disjunktion und behalte in beiden die A-Zugehörigkeit."),
    28: ("In the B branch, combine A and B membership and introduce the left disjunct.", "Verbinde im B-Zweig A- und B-Zugehörigkeit und führe das linke Disjunkt ein."),
    30: ("In the separate C branch, combine A and C membership and introduce the right disjunct.", "Verbinde im separaten C-Zweig A- und C-Zugehörigkeit und führe das rechte Disjunkt ein."),
    31: ("For the reverse implication assume membership in the right set. No forward hypothesis remains available here.", "Nimm für die Rückwärtsimplikation die Zugehörigkeit zur rechten Menge an. Keine Vorwärtsannahme steht hier weiterhin zur Verfügung."),
    32: ("Unfold this assumption into a disjunction of A-and-B membership and A-and-C membership.", "Entfalte diese Annahme in eine Disjunktion von A-und-B-Zugehörigkeit und A-und-C-Zugehörigkeit."),
    33: ("Unfold the left membership goal into A membership and a B-or-C disjunction.", "Entfalte das linke Zugehörigkeitsziel in A-Zugehörigkeit und eine B-oder-C-Disjunktion."),
    34: ("Split the right membership assumption into the two alternative conjunctions.", "Zerlege die rechte Zugehörigkeitsannahme in die beiden alternativen Konjunktionen."),
    36: ("In the first branch separate its A-and-B conjunction.", "Zerlege im ersten Zweig dessen A-und-B-Konjunktion."),
    38: ("Construct the B-or-C disjunction from B membership and pair it with A membership.", "Konstruiere die B-oder-C-Disjunktion aus B-Zugehörigkeit und verbinde sie mit A-Zugehörigkeit."),
    40: ("In the second branch separate its A-and-C conjunction.", "Zerlege im zweiten Zweig dessen A-und-C-Konjunktion."),
    42: ("Construct the B-or-C disjunction from C membership and pair it with A membership.", "Konstruiere die B-oder-C-Disjunktion aus C-Zugehörigkeit und verbinde sie mit A-Zugehörigkeit."),
}

# Expected local context for selected transitions. Branch isolation means named
# hypotheses from a previous/sibling case must not occur in these contexts.
PROBES = {
    17: (set(), {"x", "hx", "hA", "hB", "hC"}),
    20: ({"x"}, {"hx", "hA", "hB", "hC"}),
    21: ({"x"}, {"hx", "hA", "hB", "hC"}),
    22: ({"x", "hx"}, {"hA", "hB", "hC"}),
    26: ({"x", "hA", "hBC"}, {"hx", "hB", "hC"}),
    28: ({"x", "hA", "hB"}, {"hx", "hBC", "hC"}),
    30: ({"x", "hA", "hC"}, {"hx", "hBC", "hB"}),
    31: ({"x"}, {"hx", "hA", "hB", "hC"}),
    36: ({"x", "hAB"}, {"hx", "hAC", "hB", "hC"}),
    38: ({"x", "hA", "hB"}, {"hx", "hAB", "hAC", "hC"}),
    40: ({"x", "hAC"}, {"hx", "hAB", "hB", "hC"}),
    42: ({"x", "hA", "hC"}, {"hx", "hAB", "hAC", "hB"}),
}

def instrument(source):
    lines = []
    for number, line in enumerate(source.splitlines(), 1):
        if number in NARRATION:
            indent = line[:len(line) - len(line.lstrip())]
            if line.lstrip().startswith("· "):
                lines.append(f'{indent}· trace "CMN STEP {number}"')
                lines.append(indent + "  trace_state")
                lines.append(indent + "  " + line.lstrip()[2:])
            else:
                lines.append(f'{indent}trace "CMN STEP {number}"')
                lines.append(indent + "trace_state")
                lines.append(line)
        else:
            lines.append(line)
    return "\n".join(lines) + "\n"

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=SOURCE)
    parser.add_argument("--out", type=Path, default=HERE)
    args = parser.parse_args()
    raw = args.source.read_bytes()
    source = raw.decode("utf-8")
    # Fail closed if line-number templates no longer correspond to the original.
    digest = hashlib.sha256(raw).hexdigest()
    if digest != SOURCE_SHA256:
        raise SystemExit(f"Source checksum changed ({digest}); review all line mappings.")
    version = subprocess.check_output(["lean", TOOLCHAIN, "--version"], text=True).strip()
    with tempfile.TemporaryDirectory(prefix="cmn-lean-") as temporary:
        traced = Path(temporary) / "Tracing.lean"
        traced.write_text(instrument(source), encoding="utf-8")
        result = subprocess.run(["lean", TOOLCHAIN, str(traced)], capture_output=True, text=True, timeout=60)
    raw_trace = result.stdout
    pieces = re.split(r"^CMN STEP (\d+)\n", raw_trace, flags=re.M)
    records = []
    source_lines = source.splitlines()
    for i in range(1, len(pieces), 2):
        number = int(pieces[i])
        state = pieces[i+1].strip()
        lines = state.splitlines()
        names = set()
        for line in lines:
            if line.startswith("⊢") or line.startswith("case "):
                continue
            match = re.match(r"^([\w ]+) : ", line)
            if match:
                names.update(match.group(1).split())
        scope = lines[0].removeprefix("case ") if lines[0].startswith("case ") else "root"
        en, de = NARRATION[number]
        record = {
            "source_line": number, "tactic": source_lines[number-1].strip(),
            "observed_scope": scope, "observed_state": state,
            "observed_local_names": sorted(names), "candidate_narration": {"en": en, "de": de}
        }
        if number in PROBES:
            need, forbid = PROBES[number]
            record["scope_probe"] = {"requires": sorted(need), "forbids": sorted(forbid),
                                      "passed": need <= names and not bool(forbid & names)}
        records.append(record)
    probes = [r["scope_probe"] for r in records if "scope_probe" in r]
    # Check source and instrumented proof no-goal completion through Lean's return code.
    success = result.returncode == 0 and [r["source_line"] for r in records] == list(NARRATION) and len(probes) == len(PROBES) and all(p["passed"] for p in probes)
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "trace.log").write_text("AI-assisted instrumentation: Codex (OpenAI); original proof: Dani Bengl.\n" + raw_trace + result.stderr, encoding="utf-8")
    output = {
        "attribution": "AI author of instrumentation and narration: Codex (OpenAI); original proof: Dani Bengl, Dec 2026.",
        "source_commit": "aa5ff50a489d9345ddc236f1093e8a6a0689c437",
        "source_sha256": digest, "source_path": str(args.source),
        "lean_version": version, "command": ["lean", TOOLCHAIN, "<temporary>/Tracing.lean"],
        "exit_code": result.returncode, "steps": records,
        "scope_probes_passed": sum(p["passed"] for p in probes), "scope_probes_total": len(PROBES),
        "success": success
    }
    (args.out / "output.json").write_text(json.dumps(output, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    print(f"Lean exit {result.returncode}; {len(records)}/{len(NARRATION)} trace states; {output['scope_probes_passed']}/{len(PROBES)} scope probes")
    if not success:
        raise SystemExit("Proof trace checks failed.")

SOURCE_SHA256 = "3d817ec4c973331c98043fad072a732a9819c1a4db6dad5257f9c7c4b3da6a1a"
if __name__ == "__main__":
    main()
