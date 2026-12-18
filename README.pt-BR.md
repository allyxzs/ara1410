# ARA 1410 · Station Pass Planner

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="84" alt="logo">

**Quando a estação cruza o seu céu?**

## O que faz

O Station Pass Planner transforma dados orbitais — altitude, inclinação, sua latitude e uma passagem conhecida sobre você — em janelas estimadas de passagem (AOS, maior aproximação, LOS), explicando cada passo: período orbital pela terceira lei de Kepler, geometria do horizonte, deslocamento da trajetória no solo por órbita e por que algumas órbitas nunca passam perto de você.

- Período de Kepler, velocidade orbital e ângulo central do horizonte a partir da altitude
- Janelas de passagem com elevação máxima estimada e nota de qualidade
- Explicação passo a passo e interface trilíngue EN/PT/ES, CLI e API

## Demonstração

`./bin/ara1410 demo` — deterministic, offline, fixed reference data:

```json
{
  "station": "ISS-like station",
  "altitudeKm": 420.0,
  "inclinationDeg": 51.6,
  "observerLat": -23.55,
  "periodMin": 92.82,
  "speedKmS": 7.66,
  "orbitsPerDay": 15.51,
  "horizonAngleDeg": 20.3,
  "maxPassDurationMin": 10.4,
  "groundTrackShiftDeg": 23.3,
  "reachable": true,
  "passesPerDay": 2.67,
  "passes": [
    {
      "orbit": 1,
      "aosUtc": "2026-12-19T01:10:38Z",
      "tcaUtc": "2026-12-19T01:12:49Z",
      "losUtc": "2026-12-19T01:15:00Z",
      "maxElevationDeg": 18.6,
      "grade": "fair",
      "trackOffsetDeg": 23.3
    },
    {
      "orbit": 15,
      "aosUtc": "2026-12-19T22:48:34Z",
      "tcaUtc": "2026-12-19T22:52:21Z",
      "losUtc": "2026-12-19T22:56:09Z",
      "maxElevationDeg": 61.4,
      "grade": "excellent",
      "trackOffsetDeg": -11.0
    },
    {
      "orbit": 16,
      "aosUtc": "2026-12-20T00:21:34Z",
      "tcaUtc": "2026-12-20T00:25:11Z",
      "losUtc": "2026-12-20T00:28:47Z",
      "maxElevationDeg": 57.4,
      "grade": "good",
      "trackOffsetDeg": 12.3
    },
    {
      "orbit": 30,
      "aosUtc": "2026-12-20T22:02:21Z",
      "tcaUtc": "2026-12-20T22:04:43Z",
      "losUtc": "2026-12-20T22:07:04Z",
      "maxElevationDeg": 24.6,
      "grade": "fair",
      "trackOffsetDeg": -21.9
    },
    {
      "orbit": 31,
      "aosUtc": "2026-12-20T23:32:29Z",
      "tcaUtc": "2026-12-20T23:37:32Z",
      "losUtc": "2026-12-20T23:42:35Z",
  … (full output: ./bin/ara1410 demo)
```

![print](assets/print.png)

![grafico](assets/grafico.svg)

## Como rodar

```sh
./bin/ara1410 demo
./bin/ara1410 plan exemplo/estacao.json
./bin/ara1410 serve   # http://127.0.0.1:14100
make check
```

The web interface is complete in English (default), Portuguese and Spanish — use the EN/PT/ES selector; your preference is saved locally. CLI accepts `--lang en|pt|es`.

## API local

`GET /api/health` · `GET /api/demo` · `POST /api/plan` (JSON entra, JSON sai).

## Testes

`make check` roda a suíte completa (núcleo, dicionários trilíngues da interface com chaves idênticas, links dos READMEs), regenera `assets/grafico.svg` e compara byte a byte, depois roda a demo e o comando principal no exemplo incluído.

## Privacidade

Local e privado: o servidor escuta só em `127.0.0.1:14100`, sem rede externa, sem CDN, sem telemetria, zero dependências (só biblioteca padrão). Suas entradas nunca saem da sua máquina.

## Limites honestos

Este é um modelo didático simplificado de órbita circular ancorado numa passagem conhecida: ignora arrasto, manobras, achatamento da Terra e efemérides precisas (TLE/SGP4), então as janelas derivam ao longo dos dias. Para observar de verdade, confirme com um preditor atualizado baseado em TLE antes de sair.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
