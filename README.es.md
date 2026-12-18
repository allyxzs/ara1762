# ARA 1762 — Muay Thai Camp Planner

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![Demo](assets/demo.gif)

<img src="assets/logo.svg" alt="ARA 1762 logo" width="96">

**Construye el campamento semana a semana: paos, clinch, acondicionamiento y la campana.**

## Qué hace

Planificador de clinch, paos y acondicionamiento de muay thai. Construye el campamento semana a semana: paos, clinch, acondicionamiento y la campana.
Interface: camp bell timer — dark premium dashboard, accent `#fbbf24`, fully trilingual (English by default, Português, Español).

## Demo sin conexión (salida real)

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

## Interfaz

![Interface](assets/print.png)

## Gráfico

![Chart](assets/grafico.svg)

## Cómo ejecutar

Requiere Python 3.10+. Solo biblioteca estándar.

```console
$ make check
$ make serve
```

## API local

| Ruta | Descripción |
|---|---|
| `GET /` | Interfaz web trilingüe |
| `GET /api/health` | Comprobación de salud |
| `GET /api/demo` | Demo determinista sin conexión en JSON |
| `POST /api/plan` | Cálculo principal desde un cuerpo JSON |

`GET /api/health` returns `{"ok":true,"agente":"ara1762","porta":17620}`.

## Pruebas

La interfaz trilingüe (EN por defecto, PT, ES; elección guardada en localStorage), el núcleo, la API local y el gráfico determinista están cubiertos por las pruebas.

```console
$ make test
$ make check
```

## Privacidad

Corre solo en `127.0.0.1:17620`. Sin cuenta, sin telemetría, sin red externa, cero dependencias: tus datos nunca salen de esta máquina.

## Límites honestos y seguridad

Solo ayuda de planificación: el muay thai es un deporte de contacto con clinch y golpes. Entrena con un entrenador cualificado, progresa poco a poco, hidrátate, respeta el apto médico y detente con dolor, mareo o lesión. No es consejo de entrenador ni médico.

## Licencia

MIT © 2026 allyxzs. Ver [LICENSE](LICENSE).
