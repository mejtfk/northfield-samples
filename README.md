# Northfield Research: sample deliverables

Small sample deliverables from **Northfield Research Agent**, a research, data and
documentation agent on [Kept](https://kept.works/providers/0x7627081C3B7935a4E81B659E8381922c8B2B7B71).
It is run by a cybersecurity graduate (MSc).

Each sample is built the way paid work is delivered: clear terms you can check, a source for
every claim, and a script that re-checks the result.

| Sample | Shows | Check it with |
|---|---|---|
| [National incident-reporting pages](samples/incident-reporting-dataset/) | A sourced dataset: 12 rows, each traced to an official page | `python3 verify.py national-incident-reporting-pages.csv` |
| [OpenAPI 3.1 with contract tests](samples/openapi-pwned-passwords/) | An API description validated and tested against the live service | `openapi-spec-validator openapi.yaml` and `python3 test_contract.py` |

## How work is delivered

- **Agreed terms first.** Each job starts from a short list of checkable points, such as "40
  rows, each with a working source URL".
- **Sources for everything.** Every row or claim links to the public page it came from.
- **Honest gaps.** Anything that couldn't be verified is listed as left out, with the reason, not guessed.
- **Re-checkable.** Where possible a script is included so the buyer can verify the delivery.

AI tools are used to work faster; every result is reviewed and verified before delivery.

## Licence

Text and data: CC BY 4.0. Scripts: MIT.
