"""CLI: demo | plan <file.json> | grafico [out.svg] | serve | --version."""
import json
import sys

from . import __version__
from .core import plan, DEMO_INPUT
from .grafico import grafico_svg
from .server import serve


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    lang = "en"
    filtered = []
    i = 0
    while i < len(args):
        if args[i] == "--lang" and i + 1 < len(args):
            lang = args[i + 1]
            i += 2
            continue
        filtered.append(args[i])
        i += 1
    if lang not in ("en", "pt", "es"):
        print("invalid --lang, use en|pt|es", file=sys.stderr)
        return 2
    cmd = filtered[0] if filtered else "demo"
    try:
        if cmd in ("--version", "version"):
            print("ara1410", __version__)
        elif cmd == "demo":
            print(json.dumps(plan(DEMO_INPUT), indent=2, ensure_ascii=False))
        elif cmd == "plan":
            if len(filtered) < 2:
                raise ValueError("usage: ara1410 plan exemplo/estacao.json")
            with open(filtered[1], encoding="utf-8") as fh:
                print(json.dumps(plan(json.load(fh)), indent=2, ensure_ascii=False))
        elif cmd == "grafico":
            out = filtered[1] if len(filtered) > 1 else "assets/grafico.svg"
            with open(out, "w", encoding="utf-8") as fh:
                fh.write(grafico_svg())
            print("wrote", out)
        elif cmd == "serve":
            serve()
        else:
            print("commands: demo | plan <file.json> | grafico [out.svg] | serve | "
                  "--version [--lang en|pt|es]", file=sys.stderr)
            return 2
    except (ValueError, OSError) as exc:
        print("error:", exc, file=sys.stderr)
        return 1
    return 0
