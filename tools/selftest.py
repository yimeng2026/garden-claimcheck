"""自测：结构校验 + 用固定 Crossref 样例做离线判定（不访问网络）。"""
import json
import os
import sys
import urllib.request

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "tools"))


class FakeResp:
    def __init__(self, payload):
        self._p = payload

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False

    def read(self):
        return json.dumps({"message": self._p}).encode("utf-8")


import verify_claims as vc  # noqa: E402

claims = json.load(open(os.path.join(REPO, "examples", "claims.example.json"),
                        encoding="utf-8"))["claims"]
errs = vc.validate_structure(claims)
assert not errs, errs
fixture = json.load(open(os.path.join(REPO, "fixtures", "crossref.sample.json"),
                         encoding="utf-8"))["message"]
urllib.request.urlopen = lambda url, timeout=60: FakeResp(fixture)
v, note = vc.check_online(claims[0])
assert v == "通过", (v, note)
print("selftest OK:", v, note[:60])
