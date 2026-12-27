#!/usr/bin/env python3
"""Local synthetic stimuli and anonymous self-administered listening trials.

AI author: Codex (OpenAI). No human responses are generated.
"""
import argparse
import hashlib
import json
import re
import shutil
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
RATE = 175
STUDIES = {
    "clearspeak-evaluation": {
        "title": "Comparing ClearSpeak and MathSpeak",
        "case_ids": ["c08", "c10", "c12"],
        "conditions": {"A": "sre-mathspeak", "B": "sre-clearspeak"},
        "description": "Compare one transcript style per expression. In both conditions synthetic speech uses the same voice, provider and requested rate.",
    },
    "roychowdhury-listening": {
        "title": "Synthetic mathematical speech intelligibility",
        "case_ids": ["c08", "c10"],
        "conditions": {"A": "voice-1", "B": "voice-2"},
        "description": "Compare two local voice settings for an identical transcript within each language.",
    },
}
VOICES = {"en": {"A": "Daniel", "B": "Samantha"},
          "de": {"A": "Anna", "B": "Eddy (German (Germany))"}}
# Short authored comprehension questions; expression itself stays concealed during trials.
QUESTIONS = {
    "c08": {
        "en": ("Does each input get its own possible witness, or is there a single witness that works for every input?", "Each input may get its own witness."),
        "de": ("Darf jeder Eingabewert seinen eigenen Zeugen haben, oder gibt es einen einzigen Zeugen für alle Eingaben?", "Jeder Eingabewert darf seinen eigenen Zeugen haben."),
    },
    "c10": {
        "en": ("What is the entire denominator of the outer fraction?", "One plus x divided by two."),
        "de": ("Wie lautet der gesamte Nenner des äusseren Bruchs?", "Eins plus x durch zwei."),
    },
    "c12": {
        "en": ("Is divisibility by four a sufficient or a necessary condition for being even, according to the expression?", "Sufficient; evenness does not imply divisibility by four."),
        "de": ("Ist Teilbarkeit durch vier gemäss dem Ausdruck eine hinreichende oder notwendige Bedingung für Geradheit?", "Hinreichend; Geradheit impliziert keine Teilbarkeit durch vier."),
    },
}

def file_digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def duration(path):
    probe = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", str(path)],
        capture_output=True, text=True, timeout=15)
    if probe.returncode:
        raise ValueError(probe.stderr)
    value = float(probe.stdout.strip())
    if value <= 0:
        raise ValueError("Non-positive audio duration")
    return value

def browser_audio(source, dest):
    """Encode the speech into AAC in an M4A container for browser playback."""
    start = time.perf_counter()
    result = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(source),
                             "-c:a", "aac", "-b:a", "96k", str(dest)],
                            capture_output=True, text=True, timeout=30)
    elapsed = (time.perf_counter() - start) * 1000
    if result.returncode:
        raise ValueError(result.stderr)
    return elapsed

def mean_volume(path):
    """Confirm complete decoding and measure mean level as a sanity check."""
    probe = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path),
                            "-af", "volumedetect", "-f", "null", "-"],
                           capture_output=True, text=True, timeout=30)
    match = re.search(r"mean_volume: ([-\d.]+) dB", probe.stderr)
    if probe.returncode or not match:
        raise ValueError("Audio decoding or level check failed")
    return float(match.group(1))

def write_stimuli(study, out):
    config = STUDIES[study]
    corpus_file = ROOT / "corpus/cases.json"
    sre_file = ROOT / "benchmarks/sre-results.json"
    corpus = {c["id"]: c for c in json.loads(corpus_file.read_text())["cases"]}
    sre = json.loads(sre_file.read_text())
    actual = {(r["case_id"], r["language"], r["method"]): r["transcript"]
              for r in sre["results"] if r["status"] == "ok"}
    out.mkdir(parents=True, exist_ok=True)
    (out / "audio").mkdir(exist_ok=True)
    clips, failures = [], []
    for language in ("en", "de"):
        for index, case_id in enumerate(config["case_ids"]):
            case = corpus[case_id]
            for condition in ("A", "B"):
                method = config["conditions"][condition]
                if study == "clearspeak-evaluation":
                    voice = VOICES[language]["A"]
                    transcript = actual[(case_id, language, method)]
                else:
                    voice = VOICES[language][condition]
                    transcript = case["references"][language]["structural"]
                file = out / "audio" / f"clip-{language}-{index+1}-{condition}.m4a"
                spoken = file.with_suffix(".spoken.m4a")
                partial = file.with_suffix(".partial.m4a")
                spoken.unlink(missing_ok=True)
                partial.unlink(missing_ok=True)
                command = ["say", "-v", voice, "-r", str(RATE), "-o", str(spoken), transcript]
                start = time.perf_counter()
                result = subprocess.run(command, capture_output=True, text=True, timeout=45)
                elapsed = (time.perf_counter() - start) * 1000
                clip = {
                    "clip_id": file.stem, "case_id": case_id, "language": language,
                    "condition": condition, "method": method, "provider": "macOS say",
                    "voice": voice, "rate_words_per_minute_requested": RATE,
                    "transcript": transcript, "generation_ms": round(elapsed, 3),
                }
                try:
                    if result.returncode or not spoken.exists() or spoken.stat().st_size < 1000:
                        raise ValueError("say produced no usable audio")
                    encoding_ms = browser_audio(spoken, partial)
                    seconds = duration(partial)
                    volume = mean_volume(partial)
                    partial.replace(file)
                    clip.update(path="audio/"+file.name, duration_seconds=seconds,
                                audio_codec="aac", encoding_ms=round(encoding_ms, 3),
                                verified_mean_volume_db=volume,
                                bytes=file.stat().st_size, sha256=file_digest(file))
                    clips.append(clip)
                except (OSError, ValueError) as error:
                    partial.unlink(missing_ok=True)
                    failures.append({**clip, "error": str(error), "stderr": result.stderr, "returncode": result.returncode})
                finally:
                    spoken.unlink(missing_ok=True)
    # Forms alternate condition assignment and reverse item order. A participant
    # sees each mathematical expression once, reducing immediate repetition effects.
    forms = {}
    for language in ("en", "de"):
        for arm in (0, 1):
            assigned = []
            for i, case_id in enumerate(config["case_ids"]):
                condition = "AB"[(i+arm)%2]
                matching = [c for c in clips if c["language"] == language and c["case_id"] == case_id and c["condition"] == condition]
                if not matching:
                    continue
                clip = matching[0]
                question, answer = QUESTIONS[case_id][language]
                assigned.append({"clip_id": clip["clip_id"], "path": clip["path"],
                                 "question": question, "expected_answer": answer,
                                 "source_expression": corpus[case_id]["input"]["text"]})
            if arm:
                assigned.reverse()
            forms[f"{language}-{arm+1}"] = assigned
    expected = len(config["case_ids"]) * 4
    result = {
        "attribution": "AI author: Codex (OpenAI); audio synthesized locally using macOS say.",
        "study": study, "title": config["title"], "description": config["description"],
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "corpus_sha256": file_digest(corpus_file),
        "sre_results_sha256": file_digest(sre_file) if study == "clearspeak-evaluation" else None,
        "sre_version": sre["version"] if study == "clearspeak-evaluation" else None,
        "macos": subprocess.check_output(["sw_vers", "-productVersion"], text=True).strip(),
        "ffprobe_version": subprocess.check_output(["ffprobe", "-version"], text=True).splitlines()[0],
        "ffmpeg_version": subprocess.check_output(["ffmpeg", "-version"], text=True).splitlines()[0],
        "encoding_command_template": ["ffmpeg", "-v", "error", "-y", "-i", "<say-output>", "-c:a", "aac", "-b:a", "96k", "<browser-file>"],
        "generation_command_template": ["say", "-v", "<voice>", "-r", str(RATE), "-o", "<file>", "<transcript>"],
        "expected_clips": expected, "clips": clips, "failures": failures,
        "forms": forms, "human_participants": 0, "human_results": [],
    }
    (out / "stimuli.json").write_text(json.dumps(result, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    # Expose only the concealed filenames and comprehension question to the
    # browser; answers, provider and transcript remain in stimuli.json.
    public = {key: [{k: item[k] for k in ("clip_id", "path", "question")} for item in items] for key, items in forms.items()}
    browser = {"study": study, "title": config["title"], "forms": public}
    (out / "trials.js").write_text("/* AI author: Codex (OpenAI). Generated by listening-study.py. */\nwindow.LISTENING_TRIALS = " + json.dumps(browser, ensure_ascii=False, indent=2) + ";\n", encoding="utf-8")
    print(f"{study}: generated and verified {len(clips)}/{expected} clips; failures {len(failures)}")
    if failures:
        raise SystemExit("One or more voices failed; see stimuli.json.")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("study", choices=STUDIES)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    if not all(shutil.which(command) for command in ("say", "ffprobe", "ffmpeg")):
        raise SystemExit("macOS say, ffmpeg and ffprobe are required.")
    write_stimuli(args.study, args.out or HERE / args.study)

if __name__ == "__main__":
    main()
