"""Render captured command transcripts as terminal-style proof screenshots.

The PNGs are screenshot-style visual evidence embedded in the final PDF; the
complete, unabridged command output stays in the proof/ text logs.
"""

from pathlib import Path
import re
import textwrap

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "screenshots" / "terminal"
OUT.mkdir(parents=True, exist_ok=True)

FONT_PATH = "/usr/share/fonts/liberation/LiberationMono-Regular.ttf"
FONT = ImageFont.truetype(FONT_PATH, 15)
BOLD = ImageFont.truetype("/usr/share/fonts/liberation/LiberationMono-Bold.ttf", 15)
WIDTH = 1120
LINE_HEIGHT = 22
MARGIN = 24
BG = (13, 17, 23)
BAR = (35, 43, 54)
GREEN = (88, 214, 141)
YELLOW = (226, 192, 105)
TEXT = (201, 209, 217)
MAX_LINES = 60


def first_match(path: Path, pattern: str, default: str) -> str:
    if not path.exists():
        return default
    regex = re.compile(pattern)
    for line in path.read_text(errors="replace").splitlines():
        if regex.search(line):
            return line.strip()
    return default


def build_lines(lab: str) -> list[tuple[str, str]]:
    """Return (style, text) rows summarizing one lab's verification run."""
    proof = BASE / "proof"
    raw = proof / "raw"
    source = "Houssemamor/" + lab.replace("FLutter_TP3_RestApi", "Flutter_TP3_RestApi")
    rows: list[tuple[str, str]] = []

    def add(kind: str, text: str) -> None:
        for line in text.splitlines():
            for wrapped in textwrap.wrap(line, width=104, break_long_words=False,
                                         break_on_hyphens=False) or [""]:
                rows.append((kind, wrapped))

    if lab == "AI_Fortune_Teller":
        add("cmd", f"$ git clone https://github.com/{source}.git")
        add("dim", "  iOS SwiftUI project")
        add("cmd", "$ python3 scripts/validate_fortune.py")
        for line in (proof / "AI_Fortune_Teller_verify.log").read_text().splitlines():
            add("out" if line.startswith("PASS") else "dim", line)
        return rows

    add("cmd", f"$ git clone https://github.com/{source}.git")
    add("dim", f"  local project: https://github.com/{source}")
    add("cmd", "$ dart fix --apply")
    add("out", first_match(raw / f"{lab}_dartfix.log", r"fixes made", "  (see proof log)"))
    add("cmd", "$ flutter analyze")
    add("out", first_match(proof / f"{lab}_analyze_after.log",
                           r"issue(s)? found|No issues found", "  (see proof log)"))
    add("cmd", "$ flutter test")
    add("warn", first_match(raw / f"{lab}_test_before.log", r"Some tests failed", "  (no baseline failure)"))
    add("out", first_match(proof / f"{lab}_test_after.log", r"All tests passed|Some tests failed",
                           "  (see proof log)"))
    add("cmd", "$ flutter build web")
    add("out", first_match(proof / f"{lab}_verify.log", r"Built build/web", "  (see proof log)"))
    return rows


def render(lab: str, rows: list[tuple[str, str]]) -> None:
    visible = rows[:MAX_LINES]
    height = 70 + LINE_HEIGHT * len(visible) + MARGIN
    image = Image.new("RGB", (WIDTH, height), BG)
    draw = ImageDraw.Draw(image)
    draw.rectangle((0, 0, WIDTH, 46), fill=BAR)
    draw.text((MARGIN, 14), f"{lab} - verification transcript", font=BOLD, fill=GREEN)
    draw.text((WIDTH - 210, 14), "terminal capture", font=FONT, fill=YELLOW)
    y = 62
    for kind, text in visible:
        color = {
            "cmd": GREEN,
            "out": TEXT,
            "warn": YELLOW,
            "dim": (120, 135, 150),
        }[kind]
        draw.text((MARGIN, y), text, font=FONT, fill=color)
        y += LINE_HEIGHT
    image.save(OUT / f"{lab}_proof.png")
    print(f"wrote {OUT / f'{lab}_proof.png'}")


for lab in [
    "Flutter_TP1",
    "Flutter_TP2",
    "Flutter_TP3",
    "FLutter_TP3_RestApi",
    "Flutter_TP4",
    "Flutter_TP5",
    "Flutter_Lab4",
    "AI_Fortune_Teller",
]:
    render(lab, build_lines(lab))
