"""Local MathCAT adapter. AI author: Codex (OpenAI)."""
import argparse
import os
import subprocess
import sys
from pathlib import Path
from xml.etree import ElementTree

DEFAULT_BINARY = (
    Path(__file__).resolve().parents[1]
    / "reproductions/mathml-intent/mathcat/target/debug/narration-mathcat-probe"
)
STYLES = ("SimpleSpeak", "ClearSpeak")


class MathCAT:
    """Invoke the existing pinned Rust probe with structured MathML."""

    def __init__(self, binary=None):
        self.binary = Path(binary or os.environ.get("MATHCAT_BINARY", DEFAULT_BINARY)).resolve()
        self.version = self._invoke("--version")
        if self.version != "0.7.2":
            raise RuntimeError(f"Expected MathCAT 0.7.2, got {self.version}")

    def _invoke(self, *arguments):
        try:
            result = subprocess.run(
                [str(self.binary), *arguments], capture_output=True, text=True, timeout=20
            )
        except (OSError, subprocess.TimeoutExpired) as error:
            raise RuntimeError(f"MathCAT invocation failed: {error}") from error
        if result.returncode or not result.stdout.strip():
            raise RuntimeError(f"MathCAT failed ({result.returncode}): {result.stderr.strip()}")
        return result.stdout.strip()

    def speak(self, mathml, *, language="en", style="SimpleSpeak"):
        """Return verbatim engine speech (including pronunciation spellings and pauses).

        Raises on invalid XML or engine failure. Accepts a complete MathML math element.
        A successful rendering does not resolve mathematical ambiguity.
        """
        if style not in STYLES:
            raise ValueError(f"Unknown speech style: {style}")
        root = ElementTree.fromstring(mathml)
        if root.tag not in ("math", "{http://www.w3.org/1998/Math/MathML}math"):
            raise ValueError("Expected a MathML math element")
        return self._invoke(language, style, mathml)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--binary", type=Path)
    parser.add_argument("--language", default="en")
    parser.add_argument("--style", choices=STYLES, default="SimpleSpeak")
    parser.add_argument("source", nargs="?", type=Path, help="MathML file; default stdin")
    args = parser.parse_args()
    try:
        mathml = args.source.read_text() if args.source else sys.stdin.read()
        print(MathCAT(args.binary).speak(mathml, language=args.language, style=args.style))
    except (RuntimeError, ValueError, OSError, ElementTree.ParseError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
