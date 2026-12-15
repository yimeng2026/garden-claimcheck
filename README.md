# I2 引文-主张完整性核对器 · 千界花园（I 系）


> [!NOTE]
> **📌 仓库状态** · 🟢 活跃 · `Python` · 最近推送 2026-12-15 · 27 次提交 · **千界花园 I2 系**
> 🏠 [账户主页](https://github.com/yimeng2026) ｜ 🗂 [全目录 garden-index](https://github.com/yimeng2026/garden-index) ｜ 📜 [运营登记 garden-registry](https://github.com/yimeng2026/garden-registry)

每条公开主张必须绑定 DOI 与可核对的元数据期望（年份/作者/期刊），由工具对照 Crossref 公开 API 逐条输出五态判定；离线模式只做结构校验并如实输出「受阻」。

**文档**：docs/立项说明书.md、docs/数据纪律.md、docs/复用矩阵.md、templates/、ledger/。**专利**：patents/ 专利判定：不立 —— 与现有文献管理与引文核对工具（含商业化 ELN/文献数据库功能）碰撞风险高，方法本身接近现有技术；以 MIT 公开为最优

## 仓库档案

| 项 | 值 |
|---|---|
| 一句话定位 | 引文-主张完整性核对器 |
| 所属体系 | 千界花园 I2 系 |
| 主语言 | Python |
| 提交 / 最近推送 | 27 次提交 / 2026-12-15 |
| 当前状态 | 🟢 活跃 |
| 根目录内容 | `LICENSE` `NOTICE.md` `SECURITY.md` `docs/` `examples/` `fixtures/` `ledger/` `patents/` `templates/` `tools/` |

> 本仓公开的是**方法、模板与可核对记录**，不是既成结论。判定与数字以带锚点的 `docs/` / `ledger/` 记录为准；未经外部复核的主张一律默认 **Suspended**，编译或自检通过不等于语义正确。

## 状态与许可

- **状态**：🟢 活跃 —— GitHub `archived=false`，默认分支 `main`。上表「提交 / 最近推送」是 2026-12-15 的快照，之后每次提交都会改变它。
- **许可**：双许可，以 [LICENSE](LICENSE) 为准 —— 文档与模板（README、`docs/`、`templates/` 等）**CC BY 4.0**；源代码、脚本与测试（`tools/verify_claims.py`、`tools/selftest.py`）**MIT**。GitHub 许可证识别结果为 Other（自定义双许可文本），不是单一 SPDX 许可证。
- **归属与安全**：体系归属与署名见 [NOTICE.md](NOTICE.md)；漏洞请按 [SECURITY.md](SECURITY.md) 私下报告，不要开公开 issue。

## 目录说明

| 目录 | 用途 |
|---|---|
| `tools/` | `verify_claims.py` 引文-主张核对器 + `selftest.py` 离线自测 |
| `examples/` | 主张清单示例 |
| `fixtures/` | Crossref 返回样例（离线自测用） |
| `docs/` | 立项说明书、数据纪律、复用矩阵、结项前置清单 |
| `templates/` | 预注册模板、阶段门评审表 |
| `ledger/` | 追加式台账：每条判定的五态结论与原始文件哈希，只追加不改写（当前仅表头，无判定行） |
| `patents/` | 专利判定说明（不立/模板/草案） |

## 复现命令

```bash
# 离线自测（与 CI 一致）
python3 tools/selftest.py

# 语法自检
python3 -m compileall -q .

# 跑核对器：examples/claims.example.json 是 {"claims": [...]} 对象，工具按顶层数组解析，
# 需先把数组取出来再喂给 --claims
python3 -c 'import json; d=json.load(open("examples/claims.example.json", encoding="utf-8")); json.dump(d["claims"], open("/tmp/claims.array.json","w",encoding="utf-8"), ensure_ascii=False)'
python3 tools/verify_claims.py --claims /tmp/claims.array.json

# 在线核验（访问 api.crossref.org，无需密钥）
python3 tools/verify_claims.py --claims /tmp/claims.array.json --online
```

**已知限制（已在本机复现）**：
- `python3 tools/verify_claims.py --claims examples/claims.example.json` 直接跑会抛 `AttributeError: 'str' object has no attribute 'get'`（工具按顶层数组解析，示例是对象）；本仓不改代码与示例，按上面的方式取出数组即可。
- 已在本机（Linux，Python 3.13，2026-12-15）验证：`selftest.py` 输出 `selftest OK`；数组形式的离线模式返回「受阻」（结构合法、需在线核验）；加 `--online` 后示例 DOI `10.1038/s41586-026-11205-z` 返回「通过」。在线判定依赖 Crossref 当时的元数据，不同时间重跑结果可能不同。

CI 另有 structure 与 ledger validation 两步，见 `.github/workflows/ci.yml`。

## 🔗 关联项目

| 项目 | 关系 |
|---|---|
| [garden-fcf](https://github.com/yimeng2026/garden-fcf) | claimcheck 字段内嵌 |
| [evidence-schema](https://github.com/yimeng2026/evidence-schema) | 引文完整性对齐 |
| [garden-cea](https://github.com/yimeng2026/garden-cea) / [garden-device-briefs](https://github.com/yimeng2026/garden-device-briefs) | 语料：七论与 P1–P6 的引文-主张核对对象 |

**完整目录**：[garden-index](https://github.com/yimeng2026/garden-index)
