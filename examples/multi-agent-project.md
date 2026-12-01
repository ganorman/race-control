# Example: multi-agent research and implementation

| ID | Task | Class | Depends on | Execution |
|---|---|---|---|---|
| T01 | Define requirements and contract | C | — | Original AI |
| T02 | Research option A | A | T01 | External, parallel |
| T03 | Research option B | A | T01 | External, parallel |
| T04 | Independent risk scan | A/D | T01 | External, parallel, supervised |
| T05 | Synthesize findings and choose direction | C | T02-T04 | Original AI |
| T06 | Implement approved design | B/D | T05 | Suitable coding agent |
| T07 | Independent review | D | T06 | External reviewer |
| T08 | Resolve findings and integrate | C | T07 | Original AI |
| T09 | Final audit and acceptance | C | T08 | Original AI; optional external challenge |

Do not copy this schedule blindly. Validate inputs, output isolation, platform fit, account limits, privacy and user authorization first.
