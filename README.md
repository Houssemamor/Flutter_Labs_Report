# Flutter Labs - completion and verification report

Combined report: [Flutter_Labs_Report.pdf](Flutter_Labs_Report.pdf)

Individual lab reports (phone-mode screenshots):
- TP 1: [Flutter_TP1_Report.pdf](Flutter_TP1_Report.pdf)
- TP 2: [Flutter_TP2_Report.pdf](Flutter_TP2_Report.pdf)
- TP 3: [Flutter_TP3_Report.pdf](Flutter_TP3_Report.pdf)
- TP 3 REST API: [Flutter_TP3_RestApi_Report.pdf](Flutter_TP3_RestApi_Report.pdf)
- TP 4: [Flutter_TP4_Report.pdf](Flutter_TP4_Report.pdf)
- TP 5: [Flutter_TP5_Report.pdf](Flutter_TP5_Report.pdf)
- Lab 4: [Flutter_Lab4_Report.pdf](Flutter_Lab4_Report.pdf)
- AI Fortune Teller (iOS SwiftUI): [AI_Fortune_Teller_Report.pdf](AI_Fortune_Teller_Report.pdf)

Seven Flutter labs and one iOS SwiftUI lab were implemented and verified with the toolchain available on the submission host.
Each lab has its own public repository and an individual report.

| Lab | Public repository | Test | Web build |
| --- | --- | --- | --- |
| TP 1 - currency converter | https://github.com/Houssemamor/Flutter_TP1 | pass | pass |
| TP 2 - to-do list | https://github.com/Houssemamor/Flutter_TP2 | pass | pass |
| TP 3 - series list | https://github.com/Houssemamor/Flutter_TP3 | pass | pass |
| TP 3 - REST API extension | https://github.com/Houssemamor/Flutter_TP3_RestApi | pass | pass |
| TP 4 - SQLite / animation / cars | https://github.com/Houssemamor/Flutter_TP4 | pass | pass |
| TP 5 - Firebase / realtime database | https://github.com/Houssemamor/Flutter_TP5 | pass | pass |
| Lab 4 - splash / SQLite login | https://github.com/Houssemamor/Flutter_Lab4 | pass | pass |
| AI Fortune Teller (iOS SwiftUI) | https://github.com/Houssemamor/AI_Fortune_Teller | 14/14 static checks | n/a (no Xcode on host) |

Contents of this repository:

- `Flutter_Labs_Report.pdf` - final report with commands, screenshots and repository links.
- `proof/` - full command transcripts, including before/after test results.
- `screenshots/expected/` - UI figures from the lab sheets.
- `screenshots/reference/` - screenshots published in correction READMEs.
- `screenshots/phone/` and `screenshots/live/` - phone-mode app screenshots (430 px viewport, no browser chrome).
- `screenshots/terminal/` - terminal-style captures of the verification transcripts.
- `scripts/` - scripts used to render evidence, capture screens, build the PDF and publish repos.

Reproduce the verification in any lab repository:

    flutter pub get
    dart fix --apply
    flutter analyze
    flutter test
    flutter build web

No credentials are committed: the RapidAPI and auto.dev keys are build-time
`--dart-define` values, and commented-out PayPal credentials in the TP 4
correction were removed. Firebase API keys are public client configuration.
