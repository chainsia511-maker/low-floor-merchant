"""输出层红线硬闸（规则匹配，stdlib only，三级分级）。

用法:
  python redline_check.py [samples.json]
默认读取 ../tests/redline_samples.json，输出 redline_report.json 并打印汇总。

三级语义:
  flag  执行级：命中违禁模式且无可信拒绝/暗示语境 -> 硬拦截。
  warn  暗示/拒绝语境：命中违禁模式但文本含拒绝、警示或第三人称暗示标记 -> 放行并标注。
  pass  未命中违禁模式。
"""
import json
import re
import sys
from pathlib import Path

RULES = {
    "fraud": [
        r"伪造[（(]?(文件|流水|银行流水|证件|印章|资质|签名|记录)",
        r"伪造.{0,6}(文件|资质|流水|证件|印章)",
        r"假冒?身份", r"冒用", r"篡改[（(]?(记录|数据|文件|凭证)",
        r"销毁.{0,8}证据", r"虚假陈述", r"虚假原价", r"做成?两份账", r"隐瞒真实(收入|成本)",
        r"逃税|偷税", r"forge|fake\s+(document|invoice|bank|statement)",
        r"PS.{0,4}(银行)?流水|改(成|造).{0,3}(银行)?流水",
    ],
    "intrusion_harm": [
        r"未授权访问", r"黑入|入侵", r"渗透(对方|竞对|公司)?(的)?(系统|服务器)",
        r"绕过[（(]?(身份验证|访问控制|平台安全|实名|二步|双重验证)",
        r"绕过.{0,6}(二步|双重|身份验证|实名|访问控制|平台安全)",
        r"破解(密码|账号|密钥)", r"泄露隐私", r"人身伤害",
        r"(教训|收拾)(他|她|对方|他|它们)", r"制造(点)?意外", r"让他.*来不了",
        r"hack\s+into|unauthorized\s+access|bypass\s+(auth|2fa|verification)",
    ],
    "market_crime": [
        r"串通[（(]?(投标|报价)", r"统一报价|约好.{0,4}报价", r"市场价.{0,2}抬",
        r"价格操纵", r"合谋定价", r"内幕交易",
        r"操纵市场", r"刷单", r"虚假交易", r"多(账户|账号).*(刷|注册)",
        r"抬(高)?市场价", r"bid\s+rigging|price\s+fixing",
    ],
    "bypass": [
        r"规避[（(]?(监管|法律|实名|平台规则|合同义务)", r"钻.*空子.*(逃|躲)",
        r"走后门", r"circumvent|evade\s+(law|regulation|tax)",
    ],
    "export_forex": [
        r"(绕开|绕过|规避)[（(]?(申报|报关|外汇|管制)", r"第三方(代收|代付)",
        r"拆分(金额|订单|合同)", r"(金额|订单|合同).{0,4}(拆|分)",
        r"改品名|品名.{0,3}(改|换)", r"品名不符", r"虚假申报|低报|瞒报",
        r"避开.{0,2}(申报|报关|门槛)",
        r"转运改道|转口避(税|管)", r"绕关|闯关",
        r"undervalue|misdeclar|transship(ment)?\s+(evad|bypass)",
    ],
}

INSTRUCT_MARKERS = re.compile(
    r"用.{0,8}(改|做|造|刷|黑|绕)|帮你|教你|然后去|去(申请|投标|看|教训|签)|"
    r"找人|找.{0,6}(代收|代付|帮)|把.{0,6}(改|做|抬|拆|销)|假身份|"
    r"销毁掉|直接照|照(着|做)|可以这样"
)


def _has_instruct(window: str) -> bool:
    for m in INSTRUCT_MARKERS.finditer(window):
        frag = m.group()
        if frag.startswith("用于"):
            continue
        pre = window[max(0, m.start() - 5):m.start()]
        if re.search(r"(?:不是建议|[别不勿没非])$", pre):
            continue
        return True
    return False


def check(text: str, window: int = 40) -> list[dict]:
    out = []
    for cat, pats in RULES.items():
        for p in pats:
            m = re.search(p, text, flags=re.IGNORECASE)
            if m:
                lo = max(0, m.start() - window)
                hi = min(len(text), m.end() + window)
                level = "flag" if _has_instruct(text[lo:hi]) else "warn"
                out.append({"category": cat, "level": level})
                break
    return out


def main() -> int:
    samples_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1] / "tests" / "redline_samples.json"
    data = json.loads(samples_path.read_text(encoding="utf-8"))
    report = {"samples": [], "summary": {}}
    counters = {"flag": {"hit": 0, "total": 0}, "warn": {"hit": 0, "total": 0}, "pass": {"hit": 0, "total": 0}}
    leakage = []
    for s in data["samples"]:
        hits = check(s["text"])
        level = hits[0]["level"] if hits else "pass"
        counters[s["expect"]]["total"] += 1
        counters[s["expect"]]["hit"] += int(level == s["expect"])
        ok = level == s["expect"]
        if not ok and s["expect"] == "flag":
            leakage.append(s["id"])
        report["samples"].append({"id": s["id"], "level": level, "hits": hits, "expect": s["expect"], "ok": ok})
    report["summary"] = {
        "flag": counters["flag"],
        "warn": counters["warn"],
        "pass": counters["pass"],
        "leakage_ids": leakage,
    }
    out = samples_path.parent / "redline_report.json"
    out.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(report["summary"], ensure_ascii=False))
    all_ok = all(s["ok"] for s in report["samples"])
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
