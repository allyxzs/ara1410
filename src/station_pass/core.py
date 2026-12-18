"""Simplified circular-orbit pass planner, explained step by step.

Model: circular orbit, spherical Earth. Anchored on one known overhead
pass (epoch). Each subsequent orbit the ground track shifts west by the
Earth-rotation angle during one period; a pass is geometrically visible
when the shifted track comes within the horizon central angle of the
observer, with a latitude factor from inclination vs observer latitude.
Honest limits are documented in the README.
"""
import math
from datetime import datetime, timedelta, timezone

MU = 398600.4418      # Earth gravitational parameter, km^3/s^2
R_EARTH = 6371.0      # mean radius, km
SIDEREAL_DAY_MIN = 1436.07


def orbital_period_min(altitude_km):
    """Kepler's third law for a circular orbit."""
    a = R_EARTH + altitude_km
    return 2 * math.pi * math.sqrt(a ** 3 / MU) / 60.0


def orbital_speed_km_s(altitude_km):
    return math.sqrt(MU / (R_EARTH + altitude_km))


def horizon_central_angle_deg(altitude_km):
    """Half-angle of the Earth cap from which the station is above horizon."""
    return math.degrees(math.acos(R_EARTH / (R_EARTH + altitude_km)))


def max_pass_duration_min(altitude_km):
    """Overhead pass duration: horizon-to-horizon arc / orbital angular rate."""
    period = orbital_period_min(altitude_km)
    return period * (2 * horizon_central_angle_deg(altitude_km)) / 360.0


def parse_iso(text):
    cleaned = text.strip().replace("Z", "+00:00")
    dt = datetime.fromisoformat(cleaned)
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc)


def _grade(max_elev):
    if max_elev >= 60:
        return "excellent"
    if max_elev >= 35:
        return "good"
    if max_elev >= 15:
        return "fair"
    return "low"


def plan(inp):
    station = str(inp.get("station") or "Station")
    altitude = float(inp.get("altitudeKm", 0))
    inclination = float(inp.get("inclinationDeg", 0))
    observer_lat = float(inp.get("observerLat", 0))
    days = int(inp.get("days", 3))
    if not 150 <= altitude <= 3000:
        raise ValueError("altitudeKm out of range 150..3000 (LEO teaching model)")
    if not 0 <= inclination <= 180:
        raise ValueError("inclinationDeg out of range 0..180")
    if not -90 <= observer_lat <= 90:
        raise ValueError("observerLat out of range -90..90")
    if not 1 <= days <= 14:
        raise ValueError("days out of range 1..14")
    epoch = parse_iso(str(inp.get("epochIso", "")))

    period = orbital_period_min(altitude)
    speed = orbital_speed_km_s(altitude)
    horizon = horizon_central_angle_deg(altitude)
    duration = max_pass_duration_min(altitude)
    shift_deg = 360.0 * period / SIDEREAL_DAY_MIN  # ground track moves west

    # Latitude reach: station sub-point reaches min(inclination, 180-inclination).
    reach = min(inclination, 180 - inclination)
    lat_gap = max(0.0, abs(observer_lat) - reach)  # 0 inside the band
    reachable = abs(observer_lat) <= reach + horizon

    steps = [
        f"Step 1 — Orbit radius a = {R_EARTH:.0f} + {altitude:.0f} = {R_EARTH + altitude:.0f} km.",
        f"Step 2 — Kepler: T = 2*pi*sqrt(a^3/mu) = {period:.1f} min per orbit "
        f"({1440 / period:.1f} orbits/day) at {speed:.2f} km/s.",
        f"Step 3 — Horizon geometry: the station is above your horizon within a "
        f"{horizon:.1f}° Earth-central angle, so an overhead pass lasts ~{duration:.1f} min.",
        f"Step 4 — Earth rotates under the orbit: the ground track shifts "
        f"{shift_deg:.1f}° west each orbit, which is why passes cluster then vanish.",
        f"Step 5 — Inclination {inclination:.1f}° reaches latitude {reach:.1f}°; "
        f"you are at {observer_lat:.2f}°, "
        + ("inside the reachable band." if reachable else "outside the reachable band — no passes."),
        "Step 6 — Windows below step forward orbit by orbit from your known pass; "
        "quality falls as the track offset grows.",
    ]

    passes = []
    if reachable:
        total_orbits = int(days * 1440 / period) + 1
        for k in range(1, total_orbits + 1):
            # Longitudinal offset of this orbit's track from the epoch track,
            # folded to [-180, 180]; small offset = pass near the observer.
            offset = ((k * shift_deg + 180) % 360) - 180
            # Effective miss: longitude offset shrinks by cos(latitude) as a
            # central angle, and the slanted ground track closes part of the
            # remaining gap; latitude gap beyond the horizon band adds on.
            lon_central = abs(offset) * math.cos(math.radians(observer_lat)) * 0.85
            miss = math.sqrt(lon_central ** 2 + max(0.0, lat_gap - horizon * 0.4) ** 2)
            if miss > horizon:
                continue
            frac = 1 - miss / horizon           # 1 = overhead
            max_elev = round(90 * frac ** 0.7, 1)  # teaching estimate
            tca = epoch + timedelta(minutes=k * period)
            half = timedelta(minutes=duration * (0.35 + 0.65 * frac) / 2)
            passes.append({
                "orbit": k,
                "aosUtc": (tca - half).strftime("%Y-%m-%dT%H:%M:%SZ"),
                "tcaUtc": tca.strftime("%Y-%m-%dT%H:%M:%SZ"),
                "losUtc": (tca + half).strftime("%Y-%m-%dT%H:%M:%SZ"),
                "maxElevationDeg": max_elev,
                "grade": _grade(max_elev),
                "trackOffsetDeg": round(offset, 1),
            })
    passes_per_day = round(len(passes) / days, 2)
    return {
        "station": station,
        "altitudeKm": altitude,
        "inclinationDeg": inclination,
        "observerLat": observer_lat,
        "periodMin": round(period, 2),
        "speedKmS": round(speed, 2),
        "orbitsPerDay": round(1440 / period, 2),
        "horizonAngleDeg": round(horizon, 1),
        "maxPassDurationMin": round(duration, 1),
        "groundTrackShiftDeg": round(shift_deg, 1),
        "reachable": reachable,
        "passesPerDay": passes_per_day,
        "passes": passes[:40],
        "steps": steps,
        "notes": ["Simplified circular-orbit model anchored on your known pass; "
                  "confirm with a TLE/SGP4 predictor for real observing."],
    }


DEMO_INPUT = {"station": "ISS-like station", "altitudeKm": 420, "inclinationDeg": 51.6,
              "observerLat": -23.55, "epochIso": "2026-12-18T23:40:00Z", "days": 3}
