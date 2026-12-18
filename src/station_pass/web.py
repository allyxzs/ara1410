# Trilingual (EN/PT/ES) dark-premium interface.
PAGE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Station Pass Planner · ARA 1410</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,Segoe UI,Roboto,sans-serif;background:#070a14;color:#e8ecf8;min-height:100vh}
.wrap{max-width:1080px;margin:0 auto;padding:20px 16px 40px}
header{display:flex;flex-wrap:wrap;gap:12px;align-items:center;justify-content:space-between}
.brand{display:flex;gap:14px;align-items:center;flex-wrap:wrap}
.logo{width:54px;height:54px;border-radius:16px;background:linear-gradient(135deg,#2dd4bf,#1e293b);display:grid;place-items:center;font-weight:800;color:#0b0f1c;font-size:15px}
h1{margin:0;font-size:clamp(22px,4vw,34px)} .sub{color:#9aa7c7;margin:2px 0 0;max-width:620px}
.langs{display:flex;gap:6px;background:rgba(255,255,255,.06);padding:5px;border-radius:999px;border:1px solid rgba(255,255,255,.12)}
.langs button{border:0;background:transparent;color:#cbd5f5;padding:7px 14px;border-radius:999px;cursor:pointer;font-weight:700}
.langs button.on{background:#2dd4bf;color:#0b0f1c}
.hero{margin:20px 0;border-radius:24px;padding:22px;background:linear-gradient(160deg,rgba(255,255,255,.09),rgba(255,255,255,.02));border:1px solid rgba(255,255,255,.13);backdrop-filter:blur(10px);overflow:hidden}
.hero .tag{color:#2dd4bf;font-weight:800;letter-spacing:.14em;text-transform:uppercase;font-size:12px}
.hero svg{width:100%;height:auto;display:block;margin-top:10px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:16px}
.card{background:rgba(255,255,255,.055);border:1px solid rgba(255,255,255,.11);border-radius:20px;padding:18px;backdrop-filter:blur(8px)}
.card h2{margin:0 0 14px;font-size:17px}
.field{display:flex;flex-direction:column;gap:6px;margin-bottom:12px;color:#aebadd;font-size:13px;font-weight:600}
input{background:#0d1326;border:1px solid rgba(255,255,255,.16);color:#fff;border-radius:12px;padding:11px 12px;font-size:15px;width:100%}
.actions{display:flex;flex-wrap:wrap;gap:10px;margin-top:6px}
.btn{border:0;border-radius:999px;padding:12px 20px;font-weight:800;cursor:pointer;background:#2dd4bf;color:#0b0f1c}
.btn.ghost{background:transparent;color:#2dd4bf;border:1px solid #2dd4bf}
.big{font-size:52px;font-weight:900;color:#2dd4bf;line-height:1}
pre{white-space:pre-wrap;word-break:break-word;background:#0a0f20;border-radius:14px;padding:14px;font-size:12.5px;max-height:420px;overflow:auto}
footer{color:#7c89ab;font-size:13px;margin-top:22px;display:flex;flex-wrap:wrap;gap:8px;justify-content:space-between}
.pill{display:inline-block;padding:4px 11px;border-radius:999px;border:1px solid #2dd4bf;color:#2dd4bf;font-size:12px;font-weight:700}
</style></head><body><div class="wrap">
<header><div class="brand"><div class="logo">1410</div><div>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p></div></div>
<nav class="langs" aria-label="language">
<button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<section class="hero"><span class="tag" data-i18n="hero"></span><svg viewBox="0 0 900 240" role="img" aria-label="pass arc timeline"><path d="M70 205 Q450 -90 830 205" fill="none" stroke="#2dd4bf" stroke-width="4"/><path d="M70 205 Q450 30 830 205" fill="none" stroke="#2dd4bf" stroke-width="2" opacity=".45" stroke-dasharray="7 8"/><line x1="40" y1="205" x2="860" y2="205" stroke="#2dd4bf" stroke-width="3" opacity=".7"/><circle cx="450" cy="58" r="11" fill="#ccfbf1"/><circle cx="450" cy="58" r="20" fill="none" stroke="#2dd4bf" stroke-width="2"/><circle cx="70" cy="205" r="6" fill="#2dd4bf"/><circle cx="830" cy="205" r="6" fill="#2dd4bf"/><text x="70" y="232" fill="#99f6e4" font-size="15" font-weight="bold" text-anchor="middle">AOS</text><text x="450" y="34" fill="#99f6e4" font-size="15" font-weight="bold" text-anchor="middle">TCA</text><text x="830" y="232" fill="#99f6e4" font-size="15" font-weight="bold" text-anchor="middle">LOS</text></svg></section>
<div class="grid">
<section class="card"><h2 data-i18n="inputs"></h2>
<label class="field"><span data-i18n="f_station"></span><input id="station" type="text" value="ISS-like station"></label>
<label class="field"><span data-i18n="f_altitudeKm"></span><input id="altitudeKm" type="number" step="any" value="420"></label>
<label class="field"><span data-i18n="f_inclinationDeg"></span><input id="inclinationDeg" type="number" step="any" value="51.6"></label>
<label class="field"><span data-i18n="f_observerLat"></span><input id="observerLat" type="number" step="any" value="-23.55"></label>
<label class="field"><span data-i18n="f_epochIso"></span><input id="epochIso" type="text" value="2026-12-18T23:40:00Z"></label>
<label class="field"><span data-i18n="f_days"></span><input id="days" type="number" step="any" value="3"></label>

<div class="actions"><button class="btn" id="run" data-i18n="run"></button>
<button class="btn ghost" id="demo" data-i18n="demo"></button></div></section>
<section class="card"><h2 data-i18n="result"></h2>
<div class="big" id="score">–</div><p><span class="pill" data-i18n="score"></span>
<span class="pill" id="health" data-i18n="health"></span></p>
<pre id="out"></pre></section></div>
<footer><span data-i18n="footer"></span><span>127.0.0.1:14100 · ARA 1410</span></footer>
</div><script>
const I18N = {"en": {"title": "Station Pass Planner", "subtitle": "Space-station pass windows from orbital inputs, explained step by step.", "hero": "Pass arc timeline", "run": "Plan passes", "demo": "Run demo", "result": "Result", "inputs": "Orbit + observer", "footer": "Local-first · no data leaves this machine", "health": "local server", "score": "passes per day (visible geometry)", "waiting": "Enter the orbit and a known pass, then plan — or load the demo.", "lang": "Language", "f_station": "Station name", "f_altitudeKm": "Orbit altitude (km)", "f_inclinationDeg": "Inclination (°)", "f_observerLat": "Observer latitude (°)", "f_epochIso": "Known overhead pass (ISO UTC)", "f_days": "Days to plan"}, "pt": {"title": "Station Pass Planner", "subtitle": "Janelas de passagem de estação espacial a partir dos dados orbitais, explicadas passo a passo.", "hero": "Linha do arco de passagem", "run": "Planejar passagens", "demo": "Rodar demonstração", "result": "Resultado", "inputs": "Órbita + observador", "footer": "Local e privado · nenhum dado sai desta máquina", "health": "servidor local", "score": "passagens por dia (geometria visível)", "waiting": "Informe a órbita e uma passagem conhecida e planeje — ou carregue a demonstração.", "lang": "Idioma", "f_station": "Nome da estação", "f_altitudeKm": "Altitude da órbita (km)", "f_inclinationDeg": "Inclinação (°)", "f_observerLat": "Latitude do observador (°)", "f_epochIso": "Passagem conhecida sobre você (ISO UTC)", "f_days": "Dias a planejar"}, "es": {"title": "Station Pass Planner", "subtitle": "Ventanas de paso de estación espacial desde los datos orbitales, explicadas paso a paso.", "hero": "Línea del arco de paso", "run": "Planificar pasos", "demo": "Ejecutar demo", "result": "Resultado", "inputs": "Órbita + observador", "footer": "Local y privado · ningún dato sale de esta máquina", "health": "servidor local", "score": "pasos por día (geometría visible)", "waiting": "Ingresa la órbita y un paso conocido y planifica — o carga la demo.", "lang": "Idioma", "f_station": "Nombre de la estación", "f_altitudeKm": "Altitud de la órbita (km)", "f_inclinationDeg": "Inclinación (°)", "f_observerLat": "Latitud del observador (°)", "f_epochIso": "Paso conocido sobre ti (ISO UTC)", "f_days": "Días a planificar"}};
const FIELDS = ["station", "altitudeKm", "inclinationDeg", "observerLat", "epochIso", "days"];
const NUMERIC = ["altitudeKm", "inclinationDeg", "observerLat", "days"];
let lang = localStorage.getItem("ara1410-lang") || "en";
if (!I18N[lang]) lang = "en";
function apply(l){ lang = l; localStorage.setItem("ara1410-lang", l);
  document.documentElement.lang = l === "pt" ? "pt-BR" : l;
  document.querySelectorAll("[data-i18n]").forEach(el => { el.textContent = I18N[l][el.dataset.i18n] || el.dataset.i18n; });
  document.querySelectorAll(".langs button").forEach(b => b.classList.toggle("on", b.dataset.lang === l));
  if (!document.getElementById("out").textContent) document.getElementById("out").textContent = I18N[l].waiting;
}
document.querySelectorAll(".langs button").forEach(b => b.addEventListener("click", () => apply(b.dataset.lang)));
function show(data){ document.getElementById("out").textContent = JSON.stringify(data, null, 2);
  const s = data.score ?? data.visibleCount ?? data.passesPerDay ?? data.nextScore;
  document.getElementById("score").textContent = (s === undefined || s === null) ? "–" : String(Math.round(s * 10) / 10); }
async function post(path, body){ const r = await fetch(path, {method:"POST", headers:{"Content-Type":"application/json"}, body: JSON.stringify(body||{})}); show(await r.json()); }
document.getElementById("run").addEventListener("click", () => { const body = {};
  FIELDS.forEach(id => { const v = document.getElementById(id).value; body[id] = NUMERIC.includes(id) ? Number(v) : v; });
  post("/api/plan", body); });
document.getElementById("demo").addEventListener("click", async () => { const r = await fetch("/api/demo"); show(await r.json()); });
fetch("/api/health").then(r => r.json()).then(h => { document.getElementById("health").textContent = "● " + h.agente + " :" + h.porta; }).catch(()=>{});
apply(lang);
</script></body></html>
"""
