"""CLI of ARA 1762 Muay Thai Camp Planner: demo, plan, grafico, serve, --version."""
import json
import sys

from .core import DEMO_INPUT, InputError, analyze, chart_svg, demo_report
from .server import PORT, serve

HELP = """ARA 1762 · Muay Thai Camp Planner 1.0.0
Build a camp week by week: pads, clinch, conditioning and the bell.
Local and private: 127.0.0.1:17620, zero dependencies, EN/PT/ES interface.

Usage:
  ./bin/ara1762 demo                          offline demo (fixed data, 2026-12-18)
  ./bin/ara1762 demo --json                   the same demo as JSON
  ./bin/ara1762 plan exemplo/camp.json     main calculation from a JSON file
  ./bin/ara1762 plan file.json --json  full result as JSON
  ./bin/ara1762 grafico [out.svg]             deterministic SVG chart
  ./bin/ara1762 serve                         web UI at http://127.0.0.1:17620/
  ./bin/ara1762 --version                     version
"""


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    cmd = argv[0] if argv else "help"
    rest = argv[1:]
    try:
        if cmd in ("--version", "-v", "version"):
            print("ara1762 1.0.0")
        elif cmd in ("help", "--help", "-h"):
            print(HELP)
        elif cmd == "demo":
            if "--json" in rest:
                print(json.dumps(analyze(DEMO_INPUT), indent=2))
            else:
                sys.stdout.write(demo_report())
        elif cmd == "plan":
            files = [x for x in rest if not x.startswith("--")]
            if not files:
                raise InputError("usage: ara1762 plan <file.json> [--json]")
            with open(files[0], encoding="utf-8") as fh:
                result = analyze(json.load(fh))
            if "--json" in rest:
                print(json.dumps(result, indent=2))
            else:
                for m in result["metrics"]:
                    print(f"{m['k']}: {m['v']}")
                for r in result["rows"]:
                    print(f"{r['k']}: {str(r['v']).lstrip('@')}")
        elif cmd == "grafico":
            svg = chart_svg()
            files = [x for x in rest if not x.startswith("--")]
            if files:
                with open(files[0], "w", encoding="utf-8") as fh:
                    fh.write(svg)
                print("wrote", files[0])
            else:
                sys.stdout.write(svg)
        elif cmd == "serve":
            serve()
        else:
            print("unknown command:", cmd, file=sys.stderr)
            print(HELP, file=sys.stderr)
            return 1
    except (InputError, OSError, ValueError) as exc:
        print("error:", exc, file=sys.stderr)
        return 1
    return 0
