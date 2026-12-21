"""Verify named relationships, not a person's fortune. No birth data needed."""

import argparse
import json
from importlib.metadata import version

try:
    from lunar_python.util import LunarUtil
except ImportError:
    raise SystemExit("未核验：缺少 lunar-python，请按 scripts/requirements.txt 安装。")

STEMS = "甲乙丙丁戊己庚辛壬癸"
BRANCHES = "子丑寅卯辰巳午未申酉戌亥"


def relation(day, other):
    return {
        "dayStem": day,
        "dayElement": LunarUtil.WU_XING_GAN[day],
        "otherStem": other,
        "otherElement": LunarUtil.WU_XING_GAN[other],
        "samePolarity": STEMS.index(day) % 2 == STEMS.index(other) % 2,
        "tenGod": LunarUtil.SHI_SHEN[day + other],
    }


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--day", choices=list(STEMS), help="日干")
    cli.add_argument("--other", choices=list(STEMS), help="待核天干")
    cli.add_argument("--branch", choices=list(BRANCHES), help="查地支藏干")
    cli.add_argument("--expect", choices=sorted(set(LunarUtil.SHI_SHEN.values())))
    args = cli.parse_args()
    if not args.branch and not args.other:
        cli.error("指定 --branch 或 --day 与 --other。")
    if args.other and not args.day:
        cli.error("缺日干，不能定义十神。")
    if args.expect and not args.other:
        cli.error("--expect 只能核对指定天干的十神，不能给整个地支定一个十神。")
    report = {
        "source": f"lunar-python {version('lunar-python')} / LunarUtil",
        "scope": "仅核对十神关系与藏干集合，不代表旺衰、格局、喜忌或个人结局。",
    }
    if args.branch:
        hidden = LunarUtil.ZHI_HIDE_GAN[args.branch]
        report["branch"] = args.branch
        report["hidden"] = {s: LunarUtil.WU_XING_GAN[s] for s in hidden}
        if args.day:
            report["hiddenRelations"] = [relation(args.day, s) for s in hidden]
    if args.other:
        report["relation"] = relation(args.day, args.other)
    if args.expect:
        report["expected"] = args.expect
        report["matches"] = report["relation"]["tenGod"] == args.expect
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report.get("matches", True) else 1


if __name__ == "__main__":
    raise SystemExit(main())
