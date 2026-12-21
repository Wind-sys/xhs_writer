"""Read-only spot checks for public sky claims. Never requests birth data."""

import argparse
from datetime import date, datetime, time, timedelta, timezone
import json
import math
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

try:
    import swisseph as swe
except ImportError:
    raise SystemExit("未核验：缺少 pyswisseph，请按 scripts/requirements.txt 安装。")

PLANETS = {
    "太阳": swe.SUN, "月亮": swe.MOON, "水星": swe.MERCURY, "金星": swe.VENUS,
    "火星": swe.MARS, "木星": swe.JUPITER, "土星": swe.SATURN, "天王星": swe.URANUS,
    "海王星": swe.NEPTUNE, "冥王星": swe.PLUTO,
}
SIGNS = "白羊 金牛 双子 巨蟹 狮子 处女 天秤 天蝎 射手 摩羯 水瓶 双鱼".split()


def position(at, planet):
    utc = at.astimezone(timezone.utc)
    jd = swe.utc_to_jd(utc.year, utc.month, utc.day, utc.hour, utc.minute,
                       utc.second + utc.microsecond / 1_000_000, swe.GREG_CAL)[1]
    flags = swe.FLG_MOSEPH | swe.FLG_SPEED
    values, used = swe.calc_ut(jd, PLANETS[planet], flags)
    if used != flags or not (0 <= values[0] < 360 and math.isfinite(values[3])):
        raise ValueError("实际星历或速度标志与请求不一致")
    lon, speed = values[0], values[3]
    # A narrow editorial guard band, not a definition of the duration of a station.
    motion = "近停驻，待复核" if abs(speed) < 0.0001 else ("逆行" if speed < 0 else "顺行")
    return {"longitude": round(lon, 7), "sign": SIGNS[int(lon // 30)] + "座",
            "speedDegPerDay": round(speed, 7), "motion": motion}


def separation(a, b):
    return round(abs((a - b + 180) % 360 - 180), 6)


def sample(at, names):
    sky = {name: position(at, name) for name in names}
    row = {"at": at.isoformat(), "positions": sky}
    if len(sky) == 2:
        row["separationDeg"] = separation(*(p["longitude"] for p in sky.values()))
    return row


def instants(args):
    if args.at:
        at = datetime.fromisoformat(args.at)
        if at.tzinfo is None or args.days != 1 or args.tz:
            raise ValueError("--at 须含 UTC 偏移，且不与 --days 或 --tz 合用")
        yield at
        return
    zone = ZoneInfo(args.tz or "Asia/Shanghai")
    # Calendar days are local, even when a DST transition changes their length.
    hours = (time(0), time(8), time(16), time(23, 59, 59)) if args.expect else (time(8),)
    for i in range(args.days):
        for clock in hours:
            at = datetime.combine(args.date + timedelta(days=i), clock, zone)
            if at.utcoffset() != at.replace(fold=1).utcoffset():
                raise ValueError("遇到时区切换的歧义或不存在的时刻，请改用含偏移的 --at")
            yield at


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    when = cli.add_mutually_exclusive_group(required=True)
    when.add_argument("--date", type=date.fromisoformat, help="首日 YYYY-MM-DD")
    when.add_argument("--at", help="指定时刻，例如 2026-12-21T08:00:00+08:00")
    cli.add_argument("--tz", help="IANA 时区，默认 Asia/Shanghai")
    cli.add_argument("--days", type=int, default=1, help="1 至 31 个自然日")
    cli.add_argument("--planet", nargs="+", choices=PLANETS, default=list(PLANETS))
    cli.add_argument("--expect", choices=["顺行", "逆行"], help="核对一颗行星的视运动方向")
    args = cli.parse_args()
    if not 1 <= args.days <= 31 or len(set(args.planet)) != len(args.planet):
        cli.error("限 1 至 31 天，星体不可重复。")
    if args.expect and len(args.planet) != 1:
        cli.error("--expect 仅用于单颗星体。")
    try:
        rows = [sample(at, args.planet) for at in instants(args)]
    except (ValueError, OverflowError, ZoneInfoNotFoundError, swe.Error) as exc:
        cli.error(f"未核验：{exc}")
    report = {
        "source": f"Swiss Ephemeris {swe.version} / Moshier",
        "frame": "地心视黄经，热带黄道，单位度；仅代表所列时刻，不代表精确起止或个人运势。",
        "samples": rows,
    }
    if args.expect:
        motions = {r["positions"][args.planet[0]]["motion"] for r in rows}
        report["expected"] = args.expect
        report["matches"] = motions == {args.expect}
        if not report["matches"]:
            report["warning"] = "采样与断言冲突或涉及停驻，原断言不可发布。"
    print(json.dumps(report, ensure_ascii=False, allow_nan=False))
    return 0 if report.get("matches", True) else 1


if __name__ == "__main__":
    raise SystemExit(main())
