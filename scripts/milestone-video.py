#!/usr/bin/env python3
"""Render an accessible, locally narrated milestone MP4.

AI author: Codex (OpenAI). Typst slide source is rendered with Poppler.
Commentary speech is macOS say; two clips are existing c01 references.
No cloud provider or music is used.
"""
import argparse
import hashlib
import json
import re
import shutil
import subprocess
import tempfile
import textwrap
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "reports/milestone-1"
RATE = 48000
SILENCE = 0.35
VOICE = "Daniel"


def run(*args):
    subprocess.run(list(map(str, args)), check=True, stdout=subprocess.DEVNULL)


def wav_frames(path):
    with wave.open(str(path), "rb") as audio:
        assert (audio.getnchannels(), audio.getsampwidth(), audio.getframerate()) == (1, 2, RATE)
        return audio.readframes(audio.getnframes())


def pcm(source, target):
    run("ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", source,
        "-ac", 1, "-ar", RATE, "-c:a", "pcm_s16le", target)
    return wav_frames(target)


def silence(seconds):
    return b"\x00\x00" * round(seconds * RATE)


def speech(text, folder, index, voice):
    aiff = folder / f"voice-{index}.aiff"
    wav = folder / f"voice-{index}.wav"
    run("say", "-v", voice, "-r", 170, "-o", aiff, text)
    return pcm(aiff, wav)


def seconds(frames):
    return len(frames) / (2 * RATE)


def timestamp(seconds_value):
    milliseconds = round(seconds_value * 1000)
    hours, rest = divmod(milliseconds, 3600000)
    minutes, rest = divmod(rest, 60000)
    secs, millis = divmod(rest, 1000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"


def captions_srt(captions):
    return "\n\n".join(
        f"{i}\n{timestamp(start)} --> {timestamp(end)}\n{textwrap.fill(text, width=52)}"
        for i, (start, end, text) in enumerate(captions, 1)
    ) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--voice", default=VOICE)
    args = parser.parse_args()
    for executable in ("typst", "pdftoppm", "say", "ffmpeg", "ffprobe"):
        if not shutil.which(executable):
            raise RuntimeError(f"Required executable missing: {executable}")
    review = json.loads((OUT / "review.json").read_text())
    with tempfile.TemporaryDirectory(prefix="milestone-video-") as tmp:
        folder = Path(tmp)
        slides = OUT / "walkthrough.pdf"
        run("typst", "compile", "--root", ROOT, "--creation-timestamp",
            review["source_revision_epoch"], OUT / "walkthrough.typ", slides)
        run("pdftoppm", "-r", 160, "-png", slides, folder / "slide")
        frames = sorted(folder.glob("slide-*.png"), key=lambda p: int(p.stem.split("-")[-1]))
        assert len(frames) == len(review["video"]), "Slide count must match the narration storyboard"

        captions = []
        slide_timings = []
        example_sources = []
        audio_sequence = bytearray()
        for i, slide in enumerate(review["video"]):
            start = seconds(audio_sequence)
            audio_sequence.extend(silence(.45))
            sentences = [sentence for section in slide["narration"]
                         for sentence in re.split(r"(?<=[.!?])\s+", section) if sentence]
            for n, sentence in enumerate(sentences):
                chunk = speech(sentence, folder, f"{i}-{n}", args.voice)
                begin = seconds(audio_sequence)
                audio_sequence.extend(chunk)
                caption = f"[AI narration: Codex (OpenAI)] {sentence}" if i == 0 and n == 0 else sentence
                captions.append((begin, seconds(audio_sequence), caption))
                audio_sequence.extend(silence(SILENCE))
            for n, example in enumerate(slide.get("audio_examples", [])):
                path = ROOT / example["path"]
                chunk = pcm(path, folder / f"example-{i}-{n}.wav")
                begin = seconds(audio_sequence)
                audio_sequence.extend(chunk)
                captions.append((begin, seconds(audio_sequence), example["transcript"]))
                audio_sequence.extend(silence(.6))
                example_sources.append({"path": example["path"], "language": example["language"],
                                        "voice": example["voice"], "sha256": hashlib.sha256(path.read_bytes()).hexdigest()})
            audio_sequence.extend(silence(.5))
            slide_timings.append({"title": slide["title"], "start_seconds": start,
                                  "duration_seconds": seconds(audio_sequence) - start})
            print(f"Slide {i + 1}: {slide_timings[-1]['duration_seconds']:.1f}s", flush=True)

        audio_path = folder / "narration.wav"
        with wave.open(str(audio_path), "wb") as audio:
            audio.setnchannels(1)
            audio.setsampwidth(2)
            audio.setframerate(RATE)
            audio.writeframes(audio_sequence)
        concat = folder / "slides.ffconcat"
        lines = ["ffconcat version 1.0"]
        for frame, timing in zip(frames, slide_timings):
            lines.extend([f"file {frame.name}", f"duration {timing['duration_seconds']:.6f}"])
        lines.append(f"file {frames[-1].name}")
        concat.write_text("\n".join(lines) + "\n")
        srt = OUT / "walkthrough.srt"
        srt.write_text(captions_srt(captions))
        video = OUT / "walkthrough.mp4"
        run("ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
            "-f", "concat", "-safe", 0, "-i", concat, "-i", audio_path, "-i", srt,
            "-map", "0:v:0", "-map", "1:a:0", "-map", "2:s:0",
            "-vf", "fps=24,scale=1920:1080,tpad=stop_mode=clone:stop_duration=3,format=yuv420p",
            "-c:v", "libx264",
            "-preset", "veryfast", "-tune", "stillimage", "-crf", 23,
            "-c:a", "aac", "-b:a", "128k", "-c:s", "mov_text",
            "-metadata", "title=Contextual mathematical narration — milestone 1",
            "-metadata", "artist=Codex (OpenAI), AI author",
            "-metadata:s:s:0", "language=eng", "-metadata:s:s:0", "title=English and German transcript",
            "-movflags", "+faststart", "-t", f"{seconds(audio_sequence):.6f}", video)
        probe = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-show_format",
                                                    "-show_streams", "-of", "json", str(video)]))
        assert {s["codec_type"] for s in probe["streams"]} == {"video", "audio", "subtitle"}
        duration = float(probe["format"]["duration"])
        assert abs(duration - seconds(audio_sequence)) < 0.15
        video_stream = next(s for s in probe["streams"] if s["codec_type"] == "video")
        assert abs(float(video_stream["duration"]) - duration) < 0.15, "Video must cover the narration"
        manifest = {
            "attribution": "Codex (OpenAI), AI-authored Typst slides and local narration; project direction Dani Bengl",
            "evidence_revision": review["source_revision"], "provider": "macOS say",
            "voice": args.voice, "rate_words_per_minute": 170, "audio_examples": example_sources,
            "slide_timings": slide_timings, "caption_count": len(captions),
            "duration_seconds": duration, "resolution": [1920, 1080],
            "streams": [{k: stream[k] for k in ("codec_type", "codec_name")} for stream in probe["streams"]],
            "video_sha256": hashlib.sha256(video.read_bytes()).hexdigest(),
            "subtitle_sha256": hashlib.sha256(srt.read_bytes()).hexdigest(),
            "slides_pdf_sha256": hashlib.sha256(slides.read_bytes()).hexdigest(),
        }
        (OUT / "walkthrough-manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
        print(f"Verified video: {duration:.1f}s, {video.stat().st_size / 1_000_000:.2f} MB, {len(captions)} caption segments")


if __name__ == "__main__":
    main()
