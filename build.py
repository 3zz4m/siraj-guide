"""Joins what the grabbers fetched into one guide whose channel ids are the keys of table.tsv.

  python3 build.py channels          writes channels/<site>.channels.xml from sites.tsv
  python3 build.py join              reads grab/*.xml and the epgshare files, writes guide.xml.gz and report.md

A channel keeps its last good schedule when today's is missing, empty or somebody else's. Nothing in here knows any IPTV server or account."""
import collections, datetime as dt, gzip, hashlib, os, re, sys, urllib.request
import xml.etree.ElementTree as ET

UTC = dt.timezone.utc
NOW = dt.datetime.now(UTC)
SITES = {"bein": "bein.com", "osn": "osn.com", "shahid": "shahid.mbc.net", "elc": "elcinema.com"}
SHARE = "https://epgshare01.online/epgshare01/epg_ripper_%s.xml.gz"
FILLER = re.compile("غير متاح|لا توجد معلومات|not available|no information|no programme? |^no data|to be announced|^tba$", re.I)

def table():
    with open("table.tsv", encoding="utf-8") as f:
        return [(a[0], a[1], a[2].split("|"), [x for x in a[3].split("|") if x]) for a in (l.rstrip("\n").split("\t") for l in f) if len(a) == 4]

def when(s):
    t = dt.datetime.strptime(s[:14], "%Y%m%d%H%M%S"); z = s[14:].strip() or "+0000"
    return t.replace(tzinfo=UTC) - (1 if z[0] == "+" else -1) * dt.timedelta(hours=int(z[1:3]), minutes=int(z[3:5]))

def read(stream):
    """channel -> [(start, stop, title, description, language)]"""
    out = collections.defaultdict(list)
    for _, e in ET.iterparse(stream):
        if e.tag == "programme":
            t = e.find("title"); title = (t.text or "").strip() if t is not None else ""
            try: a, b = when(e.get("start")), when(e.get("stop"))
            except (TypeError, ValueError): a = b = None
            if a and b and a < b and title: out[e.get("channel")].append((a, b, title, (e.findtext("desc") or "").strip(), t.get("lang") or ""))
            e.clear()
        elif e.tag == "channel": e.clear()
    return {c: sorted(set(l)) for c, l in out.items()}

def honest(l):
    """Real programmes, from now on, and not one title over and over."""
    ahead = [p for p in l if p[1] > NOW]
    return len(ahead) >= 3 and len({p[2] for p in ahead if not FILLER.search(p[2])}) > 1

def mixed(data):
    """Channels whose whole schedule also stands under another name: somebody mixed them up."""
    by = collections.defaultdict(list)
    plain = lambda c: re.sub(r"[^a-z0-9]|u?f?hd|^(en|ar):", "", c.lower())
    for c, l in data.items():
        if len(l) >= 4: by[hashlib.sha1(repr([(p[0], p[2]) for p in l]).encode()).digest()].append(c)
    return {c for g in by.values() if len({plain(x) for x in g}) > 1 for c in g}

def shift(data, sure):
    """elcinema shows the hours of wherever it thinks the reader is. MBC 2 and MBC MAX are on its pages and on MBC's own, so the difference is measured.
    None when it cannot be told; then elcinema is not used."""
    found = collections.Counter()
    for c in ("mbc.2", "mbc.max", "mbc.action"):
        for a in data.get("check." + c, []):
            for b in sure.get(c, []):
                m = round((a[0] - b[0]).total_seconds() / 60)
                if abs(m) <= 13 * 60 and m % 30 == 0 and a[2].lower()[:12] == b[2].lower()[:12]: found[m] += 1
    if not found: return None
    (best, n), rest = found.most_common(1)[0], sum(found.values())
    return dt.timedelta(minutes=best) if n >= 4 and n * 2 > rest else None

def channels():
    """The grabbers' own lists name a site's channels; only those of the table are asked for."""
    os.makedirs("channels", exist_ok=True)
    with open("sites.tsv", encoding="utf-8") as f: ids = [l.rstrip("\n").split("\t") for l in f if l.strip()]
    for short, site in SITES.items():
        root = ET.Element("channels")
        for s, site_id, lang, key in ids:
            if s == short: ET.SubElement(root, "channel", site=site, site_id=site_id, lang=lang, xmltv_id=key).text = key
        ET.indent(root); ET.ElementTree(root).write(f"channels/{site}.channels.xml", encoding="utf-8", xml_declaration=True)

def join():
    rows = table(); data = {}; notes = []
    for short, site in SITES.items():
        try:
            with open(f"grab/{site}.xml", "rb") as f: data[short] = read(f)
        except (OSError, ET.ParseError) as e: data[short] = {}; notes.append(f"{site}: {type(e).__name__}")
    for name in sorted({s.split(":")[0] for r in rows for s in r[3]} - set(SITES)):
        try:
            with urllib.request.urlopen(urllib.request.Request(SHARE % name, headers={"User-Agent": "xmltv-build"}), timeout=120) as r: data[name] = read(gzip.GzipFile(fileobj=r))
        except (OSError, EOFError, ET.ParseError) as e: data[name] = {}; notes.append(f"epgshare01 {name}: {type(e).__name__}")
    english = {c[6:]: l for c, l in data["shahid"].items() if c.startswith("check.")}  # the same language on both sides
    off = shift(data["elc"], english)
    if off is None: data["elc"] = {}; notes.append("elcinema.com: its clock could not be checked today, so it was not used")
    else: data["elc"] = {c: [(a - off, b - off, *x) for a, b, *x in l] for c, l in data["elc"].items()}; notes.append(f"elcinema.com: measured {int(off.total_seconds() // 60):+d} minutes off and corrected")
    # epgshare labels beIN's Qatar hours as Central European.
    if "BEIN1" in data: data["BEIN1"] = {c: [(a - dt.timedelta(hours=paris(a) and 3 - paris(a)), b - dt.timedelta(hours=paris(b) and 3 - paris(b)), *x) for a, b, *x in l] for c, l in data["BEIN1"].items()}
    bad = {k: mixed(v) for k, v in data.items()}
    try:
        with gzip.open("guide.xml.gz") as f: last = read(f)
    except (OSError, EOFError, ET.ParseError): last = {}
    out, report = {}, []
    for key, group, names, sources in rows:
        why = "no source has a true schedule for it" if not sources else "its sources had nothing usable today"
        for s in sources:
            name, cid = s.split(":", 1); l = data[name].get(key if name in SITES else cid, [])
            if name not in SITES and cid in bad[name]: why = f"{name} gives it another channel's schedule"; continue
            if honest(l): out[key] = l; why = name; break
        else:
            old = [p for p in last.get(key, []) if p[1] > NOW]
            if old: out[key] = old; why = "last good schedule kept"
        report.append((group, names[0], key in out, why))
    if not out: sys.exit("nothing usable: the last file stays")
    write(out, {r[0]: r[2] for r in rows})
    with open("report.md", "w", encoding="utf-8") as f:
        f.write(f"# Coverage\n\nBuilt {NOW:%Y-%m-%d %H:%M} UTC\n\n| Group | With a guide | Of |\n|---|---|---|\n")
        for g in dict.fromkeys(r[0] for r in report): l = [r for r in report if r[0] == g]; f.write(f"| {g} | {sum(r[2] for r in l)} | {len(l)} |\n")
        f.write("\n" + "".join(f"- {n}\n" for n in notes) + "\n| Channel | Guide | Source or reason |\n|---|---|---|\n" + "".join(f"| {n} | {'yes' if ok else 'no'} | {why} |\n" for _, n, ok, why in report))
    print(f"{len(out)} of {len(rows)} channels"); print("\n".join(notes))

def paris(t):
    """Hours ahead of UTC in Central Europe."""
    last = lambda m: max(d for d in range(25, 32) if dt.date(t.year, m, d).weekday() == 6)
    return 2 if dt.datetime(t.year, 3, last(3), 1, tzinfo=UTC) <= t < dt.datetime(t.year, 10, last(10), 1, tzinfo=UTC) else 1

def write(out, names):
    root = ET.Element("tv", {"generator-info-name": "siraj-guide", "source-info-name": "bein.com, osn.com, shahid.mbc.net, elcinema.com, epgshare01.online; grabbed with iptv-org/epg"})
    for k in out:
        c = ET.SubElement(root, "channel", id=k)
        for n in names[k]: ET.SubElement(c, "display-name").text = n
    f = lambda t: t.strftime("%Y%m%d%H%M%S +0000")
    for k, l in out.items():
        for a, b, title, desc, lang in l:
            if b < NOW - dt.timedelta(hours=3) or a > NOW + dt.timedelta(days=4) or FILLER.search(title): continue
            p = ET.SubElement(root, "programme", start=f(a), stop=f(b), channel=k); t = ET.SubElement(p, "title", {"lang": lang} if lang else {}); t.text = title
            if desc: ET.SubElement(p, "desc").text = desc[:400]
    with open("guide.new", "wb") as raw, gzip.GzipFile("", "wb", 9, raw, 0) as z: z.write(ET.tostring(root, encoding="utf-8", xml_declaration=True))
    os.replace("guide.new", "guide.xml.gz")

if __name__ == "__main__": channels() if sys.argv[1:2] == ["channels"] else join()
