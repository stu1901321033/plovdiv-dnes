# Пловдив Днес – what needs maintenance

EDITORIAL FREEDOM (owner, 17 Dec 17:53): rounds may edit, rotate, add or remove categories, sections and features on their own judgment – keep it fresh, simple and uncluttered; log every such change here.

WAITING FOR APPROVAL: re-enable hourly watchdog (auto mode blocked it at 00:31).

OWNER (17 Dec 20:19): "allow everything, I'm giving you all permission". Watchdog re-enabled 20:19.

LOOP: schedule each next round with send_later delay 3 minutes (owner, 17 Dec 17:08). Every republish also sends this file as maintenance.md (the hourly watchdog reads it from the artifact).

This file lists everything on the site that goes out of date and has to be checked regularly.
Rule: every new feature that needs regular upkeep gets added here when it is built.

Last updated: 2026-12-17 (version 1 built)

Where the data lives: all listings and events are in the EVENTS and PLACES lists at the bottom of index.html. Updates only touch those lists. Each place can have its own `checked` date; otherwise the global CHECKED date is shown.

---

## News articles (in-site) – DAILY
- OWNER REQUEST (17 Dec): every story should read as a FULL article, not a summary. Target 6–10 paragraphs (~400–700 words) for main stories, at least 3–4 paragraphs for small ones.
- How: WebFetch the source article(s) to get all the facts, quotes in short form (<15 words, max one per source), numbers, background, what happens next, then write the full story in our own words. Never paste the source's text.
- Clicking a news item opens our own article page (never copy source text; write it ourselves from several sources)
- Big stories get a full article (field `b`: 3–5 paragraphs) + extra sources (`more`); small items show the summary only
- Ongoing stories: UPDATE the article when there is news (e.g. court decision in the oncology-drugs case on 18 Dec)
- Crime/court stories: always keep the "presumed innocent" line

## ORIGINAL CONTENT – at least 1 piece every few rounds (owner request 17 Dec)
- Hot topics & public mood: what people are talking about (e.g. Топлофикация). Sources I can read: public posts/pages that show in search, forums (bg-mamma Пловдив), Reddit r/bulgaria, polls, petitions, comment trends that media report. Facebook groups mostly need login – say so, don't guess.
- Formats: explainers ("Какво означава X за вас"), practical guides ("Какво да правим, ако спре парното"), timelines of a long story, comparisons with numbers, weekend picks, "5 неща, които да знаете днес", neighbourhood spotlights.
- Mark opinion/mood pieces clearly; politics stays neutral; never invent quotes or "people say" without a source.

## Primary sources – check FIRST every round (faster than other media, meant for publishing)
- Община Пловдив press releases (plovdiv.bg)
- ОДМВР Пловдив (police: accidents, arrests, road closures)
- Окръжна / Районна прокуратура Пловдив (court and prosecution news)
- АПИ – road works and restrictions (api.bg); ОП „Организация и контрол на транспорта“ (city traffic, bus routes)
- ВиК Пловдив and EVN (water and power outages – very useful for readers)
- Общински съвет Пловдив (council decisions)
- Then national: Министерски съвет decisions (gov.bg), БТА
- Rule: official announcements can be written up fully; still write in our own words, add context.

## NEW: News (Новини накратко) – DAILY
- Add 5–15 new items a day across topics: roads/transport, Plovdiv, politics, TV/shows, sport
- Each item: date, topic, own-words headline + 1–2 sentence summary, link to the source (never copy text)
- Items older than 21 days hide automatically; items marked `keep:true` stay until removed by hand – review those WEEKLY
- Politics: neutral wording only, facts and who said what, no opinions
- Sources used so far: plovdiv24.bg, 24plovdiv.bg, podtepeto.com, trafficnews.bg, plovdiv-online.com, newspoint.bg, dnevnik.bg, dnes.bg, taralej.bg, webcafe.bg, darik.bg, bgonair.bg, mediamall.info
- Roads: check API (АПИ) notices for АМ „Тракия“ and Plovdiv closures (ОП „Организация и контрол на транспорта“)

## NEW: Roads box (Пътна обстановка) – automatic
- Shows the 3 newest "roads" news items; stays current as long as roads news is added DAILY

## NEW: FAQ – EVERY 3 MONTHS
- Re-read answers; the "how often we update" answer must match reality
- One answer promises a way to report wrong info – build it or reword it

## Theatre/opera programmes – MONTHLY (around the 25th)
- Drama Theatre: tickets.dtp.bg; Opera: operaplovdiv.bg; also visitplovdiv.com culture calendar, plovdiv24 events

## NEW: Shopping (Пазаруване) – EVERY 3 MONTHS
- Malls: shop count, cinema, opening hours; Kapana shops change often

## NEW: Sport news – after every match day
- Botev (botevplovdiv.bg), Lokomotiv (lokomotivpd.com), basketball НБЛ; winter break ~late Dec–Feb

## Layout (owner request 17 Dec: less clutter)
- Home = "Важното днес" (top 5 headlines, automatic) + tiles to each section. Each section is its own view (#news, #events, #places, #guide, #faq; topics #roads #city #pol #show #sport #orig).
- News lists are compact (topic, date, headline only). Keep it that way — no summaries in lists.
- Tiles update automatically from the data; a new section needs a new tile in the T list.

## UI ROADMAP (owner sent 7 screenshots of The Bourbs, 17 Dec – saved in /home/claude/design-ref/)
Do ONE item per round, alongside content work. Similar, not identical. Keep our terracotta/teal identity.
1. ✅ DONE 17 Dec – Header: clean white sticky bar, round logo badge (drawn SVG: tepeta + sun), title, hamburger button on the right.
2. ✅ DONE 17 Dec – Hamburger drawer: search box at top + accordion groups with emoji (📰 Новини, 📅 Какво да правим, 🍔 Храна и пазаруване, 🏠 Живот в Пловдив) and "Твоят квартал" chips (Център, Капана, Старият град, Тракия, Кършияка, Каменица, Смирненски, Южен, Западен…). Dark teal variant like their dark menu.
3. ✅ DONE 17 Dec (shows 1 Dec–7 Jan) – Christmas lights strip under the header (seasonal: only in winter holidays).
4. ✅ DONE 17 Dec (1 Dec–7 Jan, links to the 🎄 article; after 20 Dec point it to a new holiday article) – Holiday banner at top (dismissible): "🎄 Коледа в Пловдив: базари, концерти, пързалка → Отвори празничния гайд" linking to an original holiday guide article.
5. "Разгледай по категория" cards: 2 columns, big emoji in tinted rounded square, title, short subtitle ("Къде да хапнем"), coloured count ("16 места").
6. ✅ PARTLY DONE 17 Dec (2-line summary in lists) – News cards: bold headline + 1–2 line summary + "Прочети още →" + small "по данни на …" line; a "Виж всички новини →" pill button.
7. ✅ DONE 17 Dec (field `g` on a news item: kick, big, unit, title, bars[[label,value,highlight]]; graphic shows only inside the article – owner REMOVED '📊 Анализ на деня' from home on 17 Dec: too cluttered, do not bring it back) – Feature/"investigation" cards with a big data graphic header (drawn bars, big numbers like "70,93 €/MWh") for our original analyses — e.g. heating price comparison, inflation.
8. ✅ DONE 17 Dec (swipeable strip of next 6 events) – "Какво се случва тази седмица" section on home with next 5 events.
9. ✅ DONE (basic, in drawer) – Search over news, events and places.
10. (Later, needs owner) Add-to-home-screen / app feel; newsletter – owner said NO for now.

## Design rules (owner request 17 Dec)
- Owner dislikes bland/black areas: keep every section coloured (tinted cards, vivid category colours, warm gradients). Dark theme = deep teal (#13292b), never plain black. Check BOTH themes with a screenshot after visual changes.
- Emoji on every category, topic, event and place (maps: TOPIC_EMOJI, CAT_EMOJI, evEmoji()). New categories need an emoji + a card in C list.
- Seasonal theme is automatic by month: winter ❄ snow + lights, spring 🌸, summer sun, autumn 🍂. Add holiday touches when relevant (Easter, Baba Marta 1 March, Christmas).
- ALIVE & INTERACTIVE (owner 17 Dec): every section header is an animated drawn SVG (classes a-sway, a-twk, a-bob, a-rise, a-drive, a-spin, a-glow, a-blink); every article opens with an animated topic scene (SCENE map per topic) or a data graphic; reading progress bar in articles; cards press/lift. DONE: '🎲 Играта на деня' – 5 rotating formats (doy%5): 0 🧠 quiz, 1 🃏 памет (find 6 pairs), 2 🤔 вярно/невярно, 3 ❄️ хвани снежинките (30-sec tap game, seasonal: 🌸/☀️/🍂), 4 🔍 емоджи, 5 🔤 разбъркани думи (3 Plovdiv words, tap letters; W list 8 words), 6 ⏳ кое е по-старо (5 pairs from 8 dated landmarks). Rotation is doy%7 – one per weekday. Owner: not always a quiz – mix in little 1–2 minute games; ideas to add: 'подреди по години', puzzle of the theatre, 'намери на картата', word scramble of Plovdiv places. Older note: 🧠 quiz (QUIZ) / 🤔 вярно или невярно (TF) / 🔍 познай мястото по емоджи (EMO); 5 questions, progress bar, score, finish screen, 🔥 daily streak (localStorage). Pools: QUIZ 10, TF 9, EMO 9 – ADD 3+ verified items to each pool EVERY FEW DAYS; new game formats welcome (e.g. 'подреди по години', 'кое е по-старо'), countdown chip in hero (Christmas → New Year). DONE: tap-to-flip guide cards (6). Next ideas: mini illustrated map of the Old Town, 'Днес в историята'.
- Visual over text: guides, fun facts and original pieces should get an illustration (emoji banner or drawn SVG). No photos from other sites.
- "Знаете ли?" = carousel of 3 facts from the FACTS pool, the set changes every 3 days, auto-advances every 30 s, swipeable, loops. Pool has 13 facts – add 3+ new verified facts EVERY FEW DAYS so sets keep changing.

## How often to check

| How often | What                                              |
|-----------|---------------------------------------------------|
| Weekly    | Events, "this weekend" section, the homepage digest |
| Monthly   | Restaurants, cafés and bars (closed? new? hours)  |
| Every 3 months | Services, gyms, kids' places, shops           |
| Every 6 months | Sights, museums, parks (hours, ticket prices) |
| Once a year | The guide for newcomers, the FAQ, dead links across the whole site |

---

## By category

### 1. Events (Събития) – WEEKLY
- Add events for the next 2–3 weeks
- Past events are hidden automatically by date (no manual work needed)
- Check for cancelled or moved events
- Candidate sources (to confirm when building): visitplovdiv.com, plovdiv.bg, eventim.bg, ticketstation.bg, the Drama Theatre, the Opera, the Roman Theatre programme, Kapana events

### 2. Homepage "this week" digest – WEEKLY
- Pick 5–8 highlights from Events
- Update the date range in the heading

### 3. Restaurants (Ресторанти) – MONTHLY
- Remove places that have closed
- Add new openings
- Check opening hours, phone numbers and links
- Update the "проверено на" (last checked) date on each listing

### 4. Cafés and bars (Кафенета и барове) – MONTHLY
- Same as restaurants

### 5. Sights (Забележителности) – EVERY 6 MONTHS
- Opening hours (summer and winter hours differ)
- Ticket prices
- Closures for restoration

### 6. Museums and galleries (Музеи и галерии) – EVERY 6 MONTHS
- Hours, prices, free days
- Major exhibitions: these are events, so they go in category 1

### 7. Parks and playgrounds (Паркове и площадки) – EVERY 6 MONTHS
- New or renovated playgrounds
- Closures

### 8. Kids and family (За деца) – EVERY 3 MONTHS
- Activities, kids' centres, classes

### 9. Sport and fitness (Спорт и фитнес) – EVERY 3 MONTHS
- Gyms, pools (summer pools open and close seasonally), courts

### 10. Map links – checked along with each listing
- Each listing links to Google Maps, so there is no map to maintain
- Check only that the link still points to the right place

### 11. Guide for newcomers and FAQ – ONCE A YEAR
- Transport, ticket prices, useful phone numbers, municipal services

### 12. Whole site – ONCE A YEAR
- Check every link for dead ones

---

## Planned later (add a maintenance schedule when built)
- - English version – every change has to be made twice
- Featured (paid) listings – check who has paid each MONTH
- Embedded map

---

## Not planned (removed by owner)
- Newsletter, emails, logins, scheduled automatic updates

## Things to confirm on the next check (unverified at launch)
- Exact neighbourhood for: Memory, Smokini, Le Petit Paris, Barber & Cat, Multi Culti, Sladkarnitsa Molle, Bee Bop Café (currently set to "Център")
- Times for the Big Band concert (25 Dec) and the folklore show (28 Dec)
- Children's Railway: is it running this season?
- Old Town combined ticket: current price and which sites it includes

## Pending dates to watch
- Crime/court stories: don't name accused private people (use age/role); convicted can be named only if the court report does
- Heating explainer (Наши анализи): update if EVN Plovdiv has outages or KEVR changes prices; Sofia compensations payable after 21 Dec
- 17 Jan 2027: ICE PARK closes – remove the place card and the `keep` news item
- Puppet theatre programme for January – pptheatre.com (check ~25 Dec)
- 7 Jan 2027: remove keep from holiday guide; turn off banner (automatic) 
- 4 Jan 2027: ул. „Иван Вазов“ closes for repair – update the news item and add to the guide
- 3 Jan 2027: „Коледа в Пловдив“ ends
- „Ергенът: Марс и Венера“ start date – not announced yet

## Event pages (owner request 17 Dec 19:31) – with every event added
- Every event in EVENTS opens its own page (#e…id) with: when, where + Google Maps button, entry/price, busiest times ("наш съвет"), who it's for, how to get there.
- Price: shown as free ONLY if info says "вход свободен" (or it's a базар/фест). Otherwise "не сме потвърдили цената". When a real price is verified, add it to the event's info text (or add a price field and show it).
- Crowd tips and transport are editorial tips by event type (evKind / EV_TIPS) and are labelled "наш съвет". Never present them as organiser info.
- VENUES table in the code: verified addresses (17 Dec) — Куклен театър ул. „Христо Г. Данов“ 14; Драматичен театър ул. „Княз Александър I“ 38 (dtp.bg); Дом на културата „Борис Христов“ ул. „Гладстон“ 15 (domborishristov.com). Recheck yearly.
- TODO: verified ticket prices; addresses for Bee Bop, Rock Bar Download, Епископска базилика, Градска художествена галерия.

## SCORE RULES (owner)
- ~4/5 → 6–8 orange→green; ~3/5 → 4–5 orange→red; ≤2 red „не препоръчваме“ with reasons.
- 10/10 only with proven:true (many reviews, near-zero complaints). Perfect score but few reviews → few:true + cap (Claude picks ~8.5–9.3 from the review tone) → shown with * and note. Otherwise cap 9,4.

## Place pages (OWNER: VERY IMPORTANT, 17 Dec 20:14) – fill ALL places, a few per round
- Every place opens its own page (#p…). Fields: more (longer description), addr, url, price (only verified, in EUR), like[] (what visitors praise), meh[] (common complaints), tip ("наш съвет"), src[] (where we read it).
- Visitor opinions: SUMMARISE in our own words from public reviews (Tripadvisor, Wanderlog, Foursquare, In Your Pocket, blogs). Never copy review text; never invent opinions. If no reviews found, leave like/meh out.
- Google Maps star ratings and review text are NOT copied onto the site (Google's terms + copyright); every page has "⭐ Виж отзивите" button to Google Maps instead. Owner was told.
- PHOTOS: only freely licensed Wikimedia Commons photos, saved as artifact files img/<slug>.jpg (remote images are blocked by the page's security policy) with author+licence credit. Pipeline in /home/claude/work/AGENT_BRIEF.md (browser screenshot of Special:FilePath?width=800 → /home/claude/tools/cropimg.py). Businesses without free photos keep the illustrated banner.
- DATA: rich place data lives in /home/claude/work/batch*.json + px_base.json → merged into `const PX` by /home/claude/tools/mergepx.py. EVERY publish must include all img/* files (publish_files patch mode keeps old ones).
- Done 17 Dec: Античен театър, Небет тепе, Епископска базилика, Малката базилика, Античен стадион, Сахат тепе. NEXT: Старият град, Капана, Джумая джамия, Римски одеон, museums, then restaurants/cafés, parks, kids, shopping, sport. Also event venues → link events to place pages where the venue exists.

## NIGHT PLAN from 00:31 18 Dec (owner 21:12) — 3-minute rounds, owner AWAY
RULE: do only things that need NO permission prompts. Never use the cloud browser (each action prompts). If anything asks for permission or is refused → skip it, note it under "Waiting for approval", continue. Helper agents allowed only with WebSearch/WebFetch/Bash/file tools (no browser).
Owner sent 3 Bourbs screenshots (events page with Today/Tmrw/Week/Month chips, List/Cal/Map toggle, city + category filters, counters; restaurants list with cuisine badges, $$ price, friendly tags like Family-Friendly/Takeout, Google+Apple Maps buttons, "View details →").
GITHUB: run /home/claude/tools/gitsync.sh about every 5th round (~15 min). If push needs permission or fails, skip.
ROADMAP (in this order, a piece per round, test each with a headless screenshot):
1. FRIENDLY TAGS on every place: field tags[] (Bulgarian, emoji): e.g. 👨‍👩‍👧 За семейства, 🐶 С домашни любимци, 🌱 Веган опции, 🌇 Гледка, ☀️ Тераса, 🆓 Безплатно, 💸 Евтино, 🎶 Музика на живо, 🍷 Вино, ☕ Специално кафе, ♿ Достъпно, 🅿️ Паркинг, 🥡 За вкъщи, 💑 Романтично, 🧒 За деца, 📸 За снимки. Derive only from the place's own text/sources; show chips on cards + detail page; tag filter chips in places view. Price level badge (€/€€/€€€) when known. Add an Apple Maps button next to Google.
2. EVENTS like Bourbs: counters (Днес/Седмица/Месец/Общо), time chips Днес/Утре/Седмица/Месец, category filter (Музика, Театър, За деца, Празници, Изложби, Спорт, Безплатно), List / Календар (month grid) toggle. Show start time HH:MM on every card; end time where known.
3. NEWS TIMES: add optional field tm:"HH:MM" to NEWS items (published time from the source) and show "днес, 17:24" / "вчера"; keep for new items going forward.
4. MAP ("Карта"): GitHub Pages is LIVE (https://stu1901321033.github.io/plovdiv-dnes/) → build a REAL map there: Leaflet 1.9.4 from cdnjs + OpenStreetMap tiles (credit OSM), navigator.geolocation live location ("📍 Къде съм" button, blue dot, nearest places list), category filter chips, marker clusters, pins = places + event venues (ll:[lat,lon]). Inside the Claude artifact tiles/geolocation are blocked: detect that (tile load error / location denied) and show a note "Картата с живо местоположение работи на публичния сайт" with the link + the list fallback below. OLD fallback idea (only if needed): our own SVG map of Plovdiv: Maritsa river, the hills (тепета), main boulevards, neighbourhood labels; pins from lat/lon for every place and event venue (collect coordinates: Wikipedia/official sites/addresses — field ll:[lat,lon]; mark approximate ones). Category filter chips so only that category shows; tap pin → card → detail page. "Около мен": pick a neighbourhood or a place → list nearest by distance. Button "Отвори моето местоположение в Google Maps" for real live location. Tell owner live GPS inside the page isn't possible.
5. Then normal rounds: news (primary sources), events, more place text, scores.

## IDLE-ROUND MENU (owner 18 Dec 08:18: when there's no news, do one of these)
- EVENTS: find and add upcoming Plovdiv events (concerts, theatre, exhibitions, kids, Christmas/New Year programme, sport matches) for the next 2–4 weeks with verified date/time/place; free/price only if stated.
- PLACES: add new places (popular restaurants, cafés, bars, shops, gyms, kids places, hidden gems) with full data (d, more, addr, url, hrs, like, meh, tip, score from non-Google sites, src) via /home/claude/work/newplaces*.json → tools/addplaces.py; add coordinates to work/coords_extra.json when found via search.
- UI/renovation: visual QA at 420px and fix; small features (e.g. save favourites in localStorage, share button, "Днес в Пловдив" summary card, dark-mode polish, faster loading).
- FROM THE BOURBS (re-read 18 Dec via WebFetch; live site still unreachable in the browser): new categories to consider — 🔧 Услуги (ВиК техник, ключар, ветеринар…), 🐾 Домашни любимци, 🏫 Училища/детски градини, ⛪ Храмове, 🍼 Ясли/детски центрове, 🚚 Храна на колела; hero stat counters (събития тази седмица / места / новини днес); "Featured stories" = our own investigations from public records ("Разследвания"); a ~~"Предложи място/събитие" page~~ (done 08:42) (no login, mailto/copy text only); 'new to the area' block. NO newsletter (owner rule).
- CONTENT: guides/explainers (original), new quiz/fact items from verified content, update stale info (closed places, past events).

## Change log
- 18 Dec 08:28 – Event: Candlelight Vivaldi at Военен клуб, 24 Jan–14 Feb, from 30 € (Fever). Bourbs ideas added to IDLE menu.
- 18 Dec 08:23 – Favourites: "🤍 Добави в любими" on place pages (localStorage, this browser only) + "❤️ Любими (N)" filter chip in places.
- 18 Dec 08:20 – Owner back: 3-minute rounds again; idle rounds use the IDLE-ROUND MENU.
- 18 Dec 07:56 – Map: 68 places/venues with coordinates (45 exact, 23 approx — popup says "приблизително"). 21 missing (Айлякрия, Torro Grande, Св. Марина, Le Petit Paris, Пълдин, Филипопол, Алафрангите, Даяна 3, Pizza Lab, Happy, Green Library, Family Coffee, Dealicious, Dwell, Адата, ICE PARK, Марково тепе мол, Kamenitza Pool, ВСИ, мостът Гладстон, стълбите Каменица) — geocode later (Nominatim blocked; browser needs owner). Check: Гребна база point, Крумово museum point, Исторически музей building.
- 18 Dec 07:53 – Map: first 29 places with coordinates (coords helper resumed, search-first fetching). Pins live on the GitHub site. No court decision news yet.
- 18 Dec 07:43 – News: EVN 540 km grid / 108 substations / Топлофикация figures.
- 18 Dec 07:40 – News: first smart bus stops (Тунела, ~300 planned); water leaking from parking in Кючук Париж 2+ months (follow ВиК reaction). Leads: 540 km new power grid (podtepeto 17 Dec 15:49).
- 18 Dec 07:35 – Explainer: 20 electric buses for Екобус (Капитал 8 Dec + Екобус management change 17 Dec). Follow: routes, start date.
- 18 Dec 06:12 – Drugs article: ombudsman Велислава Делчева's letter (patients' health checks, full digital traceability, checks in children's onco-haematology clinics in Sofia & Varna). GitHub synced.
- 18 Dec 06:07 – News: budget re-cut 7.5 mln € + Math gymnasium (TrafficNews). Follow: tech design early Jan, 2027 budget early Feb.
- 18 Dec 06:02 – Morning rounds resumed. Event: „Форум за река Марица 2026“ today 9:30, Дом на културата, free. Leads: council budget re-cut by 7.5 mln € (trafficnews 17 Dec 18:00, debate on new Math gymnasium); ombudsman wants checks in all onco-haematology wards; head of УМБАЛ Пловдив is son of the arrested hospital pharmacist (plovdiv-online — handle carefully: no names of accused, presumption of innocence); exhibition „Дядо Коледа и приятели“ at Градска художествена галерия.
- 18 Dec 01:54 – Night idea list exhausted (no news at night, coords helper still waiting for permission). To save the owner's allowance, idle 3-min rounds paused 01:54–06:00; 3-min rounds resume at 06:00 with fresh news.
- 18 Dec 01:47 – True/False pool +3 verified statements (печки, Браниполе, Тримонциум награда).
- 18 Dec 01:39 – QA home: "Важното днес" no double emoji.
- 18 Dec 01:35 – Events: search box (title, place, area, description).
- 18 Dec 01:31 – Events: "🎄 Коледна седмица" period chip (21–27 Dec), auto-hides after 27 Dec. GitHub synced.
- 18 Dec 01:27 – Quiz pool +3 verified questions (Епископска базилика IV век, Тримонциум 8 проекта, въздух 2 дни).
- 18 Dec 01:19 – QA: related-news list no longer shows a double emoji when the title starts with one.
- 18 Dec 01:15 – Articles: "📎 Свързани и още новини" — up to 3 same-topic first, then latest; with emoji + time.
- 18 Dec 01:10 – Events: for today's timed one-day events "🕒 Започва след X ч. Y мин." / "🔴 Тече сега" (2 h after start). GitHub synced.
- 18 Dec 01:06 – Places: 🟢 Отворено сега / 🔴 Затворено сега chip — only for simple daily hours ("Всеки ден 9:00–23:00"), viewer's clock; on cards + detail.
- 18 Dec 01:02 – Places: sort menu (Препоръчани = featured→photo→score, Най-висока оценка, Със снимка първо, По име).
- 18 Dec 00:59 – Home tile "🗺️ Карта" (replaced "За новодошли", still in menu) + map link in the ☰ menu. GitHub synced 00:56. Coords helper waiting for WebFetch permission (owner away). Night news search: nothing new yet.
- 18 Dec 00:58 – Roadmap 4a: "🗺️ Карта" view (#map, nav link): Leaflet 1.9.4 (cdnjs, lazy) + OSM tiles, circle pins coloured by category (+ events in next 30 days at their venue), category chips, "📍 Къде съм" geolocation + nearest-8 list with distances; in Claude artifact → note linking to public map. Coordinates: helper agent collecting into work/coords.json → tools/coords.py fills const COORDS. Couldn't test Leaflet locally (cdnjs blocked in workspace) — CHECK on GitHub Pages.
- 18 Dec 00:48 – Roadmap 3 DONE: news show time when known (field tm:"HH:MM", e.g. "Днес, 17:39") on cards, top list and article. RULE: every new news item gets tm from the source's publish/update time when available.
- 18 Dec 00:44 – Roadmap 2b DONE: events List/Календар toggle — month grid (пн–нд), counts per day, today outlined, tap a day → that day's events, ‹ › months, respects category chip.
- 18 Dec 00:39 – Roadmap 2a DONE: events counters (днес/седмица/месец/общо), period chips Всички/Днес/Утре/Седмица/Месец, category chips with counts (Музика, Театър, За деца, Празници, Изложби, Спорт, Безплатно), start time on every card. NEXT 2b: List/Календар toggle (month grid).
- 18 Dec 00:35 – Roadmap 1 DONE: friendly tags (auto from each place's own text via TAG_RULES + optional tags[]), tag filter chips in places view, tags on cards + detail, Apple Maps button. Watchdog re-enable blocked by auto mode → skipped (Waiting for approval).
- 17 Dec 21:26 – GitHub Pages LIVE: https://stu1901321033.github.io/plovdiv-dnes/ (owner enabled it).
- 17 Dec 21:25 – GitHub repo stu1901321033/plovdiv-dnes (public test site) pushed; local clone /home/claude/plovdiv-dnes. Sync every ~15–20 min (GitHub Pages ~10 builds/hour) with /home/claude/tools/gitsync.sh after a checked publish. Pages must be enabled by owner (Settings → Pages → Deploy from branch main, / root) — proxy blocks the Pages API. Site URL: https://stu1901321033.github.io/plovdiv-dnes/
- 17 Dec 21:18 – Moving to GitHub: the GitHub integration can't CREATE repos (403). Owner (GitHub stu1901321033) must create empty private repo `plovdiv-dnes` on github.com and give the Claude GitHub app access; then add_repo(push) + git push the ready local repo /home/claude/export/plovdiv-dnes (commit 6cbf9d1). Sent owner plovdiv-dnes.zip export. Later: make public + GitHub Pages → real Leaflet/OSM map + live GPS.
- 17 Dec 21:15 – Owner: resume at 00:31 with no-permission work only; NIGHT PLAN + roadmap written above.
- 17 Dec 20:58 – OWNER: "finish and stop". Loop stopped: next round + hourly watchdog switched OFF, photo helper stopped. To resume: re-enable watchdog or start a round manually.
- 17 Dec 20:58 – Home: "⭐ Топ места" strip — highest-scored places that have a photo (top 10, 6 shown, rotates daily).
- 17 Dec 20:55 – News: council refused out-of-court sale of municipal share of plot under Бунарджика (court hearing 18 Jan 2027 — follow up; private co-owner not named).
- 17 Dec 20:44 – Photo helper stopped early (browser request rejected); 14 gallery photos in (Театър, Старият град, Капана, Небет тепе, Стадион). Owner asked to allowlist hosts: told him to add upload.wikimedia.org + commons.wikimedia.org in claude.ai Settings > Capabilities — then photos download from the shell with NO browser pop-ups (use API + curl in a NEW chat if this one doesn't pick up the setting). Helper scripts: /home/claude/work/scripts/turl.py, addp.py.
- 17 Dec 20:41 – +20 new places (Хисар капия, Римски форум, Альоша, Пеещите фонтани, Мильо, Къща Хиндлиян, Крумово, Айлякрия, галерии, църкви, Пловдив Плаза, Колежа…) → 80 places. Galleries for Театър, Капана, Небет тепе, Старият град.
- 17 Dec 20:38 – OWNER: more photos. Place pages now support a swipeable photo gallery (field gallery[]). Photo helper agent collects main + 2–4 gallery photos per place (batchP.json).
- 17 Dec 20:35 – OWNER: full freedom, agents + browser allowed, Claude decides ideas. New helper adds ~20 NEW places (newplaces1.json → tools/addplaces.py adds base entries + merges rich data).
- 17 Dec 20:36 – OWNER score scale: public 5-pt rating mapped to a stricter 10-pt scale (SC_PTS: 3→4.5, 4→7, 4.5→8.6, 5→10). Colours: ≥8 green, 6–8 orange→green, 4–6 red→orange, <4 red "⛔ Не препоръчваме" + why (from meh). Labels: Препоръчваме / Добро / Смесени мнения / Не препоръчваме. Don't be afraid of low scores.
- 17 Dec 20:31 – Event pages link to the venue's place page ("📍 За мястото") when the venue is in PLACES. 60 places merged, 6 photos.
- 17 Dec 20:32 – Place pages: score circle + bar (0–10) averaged from public NON-Google ratings (Tripadvisor, Foursquare…, sources named), "💬 Какво казват хората" verdict, score badge on cards; Map and Reviews merged into one "🗺️ Карта и отзиви" button (owner: clutter). Owner asked to convert Google ratings — NOT done (Google terms / would be misleading); scores come only from other sites' public ratings. 34 places merged.
- 17 Dec 20:25 – Merged helper data: 13 places with full descriptions.
- 17 Dec 20:30 – Place pages: real photos (first: Античен театър), photo thumbnails on place cards, 'closed' warning. 4 helper research agents started (sights/museums, restaurants, cafés, parks/kids/shops/sport) — merge their batch files as they land.
- 17 Dec 20:25 – Places are now tappable with their own pages; first 6 sights filled with description + visitor opinions + tips.
- 17 Dec 20:11 – 4 new "Знаете ли?" facts from this week's verified articles (air forecast, heater swap, external PM share, Тримонциум contest). Searched Марица 2030 forum + ОДМВР holiday measures: nothing Plovdiv-specific yet. REMOVE the Семирамида-in-Sofia fact after 21 Dec.
- 17 Dec 20:07 – News: air-pollution 2-day forecast system (Община Пловдив). Спортист на Пловдив 2026 already covered (no retry needed). vikpd.bg not fetchable (robots) — use search/news for water outages.
- 17 Dec 20:03 – Event pages: "📌 Добави в календара" (Google Calendar link; timed events 2 h, others all-day). Checked ВиК/EVN for 18 Dec outages: nothing found via search — check vikpd.bg / evn.bg directly next time.
- 17 Dec 19:59 – Events: "🎲 Изненадай ме" button opens a random event from the next 7 days. Searched: Спортист на Пловдив 2026 and Културен календар 2027 — no confirmed details yet, retry later.
- 17 Dec 19:55 – Drugs-case article: БСП declaration + extraordinary council health commission to hear КОЦ leadership on Mon 21 Dec. FOLLOW 21 Dec. Lead: council approved IVF funding for residents (44 votes, unanimous) — write when rules/amounts are published; Александра Начева = Спортист №1 на Пловдив 2026; Културен календар 2027 adopted.
- 17 Dec 19:50 – News: air-conditioner ("Чист въздух") lawsuit won, €1.24m still owed; drugs-case article: PP-DB councillors ask council to hear КОЦ manager (follow: did the hearing happen 17 Dec? council vote on loan extension).
- 17 Dec 19:46 – News: Тримонциум underpass competition results (lead done; exhibition in Дом на културата foyer from 17 Dec, end date unknown — add as event if a date is announced). Events: 2 free Christmas plays at „Ирини“ (19 & 20 Dec, 16:30). Event pages: free-until-full crowd tip.
- 17 Dec 19:40 – Event pages: verified addresses + organiser buttons for the 3 main venues; colourful gradient banners per event type.
- 17 Dec 19:35 – Events are now tappable: each event has its own detail page (location + map, date/time, entry, busy times, audience, transport), "Подробности →" on cards, home "Тази седмица" cards and search results open the specific event. Watchdog re-enable was BLOCKED by auto-mode – owner must approve.
- 2026-12-17: File created; categories 1–12 planned.
- 2026-12-17: Round – practical guide '🏛️ Кои музеи работят по празниците' (keep:true – remove after 4 Jan); 3 TF items. Archaeological museum + art gallery holiday hours still unknown – add when published.
- 2026-12-17: Round – drugs case: protest, patient complaints, ombudsman, КОЦ statement, uniform drug prices proposal; Loko parted with Жулиан Лами; jobs item (219 vacancies); fact #22 (540 km grid). Leads to follow: Plovdiv scientists' laser landslide warning system, Liminal competition for Тримонциум underpass.
- 2026-12-17: Round – 7th game '⏳ Кое е по-старо?'.
- 2026-12-17: Round – full articles: 'Игри на волята' 8 (merged the Черешката item into it), 'Биг Брадър' frozen; 3 specialty cafés (Family Coffee Roasters, Dealicious, Dwell – neighbourhood of first two to confirm); 3 TF items. Rule: skip places whose only source is years old.
- 2026-12-17: Round (clutter review) – home category grid cut from 18 to 12 cards (removed news-topic cards Пловдив/Спорт/Шоу/България/Анализи + Въпроси; all still reachable via Новини chips and the ☰ menu). 3 QUIZ items. Home order now: banner → hero+countdown → Важното днес → Тази седмица → Разгледай (12) → Знаете ли? → Играта на деня.
- 2026-12-17: Round – holiday guide '🎄 Коледа в Пловдив 2026' (11 parts, animated xmas scene via field sc:'xmas', keep:true until 7 Jan); banner now points to it; facts 19–21; fixed invisible logo text in the article bar.
- 2026-12-17: Owner – removed '📊 Анализ на деня' block from home (clutter).
- 2026-12-17: Round – Events filter chips (🆓 Безплатно / 🧸 За деца / 🎵 Музика) + green 'Безплатно' badge (auto: 'вход свободен', базар, фест); evening updates folded into existing articles (Cultural calendar 3,3 млн €, Math school debate, Loko owner from Pernik, parliament hearing + export tracking, truck >1h on Trakia); 3 EMO riddles. Editorial: prefer updating existing stories over adding near-duplicates.
- 2026-12-17: Owner – back buttons: round ← in the header on every non-home view + '← Назад' pill at the top of each section; holiday banner shows on home only (less clutter).
- 2026-12-17: Round – word-scramble game (6th format), 3 TF items; topic 'Политика' renamed '🇧🇬 България' (covers national politics + economy) – editorial decision.
- 2026-12-17: Owner request – mini games (memory, catch-the-snowflakes) added to the daily rotation; flip cards in the guide; 2 quiz questions.
- 2026-12-17: Owner request – daily game with 3 rotating formats + streak.
- 2026-12-17: Round – quiz on home, countdown to Christmas/New Year, facts 17–18.
- 2026-12-17: Owner request – animated headers (events, places, news, guide), animated topic scenes in articles, reading progress bar, card press effects.
- 2026-12-17: Round – council session article with spending graphic; drawn SVG headers for Events and Places; Cat & Mouse bar.
- 2026-12-17: Round – weather-to-Christmas article with graphic (update daily until 28 Dec), facts 15–16, coloured counts on category cards.
- 2026-12-17: Round – 'Тази седмица' strip on home, fact #14 (stadium/Delphi), drugs case: 11 detained, КОЦ says treatment continues.
- 2026-12-17: Owner request – fun-fact carousel (3 at a time, 30 s, swipe, infinite), pool grown to 13.
- 2026-12-17: Round – data-graphic cards (heating prices, inflation), 'Анализ на деня' on home, 2 places (Сахат тепе, Малката базилика).
- 2026-12-17: Round – Младежки хълм case article (8 paras, no minors' names), news lists show 2-line summary, Episcopal Basilica place + event; colourful lower page/dark teal theme.
- 2026-12-17: Round – holiday banner; drugs-case article updated (hospital heads dismissed, all hospital pharmacies to be checked).
- 2026-12-17: Round – white header + logo badge, hamburger drawer (search, emoji groups, neighbourhood chips), lights strip, search view, weekend guide 19–20 Dec (orig, keep:true – remove after 20 Dec).
- 2026-12-17: Design round – emoji category grid (18 cards), daily fun fact, seasonal snow/lights, emoji in news, events, places, article banners.
- 2026-12-17: Redesign – home page with tiles, separate section views, compact news lists.
- 2026-12-17: Round 8 – full articles: two court rulings on fatal crashes (7 paras, no names of accused), original guide on January power bills (7 paras). Primary-source check: vik.bg pages stale in search; EVN planned outages via bg-spirane.com/er-yug work.
- 2026-12-17: Round 7 – first original piece (heating: Sofia vs Plovdiv, 9 paragraphs), new topic 'Наши анализи', drugs-case article extended to 8 paragraphs.
- 2026-12-17: Round 6 – ICE PARK (article, event, kids place), 3 puppet shows, 8 restaurants (traditional, vegan, pizza, sushi).
- 2026-12-17: Round 5 – news now opens inside the site; 5 full articles (oncology case, inflation, football, Ivan Vazov, bus station); mobile menu fixed.
- 2026-12-17: Round 4 – 11 news items (national, sport), 4 events (Капана Фест, Стенли, Hayes & Y), new Shopping category with 4 places; Big Band time 12:00.
- 2026-12-17: Round 3 – FAQ, roads box, 8 news items, 11 events (theatre Jan 2027, opera 18 Dec), 3 restaurants/cafés; Multi Culti moved to Капана.
- 2026-12-17: Round 2 – added the News section (20 items, 5 topics) and 6 events (concerts 19 Dec – 8 Jan).
- 2026-12-17: Version 1 built with 11 events and 37 places in 7 categories. There is no separate "Kids and family" or "Sport" schedule change. The "Guide for newcomers" section on the site = category 11.
- 18 Dec 08:36 – Home hero: 4 clickable stat counters (news today, events this week, places, map) with count-up animation (respects reduced motion).
- 18 Dec 08:42 – New page #suggest „Предложи място/събитие“: place/event/fix tabs, builds copy-ready text (no login, nothing sent), publishing policy note; linked from ☰ menu (Живот в Пловдив) and footer. GitHub synced 08:37.
- 18 Dec 08:50 – OWNER REQUEST: Map ranks „⭐ Най-добри наблизо“ (default) = score/(1+(km/1.5)^1.3); unscored=6, few-review scores shrunk toward 7 (field few:true, Bar The Post), <4 excluded; toggle „📍 Най-близо“. Live tracking via watchPosition (⏹ stop button, re-ranks every 4 s while walking, stops when leaving #map). Pins sized by score, top-3 gold ring + 🏆, popups show score and distance; list shows category, metres, walk minutes.
- 18 Dec 08:46 – Event: Candlelight „Коледна класика“, Военен клуб, 19 Dec 21:00, from €45 (Fever).
- 18 Dec 08:50b – few-review scores: card badge gets *, place page notes „на база малко отзиви“. No court news yet.
- 18 Dec 08:55 – OWNER RULE (08:50): 10/10 only for proven-perfect places (field proven:true: many reviews, ~no complaints). Perfect score from few reviews → 9,0* (few:true). All other scores capped at 9,4. Central function scOf(p) used for badges, place pages, map ranking and sorting. Currently no place has proven:true (the four former 10s had complaints in their summaries). Applied to our non-Google sources (Google numbers are still not copied).
- 18 Dec 08:54 – Few-review cap is now per place (field cap); Bar The Post 8,8* (praise for cocktails/atmosphere, price complaints).
- 18 Dec 09:00 – New category „⛪ Храмове“ (route #temples, colour #3d6fb4, map chip): moved Св. Лудвиг, Св. Марина, Св. св. Константин и Елена, Джумая джамия (field oc keeps old ids/favourites working); added Църква „Света Богородица“ (Wikipedia-sourced, exact coords, no score yet). Overrides now live in work/batchZZ_overrides.json (Bar The Post few/cap) so mergepx keeps them. TODO: Св. Марина coords, photo for Св. Богородица, more temples (Св. Неделя, Св. Петка, синагогата „Цион“).
- 18 Dec 09:00b – Храмове: added Синагога „Цион“ (ул. Цар Калоян 13, exact coords, visits by appointment) and Църква „Света Неделя“ (1832, BAS article; no coords/address yet). 7 temples now.
- 18 Dec 09:05 – OWNER REQUEST: daily game shows „📖 Научи повече: … →“ after each answer (quiz, вярно/невярно, emoji). LEARN table (regex → place/event/news/guide) + learnFor(); 46/51 questions linked. When adding new QUIZ/TF/EMO items, add a LEARN rule if the topic has a page. Missing pages: Културен календар 2027, печки, Марково тепе, библиотека „Иван Вазов“, Опера.
- 18 Dec 09:10 – Храмове: +Арменска църква „Сурп Кеворк“ (hours/address from plovdiv.bg, no coords yet); Св. Марина now has exact map pin (AroundUs GPS 42.14619,24.75056 — verify on map), hours 7–20; Св. Неделя bell tower fact. 8 temples. Still no coords: Св. Неделя, Сурп Кеворк.
- 18 Dec 09:12 – OWNER (09:02): focus on photos. Launched 3 photo helpers (work/PHOTO_BRIEF.md → batchPH1/2/3.json, files *-m.jpg). Reused existing photos+credits for 3 duplicate entries (планетариум, Гребна база бягане, Лаута детски). 6 places had main photo files but lost credits (Античен стадион, Небет тепе, Капана, Старият град, Джумая, Римски одеон) — helper 1 re-sources them; until then they show gallery only. When helpers finish: run tools/mergepx.py, pubfiles.py (publish new img/*), --mark, gitsync.
- 18 Dec 09:12 – Photo wave 1: helper 3 done (Хиндлиян+gallery, Аптека Хипократ, Златю Бояджиев, Колежа, Музей на авиацията — all CC0/CC BY-SA/PD with credit). Skipped (no free Commons photo): Куклен театър, Пловдив Плаза, ВСИ, Мол Пловдив, Марково тепе мол. Helpers 1 (ancient sites) and 2 (temples) still running. Note: gallery item istoricheski-muzey-2 credit says only 'Attribution' (old) — verify licence on Commons.
- 18 Dec 09:16 – Photo wave 2: helper 1 done — 10 places got main photo with credit (Античен стадион+gal, Небет тепе+gal, Капана, Старият град, Джумая, Римски одеон, Хисар капия, Римски форум, Ирини, Градска галерия). 34 places now have a main photo. Helper 2 (temples) still running — waiting on a permission prompt.
- 18 Dec 09:14 – OWNER: "finish and stop for now". Round loop stopped (scheduled round deleted), temples photo helper stopped (batchPH2.json only has Св. Лудвиг). Site + GitHub in sync at 09:10; 34 places have main photos.
## RESUME NOTES (when owner says continue)
- Re-create the 3-minute round via send_later (prompt: news check → one IDLE-ROUND MENU item → publish → gitsync every ~15 min).
- Photos still missing: temples (Св. Богородица, Цион, Св. Неделя [img file exists: cirkva-sveta-nedelya-m.jpg but not in JSON], Сурп Кеворк, Св. Марина, Св. св. Константин и Елена), Пеещите фонтани, Альоша, Мильо, Остров Адата, Главната улица. Restaurants/cafés/malls: no free photos — skip.
- Check licence of gallery photo istoricheski-muzey-2.jpg (credit only 'Attribution').
- Hourly watchdog still disabled; owner has not answered about re-enabling.
- 18 Dec 09:20 – BUGFIX (owner screenshot): opening a place from a map popup showed the Leaflet map over the place page (Leaflet panes z-index 400–1000 > #reader z-index 20). Fix: #map .mapw{z-index:0;isolation:isolate} so the map's layers stay inside its own stacking context. Verify on the live GitHub site (map only works there).
- 18 Dec 11:25 – Another AI pushed 12 photos straight to GitHub (commits 3395fab, e4ef592, d290aa2: temples, Альоша, Главната, Адата, Мильо, Старият Пловдив, Капана магазини). Reviewed: all images match their places, credits CC0/PD/CC BY/CC BY-SA with author. Merged into work/batchZZ_overrides.json (re-saved at ≤1000 px, ~150 KB each) so our index.html keeps them; gitsync overwrites repo files with ours. LICENCES NOT VERIFIED on Commons (taken from the other AI's credits) — spot-check. ~46 places now have a main photo. Do NOT let other tools edit repo index.html directly (it gets overwritten).
- 18 Dec 11:30 – OWNER: map „Подробности“ no longer opens the full-page reader; place/event details now open UNDER the map (#mapDet panel, ✕ Затвори, map stays; works from popup and from the nearby list; capture-phase click listener because Leaflet stops popup click propagation). Tested via DOM (hash stays #map). Verify on live map.
- 18 Dec 11:30 – Removed gallery photo istoricheski-muzey-2 (Исторически музей) – credit was only "Attribution", licence unverifiable. Other AI's 12 photos still unverified (search couldn't open Commons file pages). No court news (oncology case) found.
- 18 Dec 11:40 – OWNER: keep a separate list of places needing photos. tools/photolist.py regenerates work/PHOTO_NEEDS.md (+.json) from index.html (run after every mergepx / new place); notes for places with no free photo go in work/photo_skip.json. Owner gives the .md to the other AI (branch photo-updates, folder new-photos/ + photos.json with Commons URLs); I review and merge. Send the file with SendUserFile when the owner asks.
- 18 Dec 11:42 – Other AI pushed branch photo-updates: new-photos/photos.json with Commons file URLs + author + licence for the 12 merged photos. Only that file is new (its index.html diff is just the older version – ignore). WebFetch of one URL (Sv.nedelja_plovdiv.JPG) returned url_not_found, so licences are still not independently verified; keep photos (credits show author/licence), re-check later via browser only if owner is chatting.
- 18 Dec 11:52 – OWNER (11:46): back to features/categories/places. New place „Държавна опера – Пловдив“ (Забележителности, Център; facts from operaplovdiv.bg: orchestra successor of Plovdiv Philharmonic 1945, Opera Open 2026 23 Jun–9 Sep; address пл. „Централен“ 1 and approx pin from Sygic — verify). LEARN rule for Опера added. 85 places, 39 need photo (work/PHOTO_NEEDS.md regenerated).
- 18 Dec 11:58 – OWNER (11:47): "do more in these rounds" → batches. +6 places: Параклис „Св. Никола“ (Храмове; stnicholascenter + visitplovdiv/ArrivalGuides), Парк „Отдих и култура“, „Рибница“, „Белите брези“, „Каменица“, Дондуковата градина (Паркове; Lost in Plovdiv parks article, own words, no coords/photos yet). 91 places, 45 need photo. addplaces.py CATS now includes Храмове.
- 18 Dec 12:05 – NEW FEATURE: page #walks „🚶 Маршрути за разходка“ (6 routes built from existing places by name: Класика, Възрожденски къщи, Храмове и вери, Капана за вечер, Зелена разходка, Ден с деца; WALKS array above `const route`, each stop links to its place page). Linked from ☰ menu + home tiles; also added missing home tile „⛪ Храмове“. Times are editorial estimates. If a place is renamed, update WALKS names (missing names are silently skipped).
- 18 Dec 12:12 – +3 places: Къща „Ламартин“ (Забележителности; Lonely Planet/Michelin/ancient-history-sites; often closed – stated), Колодрума (Спорт; official site + Wikipedia), Църква „Света Петка“ (Стара) (Храмове; e-tours). 94 places, 48 need photo. Walks updated (Ламартин in Revival route, Света Петка in temples route). No coords yet for any new place.
- 18 Dec 12:20 – +1 place Имарет джамия (Храмове; Wikipedia list 1444–45, Lost in Plovdiv, In Your Pocket; no hours/coords stated). New 7th walk „Римски Филипопол“. 95 places, 49 need photo. NOTE: Konstantin Velichkov house museum is in Pazardzhik, not Plovdiv – do not add.
- 18 Dec 12:05 – OWNER (11:57): "back to me and you" — the other AI is out. Took its photos: +Пеещите фонтани (CC BY 2.0, Sharon Hahn Darlin), +Пловдив Плаза, +Марково тепе мол (PD) merged via batchZZ_overrides. REJECTED „Мол Пловдив“ (promo image with mall logo/watermark, licence claim implausible). Its licence/URL table saved at work/photos_otherai_licences.json (Commons URLs – verify when a browser is available). Deleted its branches photo-updates and photos-18-12 and its .gitignore from GitHub. Photo helpers (mine) to be run in batches again; new photos need Commons file URL in the output JSON. 49 places have a photo, 46 need one.
- 18 Dec 12:10 – +1 place Международен панаир Пловдив (Wikipedia + БТА; approx pin from Wikipedia coords). 96 places. Photo helpers A/B running (work/batchPH4a/b.json).
- 18 Dec 12:15 – Helper B done: +Парк „Рибница“ (PD), +Мол Пловдив (real aerial, CC BY 4.0 Realsteel007; replaces rejected promo image). Skipped (no free Commons photo): Каменица парк, Белите брези, Отдих и култура, ICE PARK, Kamenitza Pool, Куклен театър, ВСИ. Commons URLs in work/batchPH4b.json.
- 18 Dec 12:20 – +Площад „Стефан Стамболов“ (In Your Pocket + БНР). 97 places. Helper A added Колодрума photo (Realsteel007 CC BY 4.0, checked); not yet published.

- 18 Dec 12:08 – Photo helper A finished. Already merged: Имарет (+gallery), Ламартин, Дондукова, Колодрума. SKIP (no free Commons photo): Държавна опера, Параклис „Св. Никола“. UNFINISHED: Св. Петка (Стара) – Commons category "St. Petka Stara church (Plovdiv)", CC BY-SA 4.0 by Gitanes232 (Plovdiv-2020-08-StSvPetka01…14); candidates 09 or 13 (landscape) or 01 (portrait, full view); 06 is a doorway detail (not usable). Wikimedia rate-limits thumbnails (429); one file per browser call.
- 18 Dec 12:15 – Helper D: +7 gallery photos (Природонаучен ×2, Детска железница ×2, Градска галерия, Авиомузей Крумово ×2). No new main photos found for 'need' places.
- 18 Dec 12:18 – Places list: no-photo places now get a gradient + category-emoji card (.th.ph) instead of nothing (owner OK'd; no Google photos).
- 18 Dec 12:25 – +Джамбаз тепе и Таксим тепе (In Your Pocket + Wikipedia), added to the Възрожденски walk. 98 places. No photo/coords yet.
- 18 Dec 12:27 – Helper C photos live: Св. Петка (main), Панаир (main), galleries Алёша, Сурп Кеворк ×2, Константин и Елена, Св. Богородица, Св. Марина, Главната ×2, Ирини, Фонтани, Форум ×2, Синагога, Мильо. Parks/Стамболов still pending.
- 18 Dec 12:30 – +Римски акведукт (IYP + Archaeology in Bulgaria; 99 places). Helper C finished: +Алёша m3, Хисар капия m2. Skipped: parks, Опера, Св. Никола, Стамболов (candidate File:Stefan Stambolov square, Plovdiv, Bulgaria 2.jpg by VladislavNedelev CC BY-SA 3.0 – thumbnail 429, retry). Old galleries not extended for Театър, Одеон, Джумая, Старият град, Капана (gallery key replaces).
- 18 Dec 12:30 – +Народна библиотека „Иван Вазов“ (Wikipedia/Sygic/БТА; 100 places, COORDS approx). OWNER (12:27) says embedding Google Maps is allowed: place pages now have a tap-to-load Google Maps iframe (button .gmb → iframe .gmf, https://www.google.com/maps?q=…&output=embed) under 'Къде'. It shows Google's own place card inside Google's frame; we still NEVER copy Google photos/ratings/review text into our data. Untested live (iframes blocked here; artifact may block it; check on GitHub Pages).
- 18 Dec 12:31 – Places without our own photo now load the Google Maps embed iframe automatically on the place page (with photo: tap button). Real Google photos as main image would need Places Photo API + key + billing; not done.
- 18 Dec 13:00 – +Художествена галерия и музей „Филипополис“ (IYP; 101 places). Rounds resumed by owner ('Continue').
- 18 Dec 13:07 – +Къща-музей „Христо Г. Данов“ (IYP; 102 places); Филипополис gallery + Данов added to the Възрожденски walk.
- 18 Dec 13:09 – Owner: 'наш съвет' chip looked out of place → removed chip; place tip box titled 'Наш съвет'; event tips lost the chip.
- 18 Dec 13:15 – Deep dive: helper E (batch20) +13 food/drink places; partial batches 21/22 (sights, kids/sport/shopping) already merged too (rich fields re-merge on each addplaces run; base d/h/c only on first add). 127 places. Helpers for 21/22 still running.
- 18 Dec 13:25 – +Speed Lounge (owner-requested via Maps link: address/website only from listing; no score), helper F batch22 (11: Драматичен, пазари, Локомотив, Cinema City, Escape Zone, Mental Gap, Capella Play, Недкович, Kino Arena, Гара), batch21 (sights) partial. 138 places. Still-running: batch21 helper. Skipped by helper F: Aqualand (closed), Zoo (closed 2008), etc.
- 18 Dec 13:20 – Helper batch21 finished (14 sights/museums, e.g. Източна порта, Улица на занаятите, Св. Димитър, Георгиади, Клианти, Баня Старинна, Скобелев). Only Георгиади has like/meh/score.
- 18 Dec 13:25 – OWNER: 'just search, find and add; Google Maps search is fine; places with >10 Google reviews even without web presence; expand slowly'. Method: cloud browser → google.com/maps/search/<query>?hl=bg ; read name/category/address/review COUNT from result list only (never copy rating/review text/photos); add as minimal factual page (batch24: 7 Kapana bars: The Trap, KOLAD, Opu Bar, Но сенс клуб, Железарията, ANYWAY, СандъкЪ). No score, no review summary. 147 places. Next queries: кафе/ресторант/бар Тракия, Център, Остров; бръснари не; парк, фитнес, детски кът…
- 18 Dec 13:30 – OWNER OK: show the Google rating as an ATTRIBUTED, DATED, UNALTERED figure (field g:{r,n,d} in PX via batchZZ_overrides; place page line 'Google Карти: 4,8 ★ от 118 отзива (данни към 18.12.2026; отделна от нашата оценка)') for Speed Lounge + 7 Kapana bars. Still NOT copying/paraphrasing Google review text; our own 'score' stays non-Google. Dates go stale — refresh or remove g after ~30 days. Owner may get a Places API key later (don't paste keys in chat).
- 18 Dec 13:33 – OWNER: Google rating shown like the other scores (no separate line, no 'отделна…'). Implemented as score=Google×2 (unaltered conversion), scoreSrc ['Google Карти'], same caps (few <30 reviews → asterisk, cap 9.0; else max 9.4). Applies to Speed Lounge + 7 Kapana bars. Review TEXT still not copied.

- 18 Dec 13:36 – OWNER STOPPED. HALF-DONE SWITCH TO GOOGLE 1–5 SCORES: local plovdiv/index.html already renders p.gr/p.gn (⭐ 4,8/5, 'оценка в Google Карти', asterisk <30 reviews, no /10, no caps; map shows /5) but has NO gr data yet → DO NOT publish/gitsync it as is (all scores would disappear). Live artifact + GitHub (commit 524f47c) still have the old scores (and the 8 Google-based ones at ×2). To finish: helpers read Google rating+count per work/GR_BRIEF.md (inputs work/gr_in_0..3.json, outputs work/gr_out_N.json; only gr_out_2.json has 11 results so far — others stopped before saving), then python3 tools/mergegr.py (writes work/batchZZ_gr.json + mergepx), spot-check, syntax-check, publish, gitsync. Monkey House is permanently closed on Google (consider closed:true). Remove-to-revert: git checkout the previous index.html from the clone.

- 18 Dec 17:50 – DONE: switched the whole site to Google 1–5 ratings (⭐ 4,8/5, 'оценка в Google Карти', count, asterisk <30 reviews). 132 of 147 places rated (work/gr_out_*.json → tools/mergegr.py → work/batchZZ_gr.json; excluded matches: ВСИ, Старият Пловдив; manual entries in gr_out_manual.json). No /10 anywhere; old Tripadvisor scores no longer shown. Closed on Google (verified Kino Arena & Баня Старинна in the browser): Maramao, Monkey House, Kino Arena, Баня Старинна → closed:true (hidden from list/map/top; place page shows ⛔). Temporarily closed (tclosed → ⚠️ notice): Memory Wine & Dine, Пълдин, Детска железница, Музей на авиацията Крумово. Places with no rating (15): neighbourhoods/streets/unmatched (Капана, Старият град, Главната улица, Стамболов, Multi Culti, Моле, Магазинчетата в Капана, Джамбаз+Таксим, Св. Петка Стара, Св. Богородица (maybe Успение Богородично 4.8/653), …). Ratings go stale → refresh by re-running GR_BRIEF helpers; review text never copied.

- 18 Dec 17:55 – Places page: sort (препоръчани, оценка, популярност=брой Google отзиви, цена ↑/↓, снимка, име А→Я/Я→А) + filters (цена, мин. оценка, популярност), counter, reset button. Цена: от p.price, иначе по категория (парк/храм безплатно, музей €, ресторант/бар €€; другите без данни) — ориентировъчно; може да се задава с p.money (0–3) в batchZZ_overrides.

- 18 Dec 18:05 – OWNER asked for a full check. Results: all 20 sections + 206 detail pages render with no JS errors; events/news current. FIXES: „Старият Пловдив“ (restaurant, Капана) is permanently closed on Google → closed:true, wrong photo (Atanas Krastev house) removed (I had wrongly excluded it as the museum complex). Coordinates from Google Maps (helpers, work/co_out_*.json, conf high/medium) → 71 places added to the map, 43 approx pins made exact; 139 coords; still missing: Mental Gap, Snack Specialty Coffee (Google match was a different branch), Св. Петка Стара (unclear match), Филипопол, Dwell, Адата, ICE PARK, Марково тепе мол, Kamenitza Pool & Gym, ВСИ (helpers stopped by owner). Neighbourhoods normalised to 11 districts via 'h' overrides (Dealicious→Южен, Cinema City→Западен, Лаута→Тракия, Гребна база→Западен per Google). Св. Богородица = cathedral „Успение Богородично“ (same coords) → 4.8/653. Old Tripadvisor score fields stripped from PX in mergepx; source label „оценка от Tripadvisor“→„мнения от Tripadvisor“. Food price level uses median menu price (Le Petit Paris now €€); money overrides Escape Zone €€, Малката базилика €. Closed places excluded from walks, same-area list and category counts; walk stops show ⚠️ if temporarily closed. Other AI's 16 photo licences VERIFIED on Commons (all free, all match).

- 18 Dec 18:10 – Events page: strip of 10 clickable day squares (днес, утре, weekday, date, count) above search; tap = events of that day, tap again = back; syncs with calendar and category filter (#evDays, drawDays).

- 18 Dec 21:45 – Coords for 8 more places (Филипопол, Dwell, Адата~, ICE PARK~, Марково тепе мол, Kamenitza Pool & Gym, Св. Петка Стара~, ВСИ). Still no pin: Mental Gap (no Google venue), Snack Specialty Coffee (no central branch on Google).

- 18 Dec 21:50 – OWNER re-enabled scheduled rounds (21:36; trigger 'Plovdiv site round', every ~3 min via send_later). News added: Рибница park tree reassessment (podtepeto). Ideas queue: Марица forum 18 Dec outcome, free Синя зона по празниците (plovdiv.bg), онколекарства case follow-up (neutral, no names), refresh events; photos for no-photo places; Mental Gap / Snack coords; check live map.

- 18 Dec 21:55 – Live GitHub site checked in cloud browser: map (Leaflet, markers, best-nearby list), filters/sort all work. FIX: friendly tags 🍷 Вино / ☀️ Тераса were wrongly on parks, museums, playgrounds ('винаги', 'на открито' matched) → word-boundary wine regex and only for Ресторанти/Кафенета. Not yet verified live: Google Maps embed on a no-photo place page.

- 18 Dec 22:00 – OWNER REQUEST: parking layer on the map (blue tint = paid Синя зона; green = free; click map for parking suggestions). BIG PROJECT — plan in work/PARKING_PLAN.md (honesty rules: only draw sourced zones; 'free street' can't be claimed, green = free public lots from OSM + note that outside blue list isn't paid). Helper a91743d79e28e0471 gathering the official Приложение №1 list (work/parking_blue_list.json) and OSM lots (work/parking_lots.json). Next: geometry via Overpass, Leaflet layer + click handler + place-page block + legend.

## 18 Dec 22:10 – Паркинг: код готов, данни чакат
- Кодът на слоя „🅿️ Паркиране“ е в index.html (бутон скрит, докато PARK е празен). Списъкът със сини улици е в work/parking_blue_list.json (120 записа, източници: Решения 350/2020, 313/2022, 87/2023).
- Липсва геометрията: Nominatim (в облачния браузър) връща грешка 629, Overpass – connection reset. Опитвай пак по-късно; после `python3 tools/mergepark.py`.
- Цена/макс. престой НЕ са потвърдени от официален текст – не се показват.

## 18 Dec 22:35 – Паркинг слой публикуван (бета)
- Бутон „🅿️ Паркиране“ на картата: сини улици (91 от ~118 съвпаднали в OSM), 101 паркинга от OSM (зелено = безплатен, синьо = платен), клик по картата → най-близки паркинги и дали точката е на синя улица, блок „Къде да паркирам“ на страниците на местата.
- Липсват улици: Антим I, Гроздов пазар, Д-р Вълкович, Любен Каравелов, Петко Ю. Тодоров, Цар Иван Асен, Драган Манчов, Хан Пресиян, Антон Безеншек (+ част от batch 0 още се добавя). Преслав и бул. Свобода са целите улици (partial). Липсват OSM възли/релации с такса.
- Цена/макс. престой не се показват (няма официален източник). Допълване: нови geo_out_*.json → `python3 tools/mergepark.py`.

## 18 Dec 22:40 – ИСПРАВЕНО: страниците на местата не се отваряха (parkBlock ползваше box, което е локално) – box е вече вътре във функцията.

## 18 Dec 22:45 – Паркинг блокът на страниците се показва само ако има синя улица/паркинг до 1,2 км (преди показваше „~10 км“ за Крумово).

## 18 Dec 22:50 – Паркинг: 99 сини улици (от ~118) + 101 паркинга; helper за останалите 19 улици (geo_in_2).

## 18 Dec 22:58 – Паркинг: 113 сини улици на картата; липсват само Гроздов пазар (OSM има само точка), Понеделник пазар II, Цар Иван Асен, Хан Пресиян, Антон Безеншек. Драган Манчов съвпадна като „Драган Манчев“ (правописен вариант). Цар Борис III и Св. Св. Кирил и Методи са partial/приблизителни.

## 18 Dec 23:00 – Карта: клик върху „Най-добри наблизо“ първо показва пина (приближава, отваря балона, скролва до картата); подробностите се зареждат отдолу и се виждат при скрол.

## 18 Dec 23:02 – Проверка на живо: пин-първо работи, паркинг слоят се показва. Легенда: цветни P вместо синьото 🅿️ за „зелено“.

## 18 Dec 23:10 – Карта: по-ниска (52vh), на телефон мърдането е с два пръста (с един скролва страницата) + подсказка и бутон „⬇️ Най-добрите места наоколо“; бутонът „Затвори“ е плътен и лепкав; чиповете с тагове не се чупят (nowrap) и банерът за места без снимка работи и в подробностите под картата (стиловете на #reader важат и за #mapDet).

## 18 Dec 23:08 – Върнато: картата пак се мести с един пръст (по желание на собственика). Остават по-ниската карта и бутонът „⬇️ Предложени места наоколо“ под нея.

## 18 Dec 23:14 – „📍 Къде съм“ скролва страницата до реда с категориите („Всички“), така че картата е веднага под него.

## 18 Dec 23:18 – „Къде съм“: скролът се смята ръчно (под хедъра, без двойно отместване) и се повтаря след намиране на местоположението, за да остане „Всички“ точно под хедъра.

## 18 Dec 23:44 – Махнат бутонът „⬇️ Предложени места наоколо“ под картата (по желание на собственика).
