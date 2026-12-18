import json, sys
from . import __version__
from .core import analyze, demo, grafico_svg
from .server import serve
TITLES = {"en": "Travel Insurance Notebook", "pt": "Caderno de Seguro Viagem", "es": "Cuaderno de Seguro de Viaje"}
def show(result, lang="en"):
    print("ARA 1818 — %s (demo, 2026-12-18)" % TITLES.get(lang, TITLES["en"]))
    for c in result["cards"]:
        print("- %-24s %s%s" % (c["name"], c["score"], ("  [" + ", ".join(c["flags"]) + "]") if c["flags"] else ""))
    s = result["summary"]
    print("%d options · best: %s · average score %s" % (s["count"], s["best"], s["avg_score"]))
def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    lang = "en"
    if "--lang" in args:
        i = args.index("--lang"); lang = args[i + 1]; del args[i:i + 2]
    cmd = args[0] if args else "demo"
    if cmd == "--version": print("ara1818 " + __version__)
    elif cmd == "demo": show(demo(), lang)
    elif cmd == "compare":
        with open(args[1], encoding="utf-8") as f: data = json.load(f)
        show(analyze(data["policies"], data.get("min_medical", 100000)), lang)
    elif cmd == "grafico":
        svg = grafico_svg()
        if len(args) > 1:
            with open(args[1], "w", encoding="utf-8") as f: f.write(svg)
        else: sys.stdout.write(svg)
    elif cmd == "serve": serve()
    else:
        print("usage: ara1818 [demo|compare FILE|grafico [FILE]|serve|--version] [--lang en|pt|es]"); return 2
    return 0
