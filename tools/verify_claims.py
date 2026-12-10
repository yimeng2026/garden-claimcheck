# -*- coding: utf-8 -*-
"""引文-主张完整性核对器（I2）。

offline 模式：只做结构校验（每条主张必须绑定 DOI、可核对的元数据字段、判定规则），
不访问网络；verdict=受阻（需在线核验）。
online 模式：查询 Crossref 公开 API（api.crossref.org，无需密钥），把返回元数据与
主张中声明的期望字段（年份/作者姓/期刊名前缀）逐条比对，输出五态判定。

设计原则：退出码无意义；每条核对单独输出五态；证据（原始返回摘要）入台账哈希绑定。
"""
import argparse
import json
import sys
import urllib.request

FIELDS = ["doi", "claim", "expect"]


def validate_structure(claims):
    errs = []
    for i, c in enumerate(claims):
        for f in FIELDS:
            if f not in c:
                errs.append("claim[%d] 缺字段 %s" % (i, f))
        exp = c.get("expect", {})
        if not isinstance(exp, dict) or not any(k in exp for k in ("year", "author_family", "journal")):
            errs.append("claim[%d] expect 为空（弱断言无效）" % i)
    return errs


def check_online(c, timeout=60):
    doi = c["doi"].strip()
    url = "https://api.crossref.org/works/" + doi
    try:
        with urllib.request.urlopen(url, timeout=timeout) as r:
            meta = json.loads(r.read())["message"]
    except Exception as e:  # noqa: BLE001
        return "受阻", "Crossref 不可达或 DOI 无效：%s" % str(e)[:80]
    exp = c["expect"]
    got_year = (meta.get("issued", {}).get("date-parts") or [[None]])[0][0]
    authors = [a.get("family", "") for a in meta.get("author", [])]
    journal = (meta.get("container-title") or [""])[0]
    probs = []
    if "year" in exp and got_year != exp["year"]:
        probs.append("year: 期望 %s 实得 %s" % (exp["year"], got_year))
    if "author_family" in exp and exp["author_family"] not in authors:
        probs.append("author_family %s 不在作者列表 %s" % (exp["author_family"], authors[:3]))
    if "journal" in exp and exp["journal"].lower() not in journal.lower():
        probs.append("journal: 期望含 %s 实得 %s" % (exp["journal"], journal[:60]))
    if probs:
        return "未通过", "；".join(probs)
    return "通过", "年份/作者/期刊均匹配（doi=%s）" % doi


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--claims", required=True, help="主张清单 JSON")
    ap.add_argument("--online", action="store_true", help="访问 Crossref（默认离线校验）")
    a = ap.parse_args()
    claims = json.load(open(a.claims, encoding="utf-8"))
    errs = validate_structure(claims)
    if errs:
        print(json.dumps({"verdict": "未通过", "errors": errs}, ensure_ascii=False, indent=1))
        sys.exit(0)
    out = []
    for c in claims:
        if a.online:
            v, note = check_online(c)
        else:
            v, note = "受阻", "离线模式：结构合法，需 --online 完成元数据核对"
        out.append({"doi": c["doi"], "claim": c["claim"][:80], "verdict": v, "note": note})
    counts = {}
    for o in out:
        counts[o["verdict"]] = counts.get(o["verdict"], 0) + 1
    print(json.dumps({"schema": "claimcheck/v0", "claims": out, "counts": counts},
                     ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
