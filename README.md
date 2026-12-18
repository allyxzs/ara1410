# ARA 1410 · Station Pass Planner

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="84" alt="logo">

**When does the station cross your sky?**

## What it does

Station Pass Planner turns orbital inputs — altitude, inclination, your latitude and one known overhead pass — into estimated pass windows (AOS, closest approach, LOS), explaining every step: orbital period from Kepler's third law, horizon geometry, ground-track shift per orbit and why some orbits never come near you.

- Kepler period, orbital speed and horizon central angle from altitude
- Pass windows with max elevation estimate and quality grade
- Step-by-step explanation plus trilingual EN/PT/ES UI, CLI and API

## Demo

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

## Run it

```sh
./bin/ara1410 demo
./bin/ara1410 plan exemplo/estacao.json
./bin/ara1410 serve   # http://127.0.0.1:14100
make check
```

The web interface is complete in English (default), Portuguese and Spanish — use the EN/PT/ES selector; your preference is saved locally. CLI accepts `--lang en|pt|es`.

## Local API

`GET /api/health` · `GET /api/demo` · `POST /api/plan` (JSON in, JSON out).

## Tests

`make check` runs the full test suite (core logic, trilingual UI dictionaries with identical keys, README links), regenerates `assets/grafico.svg` and diffs it byte-for-byte, then runs the demo and the main command on the bundled example.

## Privacy

Local-first and private: the server binds only to `127.0.0.1:14100`, no external network, no CDN, no telemetry, zero dependencies (standard library only). Your inputs never leave your machine.

## Honest limits

This is a simplified circular-orbit teaching model anchored on one known pass: it ignores drag, orbit manoeuvres, Earth oblateness and precise ephemerides (TLE/SGP4), so windows drift over days. For real observing, confirm with an up-to-date TLE-based predictor before going outside.

## License

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
