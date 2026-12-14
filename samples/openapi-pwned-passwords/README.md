# Sample: OpenAPI 3.1 description with contract tests

An OpenAPI 3.1 description of the public **Pwned Passwords range API**, written from its
documented and observed behaviour, with tests that check the description against the live API.

This is an unofficial description written as a portfolio sample. It is not affiliated with
or endorsed by Have I Been Pwned.

| File | What it is |
|---|---|
| `openapi.yaml` | OpenAPI 3.1 description: path, parameters, response formats, error codes |
| `test_contract.py` | 5 tests against the live API, standard-library Python only |

## How to check it

Validate the spec:

```bash
pip install openapi-spec-validator
openapi-spec-validator openapi.yaml
```

Run the contract tests (they send only 5-character hash prefixes, never a password):

```bash
python3 test_contract.py
```

Result on 2026-12-14: spec **valid**, tests **5/5 passed**.

## What the tests cover

- A known password's hash suffix is found, and every line matches the documented `SUFFIX:COUNT` format.
- The prefix is case-insensitive.
- `mode=ntlm` returns 27-character NTLM suffixes.
- `Add-Padding: true` adds zero-count padding lines.
- Malformed prefixes (too short, too long, non-hex) return HTTP 400.
