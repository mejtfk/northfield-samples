"""Contract tests: check the live API behaves as openapi.yaml describes.

Usage: python3 test_contract.py
Standard library only. Sends only 5-character hash prefixes, never a password or full hash.
"""
import hashlib, re, urllib.error, urllib.request

BASE = "https://api.pwnedpasswords.com"
LINE_SHA1 = re.compile(r"^[0-9A-F]{35}:\d+$")
LINE_NTLM = re.compile(r"^[0-9A-F]{27}:\d+$")


def get(path, headers=None):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": "openapi-contract-test", **(headers or {})})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, r.headers.get("Content-Type", ""), r.read().decode()
    except urllib.error.HTTPError as e:
        return e.code, e.headers.get("Content-Type", ""), e.read().decode()


def lines(body):
    return [l for l in body.splitlines() if l.strip()]


def test_sha1_lookup_finds_known_password():
    full = hashlib.sha1(b"password").hexdigest().upper()  # hashed locally
    status, ctype, body = get(f"/range/{full[:5]}")
    assert status == 200 and ctype.startswith("text/plain")
    rows = lines(body)
    assert rows and all(LINE_SHA1.match(l) for l in rows)
    counts = dict(l.split(":") for l in rows)
    assert int(counts[full[5:]]) > 0


def test_prefix_is_case_insensitive():
    assert get("/range/5baa6")[2] == get("/range/5BAA6")[2]


def test_ntlm_mode_returns_27_char_suffixes():
    status, _, body = get("/range/8846F?mode=ntlm")
    assert status == 200 and all(LINE_NTLM.match(l) for l in lines(body))


def test_padding_adds_zero_count_lines():
    _, _, body = get("/range/5BAA6", {"Add-Padding": "true"})
    assert any(l.endswith(":0") for l in lines(body))


def test_invalid_prefix_returns_400():
    for bad in ("5BAA", "XYZ12", "5BAA61"):
        assert get(f"/range/{bad}")[0] == 400, bad


if __name__ == "__main__":
    tests = [f for n, f in sorted(globals().items()) if n.startswith("test_")]
    failed = 0
    for t in tests:
        try:
            t(); print("PASS", t.__name__)
        except AssertionError as e:
            failed += 1; print("FAIL", t.__name__, e)
    print(f"\n{len(tests) - failed}/{len(tests)} passed")
    raise SystemExit(1 if failed else 0)
