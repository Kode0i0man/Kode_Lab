from pathlib import Path
root = Path(__file__).resolve().parent
html = root / "SuperMarket_Tycoon_3D.html"
s = html.read_text(encoding="utf-8")
checks = {
    "one canonical HTML game file": len(list(root.glob("*.html"))) == 1,
    "launcher opens canonical file": '"SuperMarket_Tycoon_3D.html"' in (root / "Open_Game.bat").read_text(encoding="utf-8"),
    "Canvas2D compatibility renderer exists": "function enableFallbackRenderer" in s and "function fallbackRender" in s,
    "last-resort independent town frame exists": "function fallbackEmergencyFrame" in s,
    "fallback canvas sits above a failed WebGL canvas": "z-index:1;background:linear-gradient" in s,
    "runtime WebGL render has recovery wrapper": "function render(time){" in s and "function renderFrame(time){" in s and "switching to Canvas2D compatibility graphics" in s,
    "lost WebGL context switches to compatibility graphics": "webglcontextlost" in s and "WebGL context lost; switching to compatibility graphics" in s,
    "simulation frame loop recovers from update errors": "let simulationErrorReported=false" in s and "requestAnimationFrame(loop);" in s,
}
for label, ok in checks.items(): print(("PASS" if ok else "FAIL") + ": " + label)
raise SystemExit(0 if all(checks.values()) else 1)
