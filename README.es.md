# ARA 1410 · Station Pass Planner

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="84" alt="logo">

**¿Cuándo cruza la estación tu cielo?**

## Qué hace

Station Pass Planner convierte datos orbitales — altitud, inclinación, tu latitud y un paso conocido sobre ti — en ventanas estimadas de paso (AOS, máxima aproximación, LOS), explicando cada paso: período orbital por la tercera ley de Kepler, geometría del horizonte, desplazamiento de la trayectoria terrestre por órbita y por qué algunas órbitas nunca pasan cerca de ti.

- Período de Kepler, velocidad orbital y ángulo central del horizonte desde la altitud
- Ventanas de paso con elevación máxima estimada y nota de calidad
- Explicación paso a paso e interfaz trilingüe EN/PT/ES, CLI y API

## Demostración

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

## Cómo ejecutarlo

```sh
./bin/ara1410 demo
./bin/ara1410 plan ejemplo/estacao.json
./bin/ara1410 serve   # http://127.0.0.1:14100
make check
```

The web interface is complete in English (default), Portuguese and Spanish — use the EN/PT/ES selector; your preference is saved locally. CLI accepts `--lang en|pt|es`.

## API local

`GET /api/health` · `GET /api/demo` · `POST /api/plan` (JSON entra, JSON sale).

## Pruebas

`make check` ejecuta la suite completa (núcleo, diccionarios trilingües de la interfaz con claves idénticas, enlaces de los README), regenera `assets/grafico.svg` y lo compara byte a byte, y luego ejecuta la demo y el comando principal con el ejemplo incluido.

## Privacidad

Local y privado: el servidor escucha solo en `127.0.0.1:14100`, sin red externa, sin CDN, sin telemetría, cero dependencias (solo biblioteca estándar). Tus datos nunca salen de tu máquina.

## Límites honestos

Este es un modelo didáctico simplificado de órbita circular anclado en un paso conocido: ignora arrastre, maniobras, achatamiento terrestre y efemérides precisas (TLE/SGP4), así que las ventanas derivan con los días. Para observar de verdad, confirma con un predictor actualizado basado en TLE antes de salir.

## Licencia

MIT © 2026 allyxzs. Consulta [LICENSE](LICENSE).
