# ARA 1762 — Muay Thai Camp Planner

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![Demo](assets/demo.gif)

<img src="assets/logo.svg" alt="ARA 1762 logo" width="96">

**Build a camp week by week: pads, clinch, conditioning and the bell.**

## What it does

Muay thai clinch, pads and conditioning planner. Build a camp week by week: pads, clinch, conditioning and the bell.
Interface: camp bell timer — dark premium dashboard, accent `#fbbf24`, fully trilingual (English by default, Português, Español).

## Offline demo (real output)

```console
$ ./bin/ara1762 demo
ARA 1762 — Muay Thai Camp Planner (demo, 2026-12-18)
6 weeks, 5 sessions/week, 90 min, intermediate, balanced focus
week 1: 450 min (90 min/session, build)
week 2: 486 min (97 min/session, build)
week 3: 522 min (104 min/session, build)
week 4: 391 min (78 min/session, deload)
week 5: 594 min (119 min/session, build)
week 6: 505 min (101 min/session, taper)
total 49.1 h | peak week 594 min | bell rounds/session 17 | rest days/week 2
per session: pads 31 min, clinch 22 min, conditioning 16 min
Train under a qualified coach; hydrate and sleep. Not medical advice.
```

Example input: [`exemplo/camp.json`](exemplo/camp.json)

```console
$ ./bin/ara1762 plan exemplo/camp.json
$ ./bin/ara1762 grafico assets/grafico.svg
$ ./bin/ara1762 serve   # http://127.0.0.1:17620/
```

## Interface

![Interface](assets/print.png)

## Chart

![Chart](assets/grafico.svg)

## How to run

Requires Python 3.10+. Standard library only.

```console
$ make check
$ make serve
```

## Local API

| Route | Description |
|---|---|
| `GET /` | Trilingual web interface |
| `GET /api/health` | Health check |
| `GET /api/demo` | Deterministic offline demo as JSON |
| `POST /api/plan` | Main calculation from a JSON body |

`GET /api/health` returns `{"ok":true,"agente":"ara1762","porta":17620}`.

## Tests

Trilingual UI (EN default, PT, ES; choice saved in localStorage), core logic, local API and deterministic chart are covered by the test suite.

```console
$ make test
$ make check
```

## Privacy

Runs only on `127.0.0.1:17620`. No account, no telemetry, no external network, zero dependencies — your data never leaves this machine.

## Honest limits & safety

Training-planning aid only: muay thai is a contact sport with clinch and strikes. Train under a qualified coach, progress gradually, hydrate, respect medical clearance and stop with pain, dizziness or injury. Not coaching or medical advice.

## License

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
