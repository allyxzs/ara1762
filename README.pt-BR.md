# ARA 1762 — Muay Thai Camp Planner

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![Demo](assets/demo.gif)

<img src="assets/logo.svg" alt="ARA 1762 logo" width="96">

**Monte o camp semana a semana: aparadores, clinch, condicionamento e o gongo.**

## O que faz

Planejador de clinch, aparadores e condicionamento de muay thai. Monte o camp semana a semana: aparadores, clinch, condicionamento e o gongo.
Interface: camp bell timer — dark premium dashboard, accent `#fbbf24`, fully trilingual (English by default, Português, Español).

## Demo offline (saída real)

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

## Gráfico

![Chart](assets/grafico.svg)

## Como rodar

Requer Python 3.10+. Só biblioteca padrão.

```console
$ make check
$ make serve
```

## API local

| Rota | Descrição |
|---|---|
| `GET /` | Interface web trilíngue |
| `GET /api/health` | Verificação de saúde |
| `GET /api/demo` | Demo offline determinística em JSON |
| `POST /api/plan` | Cálculo principal a partir de JSON |

`GET /api/health` returns `{"ok":true,"agente":"ara1762","porta":17620}`.

## Testes

Interface trilíngue (EN padrão, PT, ES; escolha salva em localStorage), núcleo, API local e gráfico determinístico são cobertos pelos testes.

```console
$ make test
$ make check
```

## Privacidade

Roda apenas em `127.0.0.1:17620`. Sem conta, sem telemetria, sem rede externa, zero dependências — seus dados nunca saem desta máquina.

## Limites honestos e segurança

Apenas ajuda de planejamento: muay thai é esporte de contato com clinch e golpes. Treine com treinador qualificado, progrida aos poucos, hidrate-se, respeite liberação médica e pare com dor, tontura ou lesão. Não é orientação de treinador nem médica.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
