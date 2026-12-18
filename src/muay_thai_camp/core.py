"""ARA 1762 Muay Thai Camp Planner — pure core (stdlib only).

Builds a week-by-week camp: build weeks add about 8%, every fourth week
deloads, the final week tapers. Session minutes split into warm-up, pads,
clinch, conditioning and cool-down according to the chosen focus.
"""
import math

DEMO_INPUT = {"weeks": 6, "sessionsPerWeek": 5, "minutes": 90,
              "level": "intermediate", "focus": "balanced"}
LEVELS = ("beginner", "intermediate", "advanced")
# focus -> (warmup, pads, clinch, conditioning, cooldown) shares
SPLITS = {
    "balanced": (0.14, 0.34, 0.24, 0.18, 0.10),
    "clinch": (0.14, 0.22, 0.40, 0.14, 0.10),
    "pads": (0.14, 0.48, 0.14, 0.14, 0.10),
    "conditioning": (0.14, 0.24, 0.16, 0.36, 0.10),
}
LEVEL_CAP = {"beginner": 300, "intermediate": 520, "advanced": 720}


class InputError(ValueError):
    pass


def _num(raw, name, lo, hi):
    try:
        x = float(raw)
    except (TypeError, ValueError):
        raise InputError(f"{name} must be a number")
    if not math.isfinite(x) or x < lo or x > hi:
        raise InputError(f"{name} must be between {lo} and {hi}")
    return x


def validate(raw):
    if not isinstance(raw, dict):
        raise InputError("input must be a JSON object")
    level = str(raw.get("level", "intermediate"))
    focus = str(raw.get("focus", "balanced"))
    if level not in LEVELS:
        raise InputError("level must be beginner, intermediate or advanced")
    if focus not in SPLITS:
        raise InputError("focus must be balanced, clinch, pads or conditioning")
    return {
        "weeks": int(round(_num(raw.get("weeks", 6), "weeks", 1, 16))),
        "sessionsPerWeek": int(round(_num(raw.get("sessionsPerWeek", 5), "sessionsPerWeek", 1, 7))),
        "minutes": int(round(_num(raw.get("minutes", 90), "minutes", 20, 240))),
        "level": level, "focus": focus,
    }


def week_factor(week, weeks):
    """Load factor for a 1-based week: +8% builds, deload every 4th, taper last."""
    if weeks > 3 and week == weeks:
        return (1 + 0.08 * (week - 2)) * 0.85, "phase_taper"
    factor = 1 + 0.08 * (week - 1)
    if week % 4 == 0:
        return factor * 0.70, "phase_deload"
    if week == weeks:
        return factor, "phase_peak"
    return factor, "phase_build"


def analyze(raw):
    inp = validate(raw)
    base_weekly = inp["sessionsPerWeek"] * inp["minutes"]
    weeks = []
    for w in range(1, inp["weeks"] + 1):
        factor, phase = week_factor(w, inp["weeks"])
        weekly = round(base_weekly * factor)
        weeks.append({"week": w, "weeklyMinutes": weekly,
                      "sessionMinutes": round(weekly / inp["sessionsPerWeek"]),
                      "phase": phase, "factor": round(factor, 4)})
    total_minutes = sum(w["weeklyMinutes"] for w in weeks)
    peak = max(w["weeklyMinutes"] for w in weeks)
    deloads = [w["week"] for w in weeks if w["phase"] == "phase_deload"]
    warm, pads, clinch, cond, cool = SPLITS[inp["focus"]]
    pad_min = round(inp["minutes"] * pads)
    clinch_min = round(inp["minutes"] * clinch)
    cond_min = round(inp["minutes"] * cond)
    # Bell rounds: 3-minute rounds inside pads + clinch work.
    bell_rounds = max(1, (pad_min + clinch_min) // 3)
    rest_days = 7 - inp["sessionsPerWeek"]
    if peak > LEVEL_CAP[inp["level"]] * 1.25 or rest_days == 0:
        recommendation = "rec_ease"
    elif rest_days < 2:
        recommendation = "rec_rest"
    else:
        recommendation = "rec_build"
    return {
        "input": inp, "weeks": weeks,
        "metrics": [
            {"k": "totalHours", "v": f"{total_minutes/60:.1f} h"},
            {"k": "peak", "v": str(peak)},
            {"k": "bell", "v": str(bell_rounds)},
            {"k": "rest", "v": str(rest_days)},
        ],
        "rows": [
            {"k": "deload", "v": ", ".join(str(d) for d in deloads) or "—"},
            {"k": "clinchMin", "v": str(clinch_min)},
            {"k": "padMin", "v": str(pad_min)},
            {"k": "condMin", "v": str(cond_min)},
            {"k": "recommendation", "v": "@" + recommendation},
        ],
        "table": {"headers": ["week", "weekly", "session", "phase"],
                  "rows": [[str(w["week"]), str(w["weeklyMinutes"]),
                            str(w["sessionMinutes"]), "@" + w["phase"]] for w in weeks]},
        "notes": ["note_hydration", "note_shins", "note_sleep"],
        "hero": {"labels": [f"W{w['week']}" for w in weeks],
                 "values": [w["weeklyMinutes"] for w in weeks]},
        "totals": {"totalMinutes": total_minutes, "peak": peak,
                   "bellRounds": bell_rounds, "restDays": rest_days,
                   "padMin": pad_min, "clinchMin": clinch_min, "condMin": cond_min},
    }


def chart_svg():
    d = analyze(DEMO_INPUT)
    labels, values = d["hero"]["labels"], d["hero"]["values"]
    mx = max(values + [1]); bw = 760 / max(len(values), 1); bars = []
    for i, (lab, v) in enumerate(zip(labels, values)):
        h = 24 + v / mx * 250; x = 30 + i * bw; w = bw - 18
        bars.append(
            f'<rect x="{x:.1f}" y="{330-h:.1f}" width="{w:.1f}" height="{h:.1f}" rx="10" '
            f'fill="#fbbf24" opacity="{0.45+0.5*v/mx:.2f}"/>'
            f'<text x="{x+w/2:.1f}" y="{318-h:.1f}" fill="#eef2f8" font-size="17" '
            f'font-weight="700" text-anchor="middle">{v}</text>'
            f'<text x="{x+w/2:.1f}" y="356" fill="#9fb0c3" font-size="14" '
            f'text-anchor="middle">{lab}</text>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 820 380" role="img" '
            'aria-label="Weekly camp minutes"><rect width="820" height="380" rx="24" fill="#0b101c"/>'
            '<text x="30" y="42" fill="#eef2f8" font-size="24" font-weight="800">'
            'ARA 1762 — Weekly camp minutes</text>' + "".join(bars) + "</svg>\n")


def demo_report():
    d = analyze(DEMO_INPUT)
    lines = ["ARA 1762 — Muay Thai Camp Planner (demo, 2026-12-18)",
             "6 weeks, 5 sessions/week, 90 min, intermediate, balanced focus"]
    for w in d["weeks"]:
        lines.append(f"week {w['week']}: {w['weeklyMinutes']} min "
                     f"({w['sessionMinutes']} min/session, {w['phase'].replace('phase_','')})")
    t = d["totals"]
    lines.append(f"total {t['totalMinutes']/60:.1f} h | peak week {t['peak']} min | "
                 f"bell rounds/session {t['bellRounds']} | rest days/week {t['restDays']}")
    lines.append(f"per session: pads {t['padMin']} min, clinch {t['clinchMin']} min, "
                 f"conditioning {t['condMin']} min")
    lines.append("Train under a qualified coach; hydrate and sleep. Not medical advice.")
    return "\n".join(lines) + "\n"
