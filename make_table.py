"""The fixed table: one line per real channel. Writes table.tsv, which the app and build.py share.   python3 make_table.py
key <tab> group <tab> names a server may use (|) <tab> sources, best first (|). A source is file:id.
bein, osn, shahid, elc: channels grabbed from the broadcaster's or elcinema's own pages. AE1, SA2, BEIN1: files of epgshare01."""
rows = []
def add(key, group, names, *src): rows.append((key, group, "|".join(names), "|".join(src)))

# beIN. Numbers 1 to 9 first from bein.com, whose clock was checked against real kick-offs, then from epgshare's list.
digits = {1: "sports#1", **{n: f"beINSports{n}.qa@MENA" for n in range(2, 10)}}
share = {1: "beIN_SPORTS1_DIGITAL_Mono", 2: "beIN_SPORTS2_DIGITAL_Mono", 3: "beIN_SPORTS3_DIGITAL_Mono", 4: "beIN_SPORTS4_DIGITAL_Mono", 5: "beIN_SPORTS5_DIGITAL_Mono", 7: "beIN_SPORTS7_DIGITAL_Mono", 8: "logos-_beINSPORTS8", 9: "logos-_beINSPORTS9"}
for n in range(1, 10):
    old = ["BEIN1:beIN_SPORTS66_DIGITAL_Mono-01_EN.bein", "BEIN1:beIN_SPORTS6_DIGITAL_Mono-d-1_AR.bein"] if n == 6 else [f"BEIN1:{share[n]}_EN.bein", f"BEIN1:{share[n]}_AR.bein"]
    add(f"bein.sports.{n}", "bein", [f"beIN SPORTS {n}", f"beIN SPORT {n}", f"بي ان سبورت {n}", f"بي إن سبورتس {n}"] + (["beIN SPORTS PREMIUM 1"][:0]), f"bein:{digits[n]}", *old)
for n, i in ((1, 12), (2, 13)): add(f"bein.sports.en.{n}", "bein", [f"beIN SPORTS EN {n}", f"beIN SPORTS ENGLISH {n}", f"beIN SPORTS {n} EN", f"beIN SPORTS {n} ENGLISH"], f"bein:sports#{i}", f"BEIN1:beIN_SPORTS{n}_ENGLISH_Digital_Mono_EN.bein")
for n, i in ((1, 14), (2, 15)): add(f"bein.sports.fr.{n}", "bein", [f"beIN SPORTS FR {n}", f"beIN SPORTS FRENCH {n}", f"beIN SPORTS {n} FR", f"beIN SPORTS {n} FRENCH"], f"bein:sports#{i}", f"BEIN1:beIN_SPORTS{n}_FRENCH_Digital_Mono_EN.bein")
add("bein.sports.news", "bein", ["beIN SPORTS NEWS", "beIN SPORT NEWS", "بي ان سبورت الاخبارية"], "bein:sports#10")
add("bein.movies.1", "bein", ["beIN MOVIES 1", "beIN MOVIES PREMIERE", "beIN MOVIES 1 PREMIERE"], "bein:beINMovies1Premiere.qa@SD")
add("bein.movies.2", "bein", ["beIN MOVIES 2", "beIN MOVIES ACTION", "beIN MOVIES 2 ACTION"], "bein:beINMovies2Action.qa@SD")
add("bein.movies.3", "bein", ["beIN MOVIES 3", "beIN MOVIES DRAMA", "beIN MOVIES 3 DRAMA"], "bein:beINMovies3Drama.qa@SD")
add("bein.movies.4", "bein", ["beIN MOVIES 4", "beIN MOVIES FAMILY", "beIN MOVIES 4 FAMILY"], "bein:beINMovies4Family.qa@SD")
add("bein.series.1", "bein", ["beIN SERIES 1", "beIN SERIES HD 1"], "bein:beINSeries1.qa@SD")
add("bein.series.2", "bein", ["beIN SERIES 2", "beIN SERIES HD 2"], "bein:beINSeries2.qa@SD")
add("bein.drama", "bein", ["beIN DRAMA", "بي ان دراما"], "bein:beINDrama.qa@SD")
add("bein.gourmet", "bein", ["beIN GOURMET"], "bein:beINGourmet.qa@SD")
add("bein.junior", "bein", ["beJUNIOR", "beIN JUNIOR"], "bein:BeJunior.qa@SD")
add("baraem", "bein", ["BARAEM", "براعم"], "bein:Baraem.qa@SD")
add("jeem", "bein", ["JEEM", "JEEM TV", "تلفزيون ج"], "bein:JeemTV.qa@SD")
add("fatafeat", "bein", ["FATAFEAT", "فتافيت"], "bein:Fatafeat.ae@SD", "osn:Fatafeat.ae@SD")
add("star.action", "bein", ["STAR ACTION", "FOX ACTION MOVIES"], "bein:BEINStarAction.qa@SD")
add("star.world", "bein", ["STAR WORLD", "FOX"], "bein:StarWorldMiddleEast.ae@SD")
for n, w in enumerate("One Two Three Four Five Six Seven".split(), 1): add(f"alkass.{n}", "alkass", [f"ALKASS {n}", f"AL KASS {n}", f"ALKASS {w}", f"AL KASS {w}", f"الكأس {n}", f"ALKASS SPORTS {n}"], f"bein:Alkass{w}.qa@SD")

# MBC: its own player's list in Arabic.
M = lambda i: f"shahid:{i}"
add("mbc.1", "mbc", ["MBC 1", "MBC", "ام بي سي 1"], M("MBC1.ae@SD"), "osn:MBC1.ae@SD", "AE1:MBC.1.ae")
add("mbc.2", "mbc", ["MBC 2", "ام بي سي 2"], M("MBC2.ae@SD"), "AE1:MBC.2.ae")
add("mbc.3", "mbc", ["MBC 3", "ام بي سي 3"], M("MBC3.ae@SD"), "osn:MBC3.ae@SD")
add("mbc.4", "mbc", ["MBC 4", "ام بي سي 4"], M("MBC4.ae@SD"), "AE1:MBC.4.ae")
add("mbc.5", "mbc", ["MBC 5", "ام بي سي 5"], M("MBC5.ae@SD"), "osn:MBC5.ae@SD")
add("mbc.action", "mbc", ["MBC ACTION", "ام بي سي اكشن"], M("MBCAction.ae@SD"), "AE1:MBC.Action.ae")
add("mbc.max", "mbc", ["MBC MAX", "ام بي سي ماكس"], M("MBCMax.ae@SD"))
add("mbc.bollywood", "mbc", ["MBC BOLLYWOOD", "ام بي سي بوليود"], M("MBCBollywood.ae@SD"))
add("mbc.drama", "mbc", ["MBC DRAMA", "ام بي سي دراما"], M("MBCDrama.ae@SD"), "osn:MBCDrama.ae@SD")
add("mbc.plus.drama", "mbc", ["MBC + DRAMA", "MBC PLUS DRAMA", "MBC DRAMA PLUS", "MBC DRAMA +"], M("MBCPlusDrama.sa@SD"), "osn:MBCPlusDrama.sa@SD")
add("mbc.masr.1", "mbc", ["MBC MASR", "MBC MASR 1", "MBC MISR", "ام بي سي مصر"], M("MBCMasr.eg@SD"), "osn:MBCMasr.eg@SD")
add("mbc.masr.2", "mbc", ["MBC MASR 2", "MBC MISR 2", "ام بي سي مصر 2"], M("MBCMasr2.eg@SD"), "osn:MBCMasr2.eg@SD")
add("mbc.masr.drama", "mbc", ["MBC MASR DRAMA", "MBC MISR DRAMA", "ام بي سي مصر دراما"], M("MBCMasrDrama.sa@SD"))
add("mbc.iraq", "mbc", ["MBC IRAQ", "ام بي سي العراق"], M("MBCIraq.iq@SD"), "osn:MBCIraq.iq@SD")
add("mbc.persia", "mbc", ["MBC PERSIA"], M("MBCPersia.ae@SD"))
add("mbc.mood", "mbc", ["MBC MOOD"], "osn:MBCMood.sa@HD")
add("alarabiya", "mbc", ["AL ARABIYA", "ALARABIYA", "العربية"], M("Alarabiya.ae@SD"), "osn:AlarabiyaPortrait.ae@SD")
add("alarabiya.business", "mbc", ["AL ARABIYA BUSINESS", "العربية بزنس"], M("AlArabiyaBusiness.ae@SD"))
add("alhadath", "mbc", ["AL HADATH", "ALHADATH", "الحدث"], M("AlHadath.sa@SD"), "osn:AlHadath.sa@SD")

# Shahid's own channels.
for k, i, n in (("tash", "TashChannel.sa@SD", ["TASH", "TASH CHANNEL", "طاش"]), ("nasser", "NasserAlQassabi.sa@SD", ["NASSER AL QASSABI", "ناصر القصبي"]), ("kabeer", "ElKebeerAwiChannel.sa@SD", ["EL KEBEER AWI", "AL KABEER AWI", "الكبير اوي"]), ("asouf", "AlAsoufChannel.sa@SD", ["AL ASOUF", "العاصوف"]),
                ("masrah.masr", "MasrahMasrChannel.sa@SD", ["MASRAH MASR", "مسرح مصر"]), ("leba", "ElLebaChannel.sa@SD", ["EL LEBA", "اللعبة"]), ("jak", "JakAlElmChannel.sa@SD", ["JAK AL ELM", "جاك العلم"]), ("aflam", "Aflam.sa@SD", ["SHAHID AFLAM"]), ("asharq", "AsharqNews.sa@SD", ["ASHARQ", "ASHARQ NEWS", "الشرق للاخبار"]),
                ("asharq.discovery", "AsharqDiscovery.sa@SD", ["ASHARQ DISCOVERY", "الشرق ديسكفري"]), ("asharq.doc", "AsharqDocumentary.sa@SD", ["ASHARQ DOCUMENTARY", "الشرق الوثائقية"]), ("bab", "BabAlHara.sa@SD", ["BAB AL HARA", "باب الحارة"]), ("fairuz", "Fairuz.sa@HD", ["FAIRUZ", "فيروز"]), ("maraya", "Maraya.sa@HD", ["MARAYA", "مرايا"]),
                ("movies.action", "MoviesAction.sa@SD", ["SHAHID MOVIES ACTION"]), ("movies.thriller", "MoviesThriller.sa@SD", ["SHAHID MOVIES THRILLER"]), ("rabeh", "RabehSaqer.sa@HD", ["RABEH SAQER", "رابح صقر"]), ("awsn", "AWSN.sa@SD", ["AWSN"])):
    add("shahid." + k, "shahid", n, M(i))

# OSN.
for k, i, n in (("one", "OSNtvOne.ae@SD", ["ONE"]), ("crime", "OSNtvCrime.ae@SD", ["CRIME"]), ("documentary", "OSNtvDocumentary.ae@SD", ["DOCUMENTARY"]), ("now", "OSNtvNow.ae@SD", ["NOW"]), ("popup", "OSNtvPopUp.ae@SD", ["POP UP"]), ("comedy", "OSNComedy.ae@SD", ["COMEDY"]), ("kids", "OSNKids.ae@SD", ["KIDS"]), ("mezze", "OSNMezze.ae@SD", ["MEZZE"]),
                ("movies.action", "OSNMoviesAction.ae@SD", ["MOVIES ACTION"]), ("movies.hollywood", "OSNMoviesHollywood.ae@SD", ["MOVIES HOLLYWOOD"]), ("movies.premiere", "OSNMoviesPremiere.ae@SD", ["MOVIES PREMIERE"]), ("showcase", "OSNShowcase.ae@SD", ["SHOWCASE"]), ("showcase.classics", "OSNtvShowcaseClassicsEn.sa", ["SHOWCASE CLASSICS"]),
                ("yahala", "OSNYahala.ae@SD", ["YAHALA", "YA HALA"]), ("yahala.aflam", "OSNYahalaAflam.ae@SD", ["YAHALA AFLAM", "YA HALA AFLAM"]), ("yahala.bilarabi", "OSNYahalaBilArabi.ae@SD", ["YAHALA BIL ARABI", "YA HALA BIL ARABI"])):
    add("osn." + k, "osn", [f"{p} {x}" for x in n for p in ("OSN", "OSN TV", "OSNtv")], f"osn:{i}")

# Saudi Arabia. Thmanyah, KSA Sports 2 and up, Quran and Sunnah have no source with a true schedule: see "missing" in the report.
add("saudi.1", "saudi", ["SAUDI TV", "SAUDI", "SAUDI 1", "AL SAUDIYA", "SAUDIYA TV", "KSA 1", "السعودية", "القناة السعودية"], "AE1:Saudi.HD.ae")
add("saudi.ekhbariya", "saudi", ["AL EKHBARIYA", "ALEKHBARIYA", "SAUDI EKHBARIYA", "SAUDI AL EKHBARIYA", "الاخبارية", "السعودية الاخبارية"], "AE1:Saudi.Al.Ekhbariya.HD.ae")
add("saudi.sbc", "saudi", ["SBC", "اس بي سي"], "AE1:SBC.HD.ae", "elc:SBC.sa@SD")
add("saudi.thikrayat", "saudi", ["THIKRAYAT", "SAUDI THIKRAYAT", "ذكريات"], "AE1:Saudi.Thikrayat.ae")
add("ksa.sports.1", "saudi", ["KSA SPORTS 1", "KSA SPORT 1", "SAUDI SPORTS 1", "السعودية الرياضية 1", "الرياضية السعودية 1"], "osn:KSASports1.sa@SD")
for n in (2, 3, 4): add(f"ksa.sports.{n}", "saudi", [f"KSA SPORTS {n}", f"KSA SPORT {n}", f"SAUDI SPORTS {n}", f"السعودية الرياضية {n}", f"الرياضية السعودية {n}"])
for n in (1, 2, 3, 4): add(f"thmanyah.{n}", "saudi", [f"THMANYAH {n}", f"THMANYAH SPORTS {n}", f"THAMANYA {n}", f"ثمانية {n}"] + (["THMANYAH", "ثمانية"] if n == 1 else []))
add("saudi.quran", "saudi", ["SAUDI QURAN", "SAUDI QURAN TV", "القران الكريم السعودية"])
add("saudi.sunnah", "saudi", ["SAUDI SUNNAH", "SAUDI SUNNA TV", "السنة النبوية"])
add("rotana.khalijia", "saudi", ["ROTANA KHALIJIA", "ROTANA KHALEEJIAH", "روتانا خليجية"], "AE1:Rotana.Khalijia.ae")
add("rotana.cinema.ksa", "saudi", ["ROTANA CINEMA KSA", "ROTANA CINEMA SAUDI", "روتانا سينما السعودية"], "AE1:Rotana.Cinema.KSA.ae")
add("rotana.classic", "saudi", ["ROTANA CLASSIC", "روتانا كلاسيك"], "AE1:Rotana.Classic.ae")
add("rotana.drama", "saudi", ["ROTANA DRAMA", "روتانا دراما"], "AE1:Rotana.Drama.ae")
add("rotana.comedy", "saudi", ["ROTANA COMEDY", "روتانا كوميدي"], "AE1:en:.Rotana.Comedy.ae")

# Egypt.
E = lambda key, names, *src: add("eg." + key, "egypt", names, *src)
E("1", ["AL OULA", "EGYPT 1", "MASR 1", "ERTU 1", "القناة الاولى المصرية", "مصر الاولى"], "elc:ERTU1.eg@SD")
E("masriyah", ["AL MASRIYAH", "AL MASRIA", "EGYPT SAT", "المصرية"], "elc:AlMasriyah.eg@SD")
E("dmc", ["DMC", "دي ام سي"], "osn:DMC.eg@SD", "AE1:DMC.ae")
E("dmc.drama", ["DMC DRAMA", "دي ام سي دراما"], "AE1:DMC.Drama.ae", "elc:DMCDrama.eg@SD")
E("cbc", ["CBC", "سي بي سي"], "AE1:CBC.ae", "elc:CBC.eg@SD")
E("cbc.drama", ["CBC DRAMA", "سي بي سي دراما"], "AE1:CBC.Drama.ae")
E("cbc.sofra", ["CBC SOFRA", "سي بي سي سفرة"], "AE1:CBC.Sofra.ae")
E("extra.news", ["EXTRA NEWS", "اكسترا نيوز"], "AE1:Extra.News.HD.ae")
E("on.drama", ["ON DRAMA", "اون دراما"], "elc:OnDrama.eg@SD")
E("on", ["ON", "ON E", "ON TV", "اون"], "elc:OnE.eg@SD")
E("alhayat", ["AL HAYAT", "AL HAYAT TV", "AL HAYAH", "الحياة"], "elc:AlhayatTV.eg@SD")
E("alhayat.series", ["AL HAYAT SERIES", "AL HAYAH MOSALSALAT", "AL HAYAT MUSALSALAT", "الحياة مسلسلات"], "AE1:Al.Hayah.Mosalsalat.ae")
E("nahar", ["AL NAHAR", "AL NAHAR TV", "النهار"], "AE1:Al.Nahar.TV.ae", "elc:AlNahar.eg@SD")
E("nahar.drama", ["AL NAHAR DRAMA", "النهار دراما"], "elc:AlNaharDrama.eg@SD")
E("mehwar", ["AL MEHWAR", "EL MEHWAR", "المحور"], "AE1:El.Mehwar.HD.ae")
E("sada", ["SADA EL BALAD", "SADA EL BALAD 1", "صدى البلد"], "AE1:Sada.El.Balad.ae", "elc:SadaElbalad.eg@SD")
E("sada.2", ["SADA EL BALAD 2", "صدى البلد 2"], "AE1:Sada.El.Balad.2.ae")
E("sada.drama", ["SADA EL BALAD DRAMA", "صدى البلد دراما"], "AE1:Sada.El.Balad.Drama.ae")
E("kahera", ["AL KAHERA WAL NAS", "ALKAHERA WALNAS", "CAIRO AND PEOPLE", "القاهرة والناس"], "elc:AlKaheraWalNas.eg@SD")
E("kahera.2", ["AL KAHERA WAL NAS 2", "القاهرة والناس 2"], "AE1:Al.Kahera.Wal.Nas.2.ae")
E("ten", ["TEN", "TEN TV", "تن"], "AE1:Ten.ae")
E("maspero", ["MASPERO ZAMAN", "ماسبيرو زمان"], "elc:MasperoZaman.eg@SD")
E("nile.drama", ["NILE DRAMA", "نايل دراما"], "elc:NileDrama.eg@SD")
E("nile.cinema", ["NILE CINEMA", "نايل سينما"], "AE1:Nile.Cinema.ae")
E("nile.life", ["NILE LIFE", "نايل لايف"], "AE1:Nile.Life.ae")
E("nile.tv", ["NILE TV", "NILE TV INTERNATIONAL", "النيل الدولية"], "AE1:Nile.TV.ae")
E("nile.sport", ["NILE SPORT", "NILE SPORTS", "النيل للرياضة"])
E("nile.news", ["NILE NEWS", "النيل للاخبار"])
E("nile.comedy", ["NILE COMEDY", "نايل كوميدي"])
for n in (1, 2, 3): E(f"ontime.{n}", [f"ON TIME SPORTS {n}", f"ON TIME SPORT {n}", f"ONTIME SPORTS {n}", f"ON SPORT {n}", f"ON SPORTS {n}", f"اون سبورت {n}", f"اون تايم سبورت {n}"] + (["ON TIME SPORTS", "ON SPORT"] if n == 1 else []))
E("alahly", ["AL AHLY TV", "AL AHLY", "قناة الاهلي", "الاهلي"])
E("zamalek", ["ZAMALEK TV", "ZAMALEK", "قناة الزمالك", "الزمالك"])
E("rotana.cinema", ["ROTANA CINEMA EGYPT", "ROTANA CINEMA MASR", "روتانا سينما مصر"], "AE1:Rotana.Cinema.Egypt.ae")

if __name__ == "__main__":
    assert len({r[0] for r in rows}) == len(rows)
    with open("table.tsv", "w", encoding="utf-8") as f: f.write("".join("\t".join(r) + "\n" for r in rows))
    print(len(rows), "channels,", sum(1 for r in rows if r[3]), "with a source")
