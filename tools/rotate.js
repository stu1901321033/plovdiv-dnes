// Ротация: изхвърля всичко минало. Пускай в началото на всяка работна сесия:  node tools/rotate.js [--dry] [--date=ГГГГ-ММ-ДД]
// Маха: минали събития, изтекли новини, вече използвани въпроси от играта (архив в tools/used-questions.txt), сирачни снимки.
const fs = require("fs"), path = require("path"); process.chdir(path.join(__dirname, ".."));
const dry = process.argv.includes("--dry"), da = process.argv.find(a => a.startsWith("--date="));
const D = da ? da.slice(7) : new Intl.DateTimeFormat("sv", {timeZone:"Europe/Sofia"}).format(new Date());
let s = fs.readFileSync("index.html", "utf8");
const day = d => Math.round(Date.parse(d + "T00:00:00Z") / 864e5);
// разделя масив на елементи, като пази текста им
const split = name => { const a = s.indexOf(`const ${name} = [`) + `const ${name} = [`.length; if (a < 20) throw Error("няма " + name);
  let i = a, dep = 0, q = "", st = a; const out = [];
  for (;; i++) { const c = s[i]; if (c === undefined) throw Error("край на файла в " + name);
    if (q) { if (c === "\\") i++; else if (c === q) q = ""; continue; }
    if (c === "/" && s[i+1] === "*") { i = s.indexOf("*/", i) + 1; continue; }
    if (c === '"' || c === "'" || c === "`") q = c; else if ("[{(".includes(c)) dep++;
    else if (c === "]" && dep === 0) { if (s.slice(st, i).trim()) out.push(s.slice(st, i)); break; }
    else if ("]})".includes(c)) dep--; else if (c === "," && dep === 0) { out.push(s.slice(st, i)); st = i + 1; } }
  return {a, end: i, items: out.map(t => ({t: t.trim(), v: eval("(" + t + ")")}))}; };
const put = (name, keep) => { const p = split(name); s = s.slice(0, p.a) + "\n  " + keep.map(x => x.t).join(",\n  ") + "\n" + s.slice(p.end); };
const imgs = () => new Set(s.match(/img\/[\w.\-]+\.(?:jpe?g|png|webp|svg)/g) || []);
const before = imgs();
const ev = split("EVENTS").items, evK = ev.filter(x => (x.v.to || x.v.from) >= D); if (evK.length < ev.length) put("EVENTS", evK);
const nw = split("NEWS").items, nwK = nw.filter(x => x.v.upto ? x.v.upto >= D : x.v.keep || day(D) - day(x.v.d) <= 21); if (nwK.length < nw.length) put("NEWS", nwK);
// игра: по 5 въпроса на ден; режим = (ден - DAY0) % 7 → 0 QUIZ, 2 TF, 3 PHOTO, 4 EMO
const p0 = s.match(/const POOL0 = "([\d-]+)"/)[1], day0 = s.match(/const DAY0 = "([\d-]+)"/)[1];
const f = (n, m) => Math.floor((n - 1 - m) / 7), used = [], left = {};
if (D > p0) { for (const [n, m] of [["QUIZ", 0], ["TF", 2], ["PHOTO", 3], ["EMO", 4]]) { const it = split(n).items, k = 5 * (f(day(D) - day(day0), m) - f(day(p0) - day(day0), m));
    if (k > 0) { used.push(...it.slice(0, k).map(x => n + " | " + x.v[0])); if (it.length - k < 5) { console.log("!!! " + n + " е изчерпан – добави нови въпроси и пусни пак"); process.exit(1); } put(n, it.slice(k)); } }
  s = s.replace(/const POOL0 = "[\d-]+"/, `const POOL0 = "${D}"`); }
for (const n of ["QUIZ", "TF", "PHOTO", "EMO"]) left[n] = split(n).items.length;
const now = imgs(), gone = [...before].filter(x => !now.has(x)), last = evK.map(x => x.v.from).sort().pop();
console.log(`${D}: събития -${ev.length - evK.length} (остават ${evK.length}), новини -${nw.length - nwK.length} (остават ${nwK.length}), въпроси -${used.length}, снимки -${gone.length}`);
console.log("Въпроси в пула (5 на седмица от вид):", Object.entries(left).map(([k, v]) => `${k} ${v} = ${Math.floor(v / 5)} седм.${v < 45 ? "  ← ДОБАВИ" : ""}`).join(" | "));
console.log(last ? `Последно събитие: ${last}${day(last) - day(D) < 28 ? "  ← ТЪРСИ НОВИ СЪБИТИЯ" : ""}` : "НЯМА СЪБИТИЯ  ← ТЪРСИ НОВИ");
if (!dry) { fs.writeFileSync("index.html", s); console.log("Календари:", require(__dirname + "/ics.js")(s)); if (used.length) fs.appendFileSync("tools/used-questions.txt", used.join("\n") + "\n"); gone.forEach(g => fs.existsSync(g) && fs.unlinkSync(g)); }
