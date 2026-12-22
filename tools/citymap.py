"""Целият Пловдив: прави data/city.js от OpenStreetMap (ODbL) и Overture Maps (CDLA-Permissive-2.0).
  python3 tools/citymap.py <папка с изтеглени данни> [--fetch]
--fetch тегли наново (OSM от публичен Overpass сървър, Overture с `pip install overturemaps`). Обновявай веднъж на 1–2 месеца.
Правила: само в границите на 6-те района; нашите PLACES имат предимство; без име/адрес/часове → празно, нищо не се допълва наум."""
import json, re, sys, os, math, time, subprocess, collections, difflib
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); W = sys.argv[1]; os.makedirs(W, exist_ok=True)
BB = "(42.09,24.66,42.20,24.83)"; OP = "https://maps.mail.ru/osm/tools/overpass/api/interpreter"
Q = {"p2": 'nwr["shop"]' + BB + ";",
 "am1": 'nwr["amenity"~"^(restaurant|cafe|bar|pub|fast_food|ice_cream|food_court|nightclub|pharmacy|clinic|doctors|dentist|hospital|veterinary)$"]' + BB + ";",
 "am2": 'nwr["amenity"~"^(school|kindergarten|university|college|language_school|music_school|driving_school|library|theatre|cinema|arts_centre|community_centre|place_of_worship|townhall|police|fire_station|post_office|courthouse|marketplace|bank|childcare|events_venue|studio|social_facility)$"]' + BB + ";",
 "am3": 'nwr["amenity"~"^(atm|toilets|drinking_water|fuel|charging_station|parking|bicycle_rental|taxi|car_wash|car_rental|parcel_locker|bureau_de_change|fountain|vehicle_inspection|bus_station)$"]' + BB + ";",
 "other": "".join(f'nwr["{k}"]{BB};' for k in ("tourism", "historic", "healthcare", "craft", "office")),
 "leisure": 'nwr["leisure"]["leisure"!~"swimming_pool|garden|outdoor_seating|picnic_table"]' + BB + ";", "stops": 'node["highway"="bus_stop"]' + BB + ";",
 "rayon": 'rel["boundary"="administrative"]["admin_level"="6"]' + BB + ";"}
if "--fetch" in sys.argv:
    for k, q in Q.items():
        for _ in range(4):
            subprocess.run(["curl", "-sS", "-m", "200", "-A", "plovdiv-dnes city guide (github stu1901321033)", "--data-urlencode", f"data=[out:json][timeout:150];({q});out {'geom' if k == 'rayon' else 'center tags'};", "-o", f"{W}/{k}.json", OP])
            try: json.load(open(f"{W}/{k}.json")); break
            except Exception: time.sleep(15)
        time.sleep(5)
    subprocess.run(["overturemaps", "download", "--bbox=24.66,42.09,24.83,42.20", "-f", "geojson", "--type=place", "-o", f"{W}/ov_place.geojson"])
# вид: (група, етикет, емоджи)
T = {}
def t(g, *a):
    for k, l, e in a: T[k] = (g, l, e)
t("eat", ("restaurant","Ресторант","🍽️"),("fast_food","Бързо хранене","🍔"),("pizza","Пицария","🍕"),("food_court","Кът за хранене","🍽️"))
t("cafe", ("cafe","Кафене","☕"),("bar","Бар","🍸"),("pub","Бирария","🍺"),("club","Клуб","🎶"),("ice_cream","Сладолед","🍦"),("pastry","Сладкарница","🍰"))
t("food", ("supermarket","Супермаркет","🛒"),("convenience","Хранителен магазин","🥫"),("bakery","Пекарна","🥐"),("greengrocer","Плодове и зеленчуци","🍎"),("butcher","Месарница","🥩"),("alcohol","Напитки и вино","🍷"),("marketplace","Пазар","🧺"),("deli","Деликатеси и ядки","🧀"),("fish","Риба","🐟"),("healthfood","Здравословни храни","🌿"))
t("shop", ("clothes","Дрехи","👗"),("shoes","Обувки","👟"),("furniture","Мебели","🛋️"),("hardware","Железария и ремонт","🔩"),("electronics","Техника","📱"),("optician","Оптика","👓"),("jewelry","Бижута и часовници","💍"),("books","Книжарница","📚"),("gift","Подаръци и цветя","🎁"),("cosmetics","Дрогерия и козметика","🧴"),("pet","Зоомагазин","🐾"),("sports","Спортни стоки","⚽"),("bicycle","Велосипеди","🚲"),("toys","Детски стоки","🧸"),("home","За дома","🏠"),("mall","Търговски център","🏬"),("shop","Магазин","🛍️"))
t("health", ("pharmacy","Аптека","💊"),("dentist","Зъболекар","🦷"),("doctor","Лекарски кабинет","🩺"),("clinic","Медицински център","🏥"),("hospital","Болница","🏥"),("lab","Лаборатория","🧪"),("vet","Ветеринар","🐕"),("rehab","Рехабилитация","🦵"),("medsupply","Медицински изделия","🩹"))
t("beauty", ("hair","Фризьор","💇"),("beauty","Салон за красота","💅"),("spa","Спа и масаж","💆"),("tattoo","Татуировки","🖋️"))
t("sport", ("playground","Детска площадка","🛝"),("pitch","Спортно игрище","⚽"),("fitness","Фитнес","🏋️"),("fitness_station","Уреди на открито","💪"),("sports_centre","Спортен център","🏟️"),("dance","Танци и йога","💃"),("park","Парк или градинка","🌳"),("dog_park","Площадка за кучета","🐕"),("fun","Забавления","🎯"),("pool","Басейн","🏊"))
t("edu", ("school","Училище","🏫"),("kindergarten","Детска градина","🧒"),("university","Висше училище","🎓"),("courses","Курсове и уроци","✏️"),("driving_school","Автошкола","🚘"),("library","Библиотека или читалище","📖"))
t("culture", ("museum","Музей","🖼️"),("gallery","Галерия","🎨"),("artwork","Скулптура или стенопис","🗿"),("monument","Паметник","🪖"),("archaeology","Антична находка","🏺"),("house","Стара къща","🏡"),("viewpoint","Гледка","🌅"),("theatre","Сцена или театър","🎭"),("cinema","Кино","🎬"),("worship","Храм","⛪"),("attraction","Забележителност","🏛️"),("fountain","Фонтан","⛲"))
t("money", ("atm","Банкомат","🏧"),("bank","Банка","🏦"),("post","Поща и куриер","📮"),("locker","Автомат за пратки","📦"),("exchange","Обмен на валута","💱"))
t("stop", ("bus_stop","Автобусна спирка","🚏"),("bus_station","Автогара","🚌"),("train","ЖП гара","🚆"),("taxi","Стоянка за таксита","🚕"))
t("car", ("fuel","Бензиностанция","⛽"),("charging","Зареждане за електромобили","🔌"),("car_wash","Автомивка","🚿"),("car_repair","Автосервиз","🔧"),("tyres","Гуми","🛞"),("car_parts","Авточасти","⚙️"),("car_dealer","Автокъща","🚗"),("car_rental","Коли под наем","🔑"),("inspection","Технически преглед","📋"))
t("service", ("tailor","Шивач","🧵"),("dry_cleaning","Химическо чистене и пералня","🧺"),("locksmith","Ключар","🗝️"),("repair","Ремонт на техника","🛠️"),("copyshop","Копирни и печатни услуги","🖨️"),("travel","Туристическа агенция","🧳"),("photo","Фото","📷"),("insurance","Застраховане","🛡️"),("estate","Имоти","🏘️"),("notary","Нотариус или адвокат","⚖️"),("grooming","Груминг","🐩"),("shoemaker","Обущар","👞"),("telecom","Мобилен оператор","📶"),("events","Събития и зали","🎉"))
t("hotel", ("hotel","Хотел","🏨"),("hostel","Хостел","🛏️"),("guest_house","Къща за гости","🏠"))
t("public", ("toilets","Тоалетна","🚻"),("water","Чешма с питейна вода","🚰"),("info","Туристическа информация","ℹ️"),("townhall","Община и администрация","🏛️"),("police","Полиция","👮"),("fire","Пожарна","🚒"),("court","Съд","⚖️"),("social","Социални услуги","🤝"),("consulate","Консулство","🏳️"))
G = [("eat","🍽️","Хапване"),("cafe","☕","Кафенета и барове"),("view","🌅","Гледки и паркове"),("culture","🏛️","Култура и история"),("fun","🛝","Деца и забавления"),("market","🧺","Пазари и молове"),("hotel","🏨","Нощувка"),("need","💊","Нужното")]
# САМО това, за което човек би излязъл или което му трябва в града (правило на собственика, 22.12.2026). Без салони, сервизи, офиси, зъболекари, дребни магазини, спирки, автомати.
KEEP = {"eat":"restaurant pizza fast_food","cafe":"cafe bar pub club ice_cream pastry","view":"viewpoint park","culture":"museum gallery theatre cinema archaeology house monument worship attraction fountain artwork","fun":"playground fun pool sports_centre dog_park","market":"marketplace mall","hotel":"hotel hostel guest_house","need":"pharmacy hospital toilets water info bus_station"}
for k in list(T):
    g = next((g for g, v in KEEP.items() if k in v.split()), None)
    if g: T[k] = (g,) + T[k][1:]
    else: del T[k]
ONAME = {"viewpoint","playground","dog_park","toilets","water"} # може без име
SHOP = {"clothes":"clothes","fashion_accessories":"clothes","bag":"clothes","leather":"clothes","second_hand":"clothes","accessories":"clothes","charity":"clothes","shoes":"shoes","convenience":"convenience","grocery":"convenience","food":"convenience","general":"convenience","supermarket":"supermarket","hairdresser":"hair","beauty":"beauty","massage":"spa","tattoo":"tattoo","car_repair":"car_repair","car_parts":"car_parts","tyres":"tyres","car":"car_dealer","motorcycle":"car_dealer","greengrocer":"greengrocer","alcohol":"alcohol","wine":"alcohol","beverages":"alcohol","bakery":"bakery","pastry":"pastry","confectionery":"pastry","furniture":"furniture","bed":"furniture","kitchen":"furniture","florist":"gift","gift":"gift","souvenir":"gift","hardware":"hardware","paint":"hardware","doityourself":"hardware","trade":"hardware","hvac":"hardware","doors":"hardware","flooring":"hardware","window_blind":"home","curtain":"home","carpet":"home","houseware":"home","interior_decoration":"home","lighting":"home","household_linen":"home","bathroom_furnishing":"home","fabric":"home","sewing":"home","variety_store":"home","pet":"pet","pet_grooming":"grooming","optician":"optician","electronics":"electronics","computer":"electronics","mobile_phone":"electronics","mobile_phone_accessories":"electronics","appliance":"electronics","hifi":"electronics","telecommunication":"telecom","jewelry":"jewelry","watches":"jewelry","books":"books","stationery":"books","copyshop":"copyshop","chemist":"cosmetics","cosmetics":"cosmetics","perfumery":"cosmetics","butcher":"butcher","seafood":"fish","deli":"deli","dairy":"deli","cheese":"deli","spices":"deli","health_food":"healthfood","nutrition_supplements":"healthfood","supplements":"healthfood","herbalist":"healthfood","bicycle":"bicycle","sports":"sports","fishing":"sports","medical_supply":"medsupply","hearing_aids":"medsupply","travel_agency":"travel","tailor":"tailor","mall":"mall","toys":"toys","baby_goods":"toys","dry_cleaning":"dry_cleaning","laundry":"dry_cleaning","photo":"photo","locksmith":"locksmith","art":"gift","craft":"gift","antiques":"gift","music":"shop","agrarian":"shop","farm":"food"}
SHOP["farm"] = "deli"
AM = {"restaurant":"restaurant","cafe":"cafe","bar":"bar","pub":"pub","fast_food":"fast_food","ice_cream":"ice_cream","food_court":"food_court","nightclub":"club","pharmacy":"pharmacy","clinic":"clinic","doctors":"doctor","dentist":"dentist","hospital":"hospital","veterinary":"vet","school":"school","kindergarten":"kindergarten","childcare":"kindergarten","university":"university","college":"university","language_school":"courses","music_school":"courses","driving_school":"driving_school","library":"library","community_centre":"library","theatre":"theatre","arts_centre":"theatre","cinema":"cinema","place_of_worship":"worship","townhall":"townhall","police":"police","fire_station":"fire","post_office":"post","courthouse":"court","marketplace":"marketplace","bank":"bank","events_venue":"events","social_facility":"social","atm":"atm","toilets":"toilets","drinking_water":"water","fuel":"fuel","charging_station":"charging","taxi":"taxi","car_wash":"car_wash","car_rental":"car_rental","parcel_locker":"locker","bureau_de_change":"exchange","fountain":"fountain","vehicle_inspection":"inspection","bus_station":"bus_station"}
TO = {"hotel":"hotel","motel":"hotel","hostel":"hostel","guest_house":"guest_house","museum":"museum","gallery":"gallery","artwork":"artwork","viewpoint":"viewpoint","attraction":"attraction","zoo":"attraction"}
HI = {"archaeological_site":"archaeology","ruins":"archaeology","citywalls":"archaeology","city_gate":"archaeology","tomb":"archaeology","memorial":"monument","monument":"monument","house":"house","building":"house"}
HC = {"pharmacy":"pharmacy","dentist":"dentist","doctor":"doctor","clinic":"clinic","hospital":"hospital","laboratory":"lab","rehabilitation":"rehab","physiotherapist":"rehab"}
CR = {"key_cutter":"locksmith","locksmith":"locksmith","electronics_repair":"repair","photographer":"photo","watchmaker":"jewelry","clockmaker":"jewelry","jeweller":"jewelry","shoemaker":"shoemaker","dressmaker":"tailor","printer":"copyshop"}
OF = {"insurance":"insurance","estate_agent":"estate","lawyer":"notary","notary":"notary","government":"townhall","diplomatic":"consulate"}
LE = {"pitch":"pitch","playground":"playground","park":"park","fitness_station":"fitness_station","dog_park":"dog_park","sports_centre":"sports_centre","sports_hall":"sports_centre","stadium":"sports_centre","arena":"sports_centre","horse_riding":"sports_centre","fitness_centre":"fitness","dance":"dance","escape_game":"fun","water_park":"pool","indoor_play":"fun","bowling_alley":"fun","miniature_golf":"fun"}
def osmtype(g):
    for k, m in (("shop", SHOP), ("amenity", AM), ("healthcare", HC), ("tourism", TO), ("historic", HI), ("craft", CR), ("office", OF), ("leisure", LE)):
        if g.get(k) in m and m[g[k]] in T: return "pizza" if m is AM and g[k] in ("restaurant", "fast_food") and "pizza" in g.get("cuisine", "") else m[g[k]]
    if g.get("tourism") == "information" and g.get("information") == "office": return "info"
OV = [("pizza","pizza"),("fast_food|burger|doner|sandwich|diner|soup_rest","fast_food"),("coffee_shop|cafe|tea_room|bubble_tea","cafe"),("dance_club|music_venue|nightclub","club"),("(^|_)bar($|_)|lounge|hookah","bar"),("^pub$|beer_garden|brewery","pub"),("restaurant|breakfast|pancake|bistro|steakhouse","restaurant"),("ice_cream","ice_cream"),("dessert|chocolat|candy|cupcake|patisserie","pastry"),("bakery","bakery"),("supermarket|grocery_store","supermarket"),("convenience","convenience"),("butcher","butcher"),("liquor|wine_shop","alcohol"),("farmers_market","marketplace"),("health_food","healthfood"),("childrens_cloth|toy_store|baby","toys"),("cloth|fashion|lingerie|boutique|sportswear","clothes"),("shoe_store","shoes"),("furniture|mattress","furniture"),("building_supply|hardware_store|home_improve|lumber","hardware"),("mobile_phone_store|electronics_store|computer_store|appliance","electronics"),("eyewear|optometr","optician"),("jewelry_store|watch_store","jewelry"),("bookstore|office_supply","books"),("flowers|gift|florist","gift"),("beauty_supply|cosmetics_and","cosmetics"),("^pet_store|aquatic_pet","pet"),("pet_groom","grooming"),("sporting_goods","sports"),("bike_store|bicycle_shop","bicycle"),("home_goods|lighting_store|linen|rugs|kitchen_supp","home"),("shopping_mall","mall"),("musical_instr|arts_crafts|hobby_shop","shop"),("pharmacy|drugstore","pharmacy"),("dental|dentist|orthodon|cosmetic_dent","dentist"),("veterinar","vet"),("physical_therapy|rehabil","rehab"),("laborator|diagnostic","lab"),("dermatolog|doctors_office|pediatric|cardiolog|ophthalmolog|gynec|internal_med","doctor"),("outpatient|medical_center|health_care$","clinic"),("medical_supply","medsupply"),("hair_salon|barber","hair"),("beauty_salon|nail_salon|skin_care|laser_hair|tanning|makeup","beauty"),("^spa$|massage|day_spa","spa"),("tattoo","tattoo"),("^gym$|fitness","fitness"),("yoga|pilates|dance_studio|dance_school","dance"),("martial|tennis_court|sports_and_rec|swim","sports_centre"),("escape_room|bowling|amusement|arcade|pool_billiards|paintball","fun"),("water_park","pool"),("language_school|music_school|tutoring|art_school|cooking_school","courses"),("driving_school","driving_school"),("day_care_preschool|preschool|kindergarten","kindergarten"),("art_gallery","gallery"),("movie_theater|cinema","cinema"),("package_locker","locker"),("post_office|shipping_or","post"),("^atm$","atm"),("^bank$|credit_union","bank"),("gas_station","fuel"),("ev_charging","charging"),("car_wash|auto_detail","car_wash"),("tire_dealer","tyres"),("automotive_repair|auto_body|oil_change|brake_|automotive_service|motorcycle_repair","car_repair"),("auto_parts","car_parts"),("auto_dealer|used_car|motorcycle_dealer","car_dealer"),("car_rental","car_rental"),("dry_clean|laundr","dry_cleaning"),("locksmith","locksmith"),("computer_repair|phone_repair|electronics_repair","repair"),("printing_service|copy","copyshop"),("travel_service|travel_agen|tour_op","travel"),("photograph","photo"),("insurance_agency","insurance"),("telecommunications_service","telecom"),("event_planning|wedding_plan|venue","events"),("sewing|tailor","tailor"),("^hotel$|resort|motel","hotel"),("hostel","hostel"),("bed_and_break","guest_house")]
OV = [(re.compile(a), b) for a, b in OV]; OV = [(a, b if b in T else None) for a, b in OV]
TR = dict(zip("абвгдежзийклмнопрстуфхъью", "a b v g d e zh z i y k l m n o p r s t u f h a y yu".split())); TR.update({"ц":"ts","ч":"ch","ш":"sh","щ":"sht","я":"ya"})
STOP = set("plovdiv the and restaurant restorant bar cafe kafe magazin salon studio hotel apteka dr ood eood pitsariya pizza pizzeria klub club shop store center tsentar za na i ot gr sv bg".split())
def norm(n): return re.sub(r"[^a-z0-9 ]", " ", "".join(TR.get(c, c) for c in n.lower())).replace("ck", "k").replace("ph", "f").replace("w", "v").replace("ia", "iya").split()
def key(n): a = norm(n); b = [x for x in a if x not in STOP]; return "".join(b or a)
def same(a, b): return a == b or (min(len(a), len(b)) >= 4 and (a in b or b in a)) or difflib.SequenceMatcher(None, a, b).ratio() > .8
def dist(a, b): return math.hypot((a[0]-b[0])*111320, (a[1]-b[1])*82500)
def phone(p):
    p = re.split(r"[;,/]", p or "")[0]; d = re.sub(r"\D", "", p); d = re.sub(r"^(00)?359", "0", d) if len(d) > 9 else d; d = re.sub(r"^00+", "0", d)
    if not d.startswith("0") or not 8 <= len(d) <= 10: return ""
    return f"{d[:4]} {d[4:7]} {d[7:]}".strip() if d[:2] in ("08", "09") and len(d) == 10 else f"{d[:3]} {d[3:6]} {d[6:]}".strip()
DD = dict(Mo="Пн", Tu="Вт", We="Ср", Th="Чт", Fr="Пт", Sa="Сб", Su="Нд", PH="празници")
def hours(h):
    if not h: return ""
    if h.strip() == "24/7": return "Денонощно"
    h = re.sub(r"\b(Mo|Tu|We|Th|Fr|Sa|Su|PH)\b", lambda m: DD[m[1]], h).replace(" off", " почивен").replace("closed", "затворено"); h = re.sub(r"\b0(\d:)", r"\1", h); h = re.sub(r"\s*-\s*", "–", h); h = re.sub(r"\s*;\s*", "; ", h)
    return "" if re.search(r"[A-Za-z\"]", h) or len(h) > 90 else h
def web(u):
    u = (u or "").strip().split(";")[0]
    if not u or re.search(r"[\s<>\"']", u): return ""
    if not re.match(r"https?://", u): u = "https://" + u
    if re.search(r"internazionale|memorybg\.net|marmalad\.bg|gustobg", u.lower()): return "" # изтекли или чужди домейни
    return u.split("?")[0] if len(u) < 110 else ""
# граници на районите
ray = []
for r in json.load(open(f"{W}/rayon.json"))["elements"]:
    segs = [[(p["lat"], p["lon"]) for p in m["geometry"]] for m in r["members"] if m["type"] == "way" and m.get("role") != "inner"]
    ray.append((r["tags"]["name"].replace("Район ", ""), [(a, b) for s in segs for a, b in zip(s, s[1:])]))
def rayon(la, lo):
    for i, (_, S) in enumerate(ray):
        if sum((a[0] > la) != (b[0] > la) and lo < (b[1]-a[1])*(la-a[0])/(b[0]-a[0]) + a[1] for a, b in S) % 2: return i
    return -1
S = open(f"{R}/index.html", encoding="utf8").read(); CO = json.loads(re.search(r"const COORDS = (\{.*?\});", S)[1]); ours = [(key(n), v[:2]) for n, v in CO.items()]
BAD = re.compile(r"car wash|автомивк|електромобил|estate|имоти|coworking|нейлз|nails|дентал|dental|ltd\b|eоod\b|еоод|ремонт|курсове|академия по|зоопарк|автогара север|детска железница|д-р |хирург|drogerie", re.I)
grid = collections.defaultdict(list); out = []; stat = collections.Counter()
def near(la, lo, r=1): a, b = int(la*900), int(lo*670); return [x for i in range(-r, r+1) for j in range(-r, r+1) for x in grid[a+i, b+j]]
def add(n, ty, la, lo, ad, ph, wb, hr, src):
    rr = rayon(la, lo)
    if BAD.search(n or ""): return
    if rr < 0: stat["извън"] += 1; return
    n = re.sub(r"\s+", " ", n or "").strip(); n = n.replace('"', "") if n.count('"') > 2 else n; n = re.sub(r'"([^"]*)"', r"„\1“", n).replace("\"", ""); n = n[1:-1].strip() if n.startswith("„") and n.endswith("“") and n.count("„") == 1 else n
    if not n and ty not in ONAME: stat["без име"] += 1; return
    k = key(n) if n else ""
    if k and any(same(k, a) and dist(b, (la, lo)) < 90 for a, b in ours): stat["има го при нас"] += 1; return
    for x in near(la, lo):
        d = dist((x["la"], x["lo"]), (la, lo)); sg = T[x["t"]][0] == T[ty][0]
        if (ty == x["t"] == "bus_stop" and d < 8) or (ty == x["t"] and not n and d < 12) or (k and x["k"] and ((d < 110 and same(k, x["k"]) and ty != "bus_stop" and (sg or k == x["k"])) or (sg and d < 160 and ph and ph == x["ph"]))) or (src == "ov" and ty == x["t"] and d < 45 and not x["n"]):
            stat["слети"] += 1
            for f, v in (("n", n), ("ad", ad), ("ph", ph), ("wb", wb), ("hr", hr)): x[f] = x[f] or v
            return
    if n == T[ty][1]: n = ""
    x = dict(n=n, k=k, t=ty, la=la, lo=lo, r=rr, ad=ad, ph=ph, wb=wb, hr=hr, src=src); out.append(x); grid[int(la*900), int(lo*670)].append(x)
for f in ("am1", "am2", "p2", "other", "leisure", "am3"):
    for e in json.load(open(f"{W}/{f}.json"))["elements"]:
        g = e.get("tags", {}); ty = osmtype(g)
        if not ty or any(k.startswith(("disused", "abandoned", "was:")) for k in g) or g.get("access") in ("private", "no"): continue
        c = e.get("center", e); st = g.get("addr:street", ""); ad = (st + " " + g.get("addr:housenumber", "")).strip() if st else ""
        add(g.get("name:bg") or g.get("name") or g.get("brand:bg") or g.get("brand") or g.get("operator") if ty not in ("toilets", "water", "pitch") else g.get("name:bg") or g.get("name"), ty, c["lat"], c["lon"], ad, phone(g.get("phone") or g.get("contact:phone") or g.get("contact:mobile")), web(g.get("website") or g.get("contact:website")), hours(g.get("opening_hours")), "osm")
ov = json.load(open(f"{W}/ov_place.geojson"))["features"]; rd = lambda f: tuple(round(v, 5) for v in f["geometry"]["coordinates"])
stack = collections.Counter(map(rd, ov))
for f in sorted(ov, key=lambda f: -f["properties"]["confidence"]):
    p = f["properties"]; ty0 = (p.get("taxonomy") or {}).get("primary") or ""
    if p["confidence"] < .88 or stack[rd(f)] > 3 or p.get("operating_status") == "permanently_closed": continue
    ty = next((b for a, b in OV if a.search(ty0)), None)
    if not ty or ty in ("hospital", "sports_centre", "museum", "toilets"): continue
    n = p["names"]["primary"]; a = ((p.get("addresses") or [{}])[0].get("freeform") or "").strip(); a = "" if len(a) > 70 else re.sub(r",?\s*(\d{4}\s*)?(Пловдив|Plovdiv)\b.*$", "", a)
    if not a and not p.get("phones"): continue
    if len(n) > 60 or BAD.search(n) or re.search(r"[؀-ۿ一-鿿]|\bкв\.? ?м|обяви|продава", n, re.I): continue
    lo, la = f["geometry"]["coordinates"]; add(n, ty, la, lo, a, phone((p.get("phones") or [""])[0]), web((p.get("websites") or [""])[0]), "", "ov")
# безименните гледки се наричат по най-близкото тепе или място от нашите
HILL = [("Небет тепе","Небет тепе"),("Сахат тепе и Часовниковата кула","Сахат тепе"),("Паметникът „Альоша“","Бунарджика"),("Младежки хълм","Младежки хълм"),("Античен театър","Античния театър"),("Гребна база","Гребната база")]
for x in out:
    if x["t"] == "viewpoint" and not x["n"]:
        d, h = min((dist((x["la"], x["lo"]), CO[a][:2]), b) for a, b in HILL if a in CO)
        if d < 450: x["n"] = f"Гледка при {h}"
gi = {g[0]: i for i, g in enumerate(G)}; used = [k for k in T if any(x["t"] == k for x in out)]; ti = {k: i for i, k in enumerate(used)}
rows = []
for x in sorted(out, key=lambda x: (ti[x["t"]], x["n"])):
    r = [x["n"], ti[x["t"]], round(x["la"], 5), round(x["lo"], 5), x["r"], x["ad"], x["ph"], x["wb"], x["hr"]]
    while r[-1] == "": r.pop()
    rows.append(json.dumps(r, ensure_ascii=False, separators=(",", ":")))
js = "/* Целият Пловдив. © OpenStreetMap contributors (ODbL 1.0) и Overture Maps Foundation (CDLA-Permissive-2.0). Файлът е под ODbL 1.0. Прави се от tools/citymap.py — не се пипа на ръка. */\nwindow.CITY=" + "{asof:" + json.dumps(time.strftime("%d.%m.%Y")) + ",g:" + json.dumps(G, ensure_ascii=False) + ",t:" + json.dumps([[gi[T[k][0]], T[k][1], T[k][2]] for k in used], ensure_ascii=False) + ",r:" + json.dumps([r[0] for r in ray], ensure_ascii=False) + ",p:[\n" + ",\n".join(rows) + "\n]};\n"
os.makedirs(f"{R}/data", exist_ok=True); open(f"{R}/data/city.js", "w", encoding="utf8").write(js)
print(len(rows), "места,", len(js.encode()) // 1024, "KB", dict(stat)); c = collections.Counter(T[x["t"]][0] for x in out); print({n: c[k] for k, _, n in G}); print("по източник", collections.Counter(x["src"] for x in out), "с адрес", sum(bool(x["ad"]) for x in out), "тел.", sum(bool(x["ph"]) for x in out), "часове", sum(bool(x["hr"]) for x in out))
