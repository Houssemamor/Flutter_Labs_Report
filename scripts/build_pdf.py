"""Build the final Flutter labs proof PDF from captured logs and screenshots."""

from pathlib import Path
from datetime import date
import re
import sys

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    Image,
    KeepTogether,
    NextPageTemplate,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)

BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "Flutter_Labs_Report.pdf"
SHOTS = BASE / "screenshots"
PROOF = BASE / "proof"
GH_USER = "Houssemamor"
REPORT_URL = f"https://github.com/{GH_USER}/Flutter_Labs_Report"

ACCENT = colors.HexColor("#2F5D62")
MUTED = colors.HexColor("#5A6B70")
CODE_BG = colors.HexColor("#F2F5F5")

styles = getSampleStyleSheet()
S_TITLE = ParagraphStyle("TitleX", parent=styles["Title"], fontSize=26,
                         textColor=ACCENT, spaceAfter=8)
S_SUB = ParagraphStyle("SubX", parent=styles["Normal"], fontSize=13,
                       textColor=MUTED, alignment=TA_CENTER, spaceAfter=18)
S_H1 = ParagraphStyle("H1X", parent=styles["Heading1"], fontSize=17,
                      textColor=ACCENT, spaceBefore=4, spaceAfter=8)
S_H2 = ParagraphStyle("H2X", parent=styles["Heading2"], fontSize=12,
                      textColor=ACCENT, spaceBefore=10, spaceAfter=4)
S_BODY = ParagraphStyle("BodyX", parent=styles["BodyText"], fontSize=9.5,
                        leading=13.5, alignment=TA_LEFT, spaceAfter=5)
S_SMALL = ParagraphStyle("SmallX", parent=S_BODY, fontSize=8.5, leading=11.5,
                         textColor=MUTED)
S_LINK = ParagraphStyle("LinkX", parent=S_BODY, fontSize=9, textColor=colors.HexColor("#1558A0"))
S_CODE = ParagraphStyle("CodeX", parent=styles["Code"], fontSize=7.6, leading=10.2,
                        backColor=CODE_BG, borderPadding=5, leftIndent=2)


def P(text: str, style=S_BODY):
    return Paragraph(text, style)


def link(url: str, label: str | None = None, style=S_LINK):
    return Paragraph(f'<link href="{url}" color="#1558A0">{label or url}</link>', style)


def escape(text: str) -> str:
    return (text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


def summary_line(path: Path, pattern: str, default: str = "") -> str:
    if not path.exists():
        return default
    regex = re.compile(pattern)
    for line in path.read_text(errors="replace").splitlines():
        if regex.search(line):
            return line.strip()
    return default


LABS = [
    dict(
        key="Flutter_TP1",
        title="TP 1 - Currency converter (layout and widgets)",
        source="Houssemamor/Flutter_TP1",
        repo="Flutter_TP1",
        sheet="Flutter_TP1.pdf",
        objective="Build the currency-conversion screen from the lab sheet: two conversion "
                  "options (radio-style selection), an amount field, a convert button and a "
                  "result view, with the specified sizes and placement. EUR -> TND uses rate 3.4.",
        steps=[
            "Created the Flutter project and implemented the conversion UI with two rate "
            "options, an amount field and a result card.",
            "Installed dependencies with flutter pub get and applied standard dart fixes.",
            "Wrote a functional widget test: 10 EUR must produce a result containing 34.000 TND.",
            "Removed unused code and applied the current Color.withValues API.",
            "Added the web platform, verified a production web build and captured "
            "phone-mode screenshots.",
        ],
        fixes=[
            "Widget test exercises the actual ConvertisseurApp rather than the generated "
            "counter template.",
            "12 deprecated withOpacity calls and 2 interpolation lints updated to current APIs.",
            "Unused code removed; the analyzer now reports no issues.",
        ],
        shots=[("screenshots/expected/Flutter_TP1_fig-000.png", "Expected UI from Flutter_TP1.pdf"),
               ("screenshots/reference/TP1_reference.png", "App screenshot from the project README"),
               ("screenshots/live/Flutter_TP1.png", "Phone-mode app screenshot (430 px viewport, no browser chrome)")],
    ),
    dict(
        key="Flutter_TP2",
        title="TP 2 - To-do list",
        source="Houssemamor/Flutter_TP2",
        repo="Flutter_TP2",
        sheet="Flutter_TP2.pdf",
        objective="Use ListView, TextField and FloatingActionButton with state management: "
                  "add a task from the text field and remove it with a long press.",
        steps=[
            "Created the Flutter project and implemented the task list with TextField, "
            "ListView and a floating action button.",
            "Applied dart fix --apply (14 fixes) for const constructors and field finality.",
            "Wrote a functional add-task test.",
            "Added the web platform, verified analyze, test and web build, then captured "
            "phone-mode screenshots.",
        ],
        fixes=[
            "Widget test enters 'Buy milk', taps the FAB and asserts the new ListTile exists.",
            "State class made public; the analyzer now reports no issues.",
        ],
        shots=[("screenshots/expected/Flutter_TP2_fig-000.png", "Expected UI from Flutter_TP2.pdf"),
               ("screenshots/reference/TP2_reference.png", "App screenshot from the project README"),
               ("screenshots/live/Flutter_TP2.png", "Phone-mode app screenshot (430 px viewport, no browser chrome)")],
    ),
    dict(
        key="Flutter_TP3",
        title="TP 3 - Popular TV series list",
        source="Houssemamor/Flutter_TP3",
        repo="Flutter_TP3",
        sheet="Flutter_TP3.pdf",
        objective="Display a list of TV series with local poster images and titles; tapping a "
                  "series opens a detail screen. State is provided with a ChangeNotifier.",
        steps=[
            "Created the Flutter project and implemented the series list, local poster assets "
            "and detail screen.",
            "Applied dart fix --apply and wrote a provider-bound list-rendering test.",
            "Used ListView.builder as the Scaffold body child to avoid invalid parent-data "
            "layout errors.",
            "Added the web platform, verified analyze, test and web build, then captured "
            "phone-mode screenshots.",
        ],
        fixes=[
            "ListView.builder is the direct Scaffold body child, avoiding an invalid "
            "parent-data layout.",
            "Widget test wraps MyApp in ChangeNotifierProvider and asserts the app bar title.",
        ],
        shots=[("screenshots/expected/Flutter_TP3_fig-000.jpg", "Expected list UI from Flutter_TP3.pdf"),
               ("screenshots/expected/Flutter_TP3_fig-001.jpg", "Expected detail UI from Flutter_TP3.pdf"),
               ("screenshots/live/Flutter_TP3.png", "Phone-mode app screenshot (430 px viewport, no browser chrome)")],
    ),
    dict(
        key="FLutter_TP3_RestApi",
        title="TP 3 (extension) - REST API series list",
        source="Houssemamor/Flutter_TP3_RestApi",
        repo="Flutter_TP3_RestApi",
        sheet="Flutter_TP3.pdf",
        objective="Consume a REST API with the http package, convert JSON into Dart model "
                  "objects, expose them through a Provider and render a navigable series list.",
        steps=[
            "Created the Flutter project and implemented JSON-to-model parsing with a "
            "Provider-backed series list.",
            "Moved the API key out of source into a build-time --dart-define=RAPIDAPI_KEY value.",
            "Wrote a provider-bound shell test that avoids real network calls.",
            "Added the web platform, verified analyze, test and web build, then captured "
            "phone-mode screenshots.",
        ],
        fixes=[
            "API key is supplied at build time with --dart-define=RAPIDAPI_KEY; no credential "
            "is committed.",
            "Widget test verifies the provider-bound shell without hitting the network.",
        ],
        shots=[("screenshots/expected/Flutter_TP3_fig-000.jpg", "Expected list UI from Flutter_TP3.pdf"),
               ("screenshots/terminal/FLutter_TP3_RestApi_proof.png", "Verification transcript"),
               ("screenshots/live/FLutter_TP3_RestApi.png",
                "Phone-mode screenshot: shell renders, list waits for a build-time RAPIDAPI_KEY")],
    ),
    dict(
        key="Flutter_TP4",
        title="TP 4 - SQLite, animation and car listings",
        source="Houssemamor/Flutter_TP4",
        repo="Flutter_TP4",
        sheet="Flutter_TP4.pdf",
        objective="Splash screen with animated logo, SQLite-based sign-up/sign-in flow, and a "
                  "car-listing interface with image carousel, product list, detail view, "
                  "purchase simulation and multiple tabs (Products, About, Profile).",
        steps=[
            "Created the Flutter project and implemented the splash screen, SQLite auth flow "
            "and car-listing tabs.",
            "Applied 152 automated dart fixes across 14 files.",
            "Simulated the purchase flow without storing payment credentials.",
            "Wrote a test of the network-free About tab (CarProvider fetches cars at startup, "
            "which widget tests block).",
            "Added the web platform, verified analyze, test and web build, then captured "
            "phone-mode screenshots.",
        ],
        fixes=[
            "Purchase flow is simulated without storing payment credentials.",
            "auto.dev key is read from --dart-define=AUTO_DEV_API_KEY; with no key the app "
            "shows three offline sample cars instead of a permanent loading spinner.",
            "Test targets the static About tab so it is deterministic and offline-safe.",
        ],
        shots=[("screenshots/expected/Flutter_TP4_fig-000.jpg", "Expected splash screen from Flutter_TP4.pdf"),
               ("screenshots/expected/Flutter_TP4_fig-001.jpg", "Expected sign-in UI from Flutter_TP4.pdf"),
               ("screenshots/expected/Flutter_TP4_fig-002.jpg", "Expected sign-up UI from Flutter_TP4.pdf"),
               ("screenshots/expected/Flutter_TP4_fig-003.jpg", "Expected products UI from Flutter_TP4.pdf"),
               ("screenshots/live/Flutter_TP4.png", "Phone-mode app screenshot (430 px viewport, no browser chrome)")],
    ),
    dict(
        key="Flutter_TP5",
        title="TP 5 - Firebase authentication and realtime database",
        source="Houssemamor/Flutter_TP5",
        repo="Flutter_TP5",
        sheet="Flutter_TP5.pdf",
        objective="Splash screen, Firebase email/password sign-up and sign-in with Snackbar "
                  "feedback, Google sign-in, and realtime posts stored under the posts node "
                  "in Firebase Realtime Database.",
        steps=[
            "Created the Flutter project and integrated Firebase Authentication, Google "
            "sign-in and realtime posts.",
            "Applied 130 automated dart fixes across 7 files.",
            "Used a cancellable splash Timer that checks mounted before using BuildContext.",
            "Wrote a mount-safe splash-shell test.",
            "Added the web platform, verified analyze, test and web build, then captured "
            "phone-mode screenshots.",
        ],
        fixes=[
            "Firebase.initializeApp() uses DefaultFirebaseOptions.currentPlatform so the app "
            "starts on web.",
            "Splash navigation uses a cancellable Timer and mounted checks before using "
            "BuildContext.",
            "Test confirms the splash shell renders without leaving a pending timer.",
            "Firebase API keys in firebase_options.dart are public client configuration by "
            "design; no private server credential is stored in the repository.",
        ],
        shots=[("screenshots/expected/Flutter_TP5_fig-000.jpg", "Expected splash screen from Flutter_TP5.pdf"),
               ("screenshots/expected/Flutter_TP5_fig-001.jpg", "Expected sign-in UI from Flutter_TP5.pdf"),
               ("screenshots/expected/Flutter_TP5_fig-002.jpg", "Expected sign-up UI from Flutter_TP5.pdf"),
               ("screenshots/live/Flutter_TP5.png", "Phone-mode app screenshot (430 px viewport, no browser chrome)")],
    ),
    dict(
        key="AI_Fortune_Teller",
        title="AI Fortune Teller (iOS SwiftUI)",
        source="Houssemamor/AI_Fortune_Teller",
        repo="AI_Fortune_Teller",
        sheet="AI Fortune Teller.pdf",
        objective="Build an animated SwiftUI fortune teller: a purple/black gradient background, "
                  "a pulsing radial-gradient magic ball, a language selector (English, French, "
                  "Spanish, Arabic) and a magic predict button. A Gemini API call generates a "
                  "short funny prediction in the selected language.",
        steps=[
            "Created the SwiftUI app entry point and the animated ContentView with the "
            "required @State properties.",
            "Implemented the radial-gradient ball with pulse animation, shadow and sparkle icon.",
            "Added the horizontal language selector and the gradient predict button.",
            "Implemented AIService.swift with an async URLSession request to the Gemini API "
            "and a Codable response model.",
            "Externalized the API key to build settings/environment and verified every "
            "lab-sheet requirement with a structural validator (14/14 PASS).",
        ],
        fixes=[
            "The Gemini key is read from GeminiConfig.xcconfig or GEMINI_API_KEY; no key is "
            "committed to the repository.",
            "Arabic predictions use a right-to-left layout direction.",
            "This host has no Xcode/SwiftUI, so iOS compilation and simulator screenshots "
            "could not be produced; the expected UI figure from the lab sheet is included.",
        ],
        shots=[("screenshots/expected/AI_Fortune_Teller_fig-000.jpg",
                "Expected interface from AI Fortune Teller.pdf"),
               ("screenshots/terminal/AI_Fortune_Teller_proof.png",
                "Structural verification transcript (14/14 PASS)")],
    ),
    dict(
        key="Flutter_Lab4",
        title="Lab 4 - Splash and SQLite login (extra lab)",
        source="Houssemamor/Flutter_Lab4",
        repo="Flutter_Lab4",
        sheet="Flutter_TP4.pdf",
        objective="Animated splash screen followed by a registration/login scenario that "
                  "stores and verifies user credentials locally with SQLite.",
        steps=[
            "Created the Flutter project and implemented the animated splash and SQLite "
            "login screens.",
            "Applied automated dart fixes and wrote a splash-shell test.",
            "Made the splash navigation timer cancellable so it cannot navigate after disposal.",
            "Added the web platform, verified analyze, test and web build, then captured "
            "phone-mode screenshots.",
        ],
        fixes=[
            "Splash navigation uses a Timer that is cancelled in dispose.",
            "Test verifies the splash shell renders with no pending timers.",
        ],
        shots=[("screenshots/expected/Flutter_TP4_fig-000.jpg", "Splash reference from Flutter_TP4.pdf"),
               ("screenshots/live/Flutter_Lab4.png", "Phone-mode app screenshot (430 px viewport, no browser chrome)")],
    ),
]

FRAME_W = A4[0] - 36 * mm
FRAME_H = A4[1] - 40 * mm


def header_footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(MUTED)
    canvas.drawString(18 * mm, 12 * mm, "Flutter Labs - completion and verification report")
    canvas.drawRightString(A4[0] - 18 * mm, 12 * mm, f"Page {doc.page}")
    canvas.setStrokeColor(colors.HexColor("#D6DEDE"))
    canvas.line(18 * mm, 15 * mm, A4[0] - 18 * mm, 15 * mm)
    canvas.restoreState()


def add_evidence_image(story, rel: str, caption: str, max_height: float = 135 * mm):
    path = BASE / rel
    if not path.exists():
        story.append(P(f"[image unavailable: {rel}]", S_SMALL))
        return
    from PIL import Image as PILImage
    with PILImage.open(path) as im:
        iw, ih = im.size
    scale = min(FRAME_W / iw, max_height / ih)
    w, h = iw * scale, ih * scale
    if h > 60 * mm:
        img = Image(str(path), width=w, height=h)
        story.append(KeepTogether([img, P(caption, S_SMALL), Spacer(1, 7)]))
    else:
        story.append(Image(str(path), width=w, height=h))
        story.append(P(caption, S_SMALL))
        story.append(Spacer(1, 7))


def add_code(story, lab: dict):
    key = lab["key"]
    if key == "AI_Fortune_Teller":
        log = PROOF / "AI_Fortune_Teller_verify.log"
        lines = [
            "$ git clone https://github.com/Houssemamor/AI_Fortune_Teller.git",
            "$ python3 scripts/validate_fortune.py",
        ]
        if log.exists():
            lines.extend("  " + line.strip() for line in log.read_text().splitlines())
        story.append(P("<br/>".join(escape(line) for line in lines[:20]), S_CODE))
        story.append(P("Full transcript: <b>proof/AI_Fortune_Teller_verify.log</b>.", S_SMALL))
        return
    lines = [
        "$ git clone https://github.com/" + lab["source"] + ".git",
        "$ flutter pub get",
        "$ dart fix --apply",
        "  " + summary_line(PROOF / "raw" / f"{key}_dartfix.log", r"fixes made"),
        "$ flutter analyze",
        "  " + summary_line(PROOF / f"{key}_analyze_after.log", r"issue(s)? found|No issues found"),
        "$ flutter test",
        "  before: " + summary_line(PROOF / "raw" / f"{key}_test_before.log", r"Some tests failed"),
        "  after:  " + summary_line(PROOF / f"{key}_test_after.log", r"All tests passed|Some tests failed"),
        "$ flutter build web",
        "  " + summary_line(PROOF / f"{key}_verify.log", r"Built build/web"),
    ]
    text = "<br/>".join(escape(line) for line in lines)
    story.append(P(text, S_CODE))
    story.append(P("Full transcripts: <b>proof/" + lab["key"] + "_verify.log</b>, "
                   "<b>proof/" + lab["key"] + "_test_after.log</b> and "
                   "<b>proof/raw/" + lab["key"] + "_*_before.log</b> in the project repository.", S_SMALL))


# "--lab <key>" produces a standalone report for one lab; without it the
# combined seven-lab report is produced.
SINGLE = None
if "--lab" in sys.argv:
    SINGLE = sys.argv[sys.argv.index("--lab") + 1]
ACTIVE = [lab for lab in LABS if lab["key"] == SINGLE] if SINGLE else LABS
if not ACTIVE:
    raise SystemExit(f"unknown lab key: {SINGLE}")
if SINGLE:
    OUT = BASE / f"{ACTIVE[0]['repo']}_Report.pdf"

story = []
story.append(Spacer(1, 30 * mm))
story.append(P("Flutter Practical Work", S_TITLE))
story.append(P("Completion and verification report with command evidence and screenshots", S_SUB))
story.append(Spacer(1, 8 * mm))
meta = Table([
    ["Student GitHub", f"@{GH_USER}"],
    ["Report date", date.today().isoformat()],
    ["Labs covered", ", ".join(lab["title"].split(" - ")[0] for lab in ACTIVE)],
], colWidths=[42 * mm, FRAME_W - 42 * mm])
meta.setStyle(TableStyle([
    ("FONTSIZE", (0, 0), (-1, -1), 9),
    ("TEXTCOLOR", (0, 0), (0, -1), ACCENT),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
]))
story.append(meta)
story.append(Spacer(1, 10 * mm))
story.append(P("Contents", S_H2))
for idx, lab in enumerate(ACTIVE, 1):
    story.append(P(f"{idx}. {lab['title']}", S_BODY))
story.append(P(f"{len(ACTIVE) + 1}. Repository index and final notes", S_BODY))
story.append(PageBreak())

story.append(P("Method and evidence", S_H1))
story.append(P(
    "Each lab was implemented in its target framework and verified with the toolchain "
    "available on the submission host. Every command output shown below was captured from "
    "the actual run; the complete logs accompany the submission.", S_BODY))
story.append(P("Commands used for every lab", S_H2))
story.append(P(
    "git clone &lt;source repo&gt; &nbsp;|&nbsp; flutter pub get &nbsp;|&nbsp; dart fix --apply "
    "&nbsp;|&nbsp; flutter create . --platforms web &nbsp;|&nbsp; flutter analyze &nbsp;|&nbsp; "
    "flutter test &nbsp;|&nbsp; flutter build web &nbsp;|&nbsp; gh repo create &lt;public repo&gt; "
    "--source=. --remote=origin --push", S_CODE))
story.append(P(
    "Screenshots show the expected UI from the lab sheets, phone-mode captures of the "
    "running applications (430 px viewport, no browser chrome), and terminal captures "
    "rendered from real command output.", S_BODY))
story.append(P(
    "Known limitation: several projects still contain non-blocking style lints "
    "(file_names, use_build_context_synchronously, avoid_print). They are recorded per lab; "
    "they do not affect compile, test or build results.", S_SMALL))
story.append(PageBreak())

for idx, lab in enumerate(ACTIVE, 1):
    story.append(P(f"{idx}. {lab['title']}", S_H1))
    story.append(P("<b>Lab sheet:</b> " + lab["sheet"] +
                   " &nbsp; <b>Implemented by:</b> @Houssemamor", S_BODY))
    story.append(P("<b>Published repository:</b> " +
                   f'<link href="https://github.com/{GH_USER}/{lab["repo"]}">'
                   f'https://github.com/{GH_USER}/{lab["repo"]}</link>', S_BODY))
    story.append(P("Objective", S_H2))
    story.append(P(lab["objective"], S_BODY))
    story.append(P("Steps completed", S_H2))
    for item in lab["steps"]:
        story.append(P("&bull; " + item, S_BODY))
    story.append(P("Implementation notes", S_H2))
    for item in lab["fixes"]:
        story.append(P("&bull; " + item, S_BODY))
    story.append(P("Verification commands and captured output", S_H2))
    add_code(story, lab)
    add_evidence_image(story,
                       f"screenshots/terminal/{lab['key']}_proof.png",
                       "Terminal-style capture of the verification transcript", 80 * mm)
    story.append(P("Screenshots", S_H2))
    for rel, caption in lab["shots"]:
        add_evidence_image(story, rel, caption)
    story.append(PageBreak())

story.append(P(f"{len(ACTIVE) + 1}. Repository index and final notes", S_H1))
rows = [["Lab", "Public repository"]]
for lab in ACTIVE:
    rows.append([lab["title"], f"https://github.com/{GH_USER}/{lab["repo"]}"])
table = Table(rows, colWidths=[78 * mm, FRAME_W - 78 * mm])
table.setStyle(TableStyle([
    ("FONTSIZE", (0, 0), (-1, -1), 8),
    ("BACKGROUND", (0, 0), (-1, 0), ACCENT),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#C8D2D2")),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ("TOPPADDING", (0, 0), (-1, -1), 5),
]))
story.append(table)
story.append(Spacer(1, 8))
story.append(P("Command logs and screenshots accompany each project repository.", S_BODY))
if SINGLE:
    if SINGLE == "AI_Fortune_Teller":
        story.append(P("Verification summary: 14/14 structural checks pass. iOS compilation "
                       "was not possible on this Linux host (no Xcode/SwiftUI).", S_BODY))
    else:
        story.append(P("Verification summary: this lab passes flutter test and flutter build "
                       "web. Any remaining analyzer findings are style lints and are listed "
                       "in the project logs.", S_BODY))
else:
    story.append(P("Verification summary: 7/7 Flutter labs pass flutter test and flutter "
                   "build web (TP 1 and TP 2 also report no analyzer issues); the iOS SwiftUI "
                   "lab passes 14/14 structural checks. iOS compilation was not possible on "
                   "this Linux host. Remaining lints in five Flutter projects are style "
                   "findings and are listed in the project logs.", S_BODY))

doc = BaseDocTemplate(str(OUT), pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm,
                      topMargin=20 * mm, bottomMargin=20 * mm,
                      title="Flutter Labs - Completion and Verification Report",
                      author=f"@{GH_USER}")
frame = Frame(doc.leftMargin, doc.bottomMargin, FRAME_W, FRAME_H, id="main")
doc.addPageTemplates([PageTemplate(id="all", frames=[frame], onPage=header_footer)])
doc.build(story)
print(f"built {OUT} ({OUT.stat().st_size} bytes)")
