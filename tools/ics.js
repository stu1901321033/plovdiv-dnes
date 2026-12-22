// Календари за абонамент (cal/*.ics) от EVENTS. Пуска се само от rotate.js; след ръчна промяна на събитие: node tools/ics.js
const fs = require("fs"), crypto = require("crypto");
module.exports = html => {
  const a = html.search(/const EVENTS = (?:inSeason\()?\[/), st = html.indexOf("[", a); let i = st, d = 0, q = "";
  for (;; i++) { const c = html[i]; if (q) { if (c === "\\") i++; else if (c === q) q = ""; continue; } if (c === '"' || c === "`") q = c; else if (c === "[") d++; else if (c === "]" && !--d) break; }
  const E = eval(html.slice(st, i + 1)), base = "https://stu1901321033.github.io/plovdiv-dnes/";
  const esc = t => String(t).replace(/\\/g, "\\\\").replace(/;/g, "\\;").replace(/,/g, "\\,").replace(/\n/g, "\\n");
  const fold = l => { const out = []; let cur = "", n = 0; for (const ch of l) { const b = Buffer.byteLength(ch); if (n + b > 73) { out.push(cur); cur = " "; n = 1; } cur += ch; n += b; } out.push(cur); return out.join("\r\n"); };
  const nd = (s, k) => new Date(Date.parse(s + "T12:00Z") + k * 864e5).toISOString().slice(0, 10).replace(/-/g, "");
  const ev = e => { const f = e.from.replace(/-/g, ""), hm = (e.time || "").match(/^(\d{1,2}):(\d{2})/), one = !e.to || e.to === e.from, L = ["BEGIN:VEVENT", "UID:" + crypto.createHash("md5").update(e.t + e.from + (e.time || "") + e.place).digest("hex").slice(0, 20) + "@plovdiv-dnes", "DTSTAMP:20261222T000000Z"];
    if (hm && one) { const h = +hm[1], end = h + 2; L.push(`DTSTART;TZID=Europe/Sofia:${f}T${String(h).padStart(2, 0)}${hm[2]}00`, end < 24 ? `DTEND;TZID=Europe/Sofia:${f}T${String(end).padStart(2, 0)}${hm[2]}00` : `DTEND;TZID=Europe/Sofia:${nd(e.from, 1)}T${String(end - 24).padStart(2, 0)}${hm[2]}00`); }
    else L.push("DTSTART;VALUE=DATE:" + f, "DTEND;VALUE=DATE:" + nd(e.to || e.from, 1), "TRANSP:TRANSPARENT");
    L.push("SUMMARY:" + esc(e.t), "LOCATION:" + esc(e.place + ", Пловдив"), "DESCRIPTION:" + esc(e.info + "\n\nПроверете часа при организатора. Пловдив Днес: " + base + "#events")); if (e.url) L.push("URL:" + e.url); L.push("END:VEVENT"); return L; };
  const adult = x => /1[68]\+|за възрастни(?! с деца)|вечерно представление/i.test(x);
  const F = { all: ["Пловдив Днес · събития", () => true], deca: ["Пловдив Днес · за деца", e => { const x = e.t + " " + e.place + " " + e.info; return /куклен|за деца|детск|приказк|семеен|семейств|динозав/i.test(x) && !adult(x); }],
    muzika: ["Пловдив Днес · музика", e => /концерт|опера|балет|candlelight|оркестър|джаз|рок|мюзикъл|dj|музик/i.test(e.t + " " + e.info)], svobodno: ["Пловдив Днес · безплатно", e => /вход свободен|свободен вход|безплатн/i.test(e.t + " " + e.info)] };
  fs.mkdirSync("cal", { recursive: true }); const out = {};
  for (const [k, [name, fn]] of Object.entries(F)) { const L = E.filter(fn).sort((x, y) => (x.from + (x.time || "")).localeCompare(y.from + (y.time || "")));  out[k] = L.length;
    fs.writeFileSync(`cal/${k}.ics`, ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Plovdiv Dnes//BG", "CALSCALE:GREGORIAN", "METHOD:PUBLISH", "X-WR-CALNAME:" + name, "X-WR-TIMEZONE:Europe/Sofia", "REFRESH-INTERVAL;VALUE=DURATION:PT12H", "X-PUBLISHED-TTL:PT12H",
      "BEGIN:VTIMEZONE", "TZID:Europe/Sofia", "BEGIN:DAYLIGHT", "DTSTART:19700329T030000", "TZOFFSETFROM:+0200", "TZOFFSETTO:+0300", "TZNAME:EEST", "RRULE:FREQ=YEARLY;BYMONTH=3;BYDAY=-1SU", "END:DAYLIGHT", "BEGIN:STANDARD", "DTSTART:19701025T040000", "TZOFFSETFROM:+0300", "TZOFFSETTO:+0200", "TZNAME:EET", "RRULE:FREQ=YEARLY;BYMONTH=10;BYDAY=-1SU", "END:STANDARD", "END:VTIMEZONE", ...L.flatMap(ev), "END:VCALENDAR"].map(fold).join("\r\n") + "\r\n"); }
  return out; };
if (require.main === module) { process.chdir(__dirname + "/.."); console.log(module.exports(fs.readFileSync("index.html", "utf8"))); }
