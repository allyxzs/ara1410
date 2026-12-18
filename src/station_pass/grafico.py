"""Deterministic SVG: elevation arc of a model overhead pass + orbit stats."""
import math
from .core import plan, DEMO_INPUT


def grafico_svg():
    result = plan(DEMO_INPUT)
    duration = result["maxPassDurationMin"]
    peak = 82.0
    pts = []
    for i in range(61):
        frac = i / 60
        x = 80 + 740 * frac
        y = 340 - 240 * math.sin(math.pi * frac) ** 0.9
        pts.append(f"{x:.1f},{y:.1f}")
    lines = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 460" font-family="sans-serif">',
        '<rect width="900" height="460" fill="#0b1020"/>',
        f'<text x="40" y="46" fill="#e8ecf8" font-size="24" font-weight="bold">'
        f'Pass arc — {result["station"]} at {result["altitudeKm"]:.0f} km</text>',
        f'<text x="40" y="76" fill="#9aa7c7" font-size="16">Period {result["periodMin"]:.1f} min · '
        f'{result["speedKmS"]:.2f} km/s · overhead pass ~{duration:.1f} min · '
        f'{result["passesPerDay"]} passes/day in model</text>',
        f'<polyline points="{" ".join(pts)}" fill="none" stroke="#2dd4bf" stroke-width="4"/>',
        '<line x1="60" y1="340" x2="850" y2="340" stroke="#2dd4bf" stroke-width="3" opacity="0.7"/>',
        '<circle cx="80" cy="340" r="6" fill="#2dd4bf"/>',
        '<circle cx="820" cy="340" r="6" fill="#2dd4bf"/>',
        f'<circle cx="450" cy="{340 - 240:.0f}" r="10" fill="#ccfbf1"/>',
        '<text x="80" y="372" fill="#99f6e4" font-size="16" font-weight="bold" text-anchor="middle">AOS</text>',
        f'<text x="450" y="{340 - 240 - 22:.0f}" fill="#99f6e4" font-size="16" font-weight="bold" '
        f'text-anchor="middle">TCA ~{peak:.0f}°</text>',
        '<text x="820" y="372" fill="#99f6e4" font-size="16" font-weight="bold" text-anchor="middle">LOS</text>',
        f'<text x="450" y="420" fill="#9aa7c7" font-size="15" text-anchor="middle">'
        f'elevation vs time over ~{duration:.1f} minutes (model)</text>',
        "</svg>",
    ]
    return "\n".join(lines) + "\n"
