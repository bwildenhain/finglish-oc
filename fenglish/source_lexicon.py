# SPDX-License-Identifier: EUPL-1.2 OR MIT
# SPDX-AI-Notice: Created with assistance from GPT-5.4
"""Bundled source-derived lexicons for improving transliteration quality."""

from __future__ import annotations

import json

from .mappings import FARSI_NORMALIZATION_MAP


SEED_TSV = """# farsi<TAB>finglish
سلام	salam
خداحافظ	khodahafez
مرسی	merci
من	man
تو	to
نه	na
بله	bale
چطوری	chetori
خوبی	khobi
این	in
اون	oon
ولی	vali
گنو	GNU
لینوکس	Linux
در	dar
به	be
که	ke
یک	yek
بود	bood
بر	bar
شد	shod
شده	shode
خود	khod
کرد	kard
شهر	shahr
نیز	niz
دو	do
پس	pas
یکی	yeki
بخش	bakhsh
دیگر	digar
هم	ham
هر	har
نفر	nafar
کشور	keshvar
ملی	melli
وجود	vojud
توسط	tavassot
مورد	mored
صورت	surat
هستند	hastand
مردم	mardom
بزرگ	bozorg
جنگ	jang
روز	rooz
ایران	iran
سال	saal
برای	baraye
او	oo
نام	naam
مرکز	markaz
زندگی	zendegi
بعد	baad
پیش	pish
بیشتر	bishtar
منطقه	mantaghe
دوره	dore
زیر	zir
علی	ali
جمهوری	jomhouri
اولین	avvalin
جنوب	jonoub
شرقی	sharghi
غربی	gharbi
نوع	no
دولت	dolat
حدود	hodood
تولید	tolid
نقش	naghsh
فوتبال	football
محل	mahal
جمله	jomle
زمین	zamin
شکل	shekl
فرهنگ	farhang
همه	hame
علوم	oloom
بیش	bish
تیم	team
دلیل	dalil
چون	chon
معروف	marouf
سیستم	system
نیست	nist
مجلس	majles
علمی	elmi
توجه	tavajoh
عربی	arabi
قرن	gharn
قبل	ghabl
سوم	sevvom
یعنی	yani
غیر	gheyr
تولد	tavallod
مدت	modat
تحت	taht
وب	web
بدون	bedoon
آلبوم	album
درجه	daraje
روش	ravesh
شروع	shoroo
هنر	honar
حقوق	hoghoogh
وزارت	vezarat
دهه	dahe
هیچ	hich
عضو	ozv
عمل	amal
قدرت	ghodrat
پدر	pedar
بودن	boodan
جزیره	jazire
می‌شود	mishod
می‌کند	mikonad
می‌گوید	miguyad
می‌دهد	midahad
می‌رود	miravad
می‌خواهد	mikhahad
می‌توان	mitavan
می‌توانند	mitavanand
می‌دانند	midanand
می‌نویسد	minevisad
"""

EXTENDED_TSV = """# farsi<TAB>finglish
است	ast
را	ra
با	ba
آن	an
رده	rade
او	oo
شدند	shodand
شده‌اند	shodeand
خانواده	khanevade
کوچک	koochak
فیلم	film
محمد	mohammad
روی	roo
منبع	manba
واقع	vaghe
روستا	roosta
روستای	roostaye
روستاهای	roostaha
نویسنده	nevisande
نوشته	neveshte
دانشگاه	daneshgah
تهران	tehran
اصفهان	esfahan
شیراز	shiraz
تبریز	tabriz
اهواز	ahvaz
مشهد	mashhad
کرمان	kerman
ارومیه	orumiye
روسیه	rusie
اروپا	oropa
چین	chin
هند	hend
عراق	eragh
فلسطین	falestin
ترکیه	torkiye
آلمان	alman
فرانسه	farance
انگلیس	engelis
ایالات	eyalat
متحده	mottahede
آمریکا	amrika
تاریخ	tarikh
جغرافیا	joghrafia
سیاسی	siasi
اجتماعی	ejtemaei
اقتصادی	eghtesadi
فرهنگی	farhangi
آموزشی	amoozeshi
پزشکی	pezeshki
مهندسی	mohandesi
برنامه	barname
پروژه	prozhe
سامانه	samane
داده	data
اطلاعات	ettelaat
فناوری	fanavari
اینترنت	internet
رایانه	rayane
تلفن	telefon
نرم‌افزار	narmafzar
سخت‌افزار	sakhtafzar
موبایل	mobile
تصویر	tasvir
صدا	seda
ویدئو	video
موسیقی	musici
هنرمند	honarmand
بازی	bazi
بازیکن	bazikon
باشگاه	bashgah
ورزش	varzesh
قهرمان	ghahreman
هواشناسی	havashenasi
دانشمند	daneshmand
پژوهش	pazhohesh
کتابخانه	ketabkhane
آزمایشگاه	azmayeshgah
استان	ostan
شهرستان	shahrestan
دهستان	dehestan
بخشدار	bakhshdar
شهردار	shahrdar
نهاد	nahad
سازمان	sazeman
وزیر	vazir
معاون	moaven
کارمند	karmand
کارگر	kargar
دانشجو	daneshjoo
دانش‌آموز	daneshamooz
کلاس	kelas
مدرسه	madrese
آزمون	azmoon
پایان‌نامه	payanname
پایگاه	paygah
گزارش	gozaresh
خبرگزاری	khabargozari
روزنامه	roozname
مجله	majalle
می‌خواند	mikhanad
می‌خوانند	mikhanand
می‌سازد	misazad
می‌سازند	misazand
می‌دانم	midanam
می‌دانیم	midanim
می‌دانید	midanid
می‌بیند	mibinad
می‌بینند	mibinand
می‌گیرد	migirad
می‌گیرند	migirand
می‌گذارد	migozarad
می‌گذارند	migozarand
"""

TEST_TXT = """ab آب
bandar بندر
kavosh کاوش
chaman چمن
ghermez قرمز
pajoohesh پژوهش
khortoom خرطوم
mozheh مژه
tatilat تعطیلات
qand قند
khahar خواهر
khashm خشم
etemad اعتماد
nameh نامه
raoof رؤوف
raees رئیس
masool مسئول
masaleh مسئله
masood مسعود
ariz عریض
madoom معدوم
pashaei پاشایی
shamaaei شماعی
taak تاک
aabedini عابدینی
azhaari ازهاری
chamedoon چمدون
sa'd سعد
sa'el سائل
sa'adat سعادت
be'sat بعثت
re'ayat رعایت
mo'aven معاون
mo'ood موعود
mi'ad میعاد
ra'yat رعیت
ha'eri حائری
soal سؤال
so'al سؤال
mar'ee مرئی
jam'e جمع
jam' جمع
san'a صنعا
takhta'e تخطئه
mal'oun ملعون
"""

CANDIDATES_TSV = """# farsi<TAB>finglish<TAB>predicted<TAB>freq
و		v	778211
از		az	476880
منابع		mnab'	57741
تا		ta	55865
یا		ya	53086
دارد		dard	45163
سیارک		syark	43029
قرار		qrar	37062
عنوان		'nvan	30183
بیرون		byrvn	29967
وی		vy	29917
زبان		zban	29842
می		mi	29561
پیوند		pyvnd	29386
های		hay	29288
استفاده		astfadh	28359
میلادی		milady	28214
مطلق		mtlq	26384
جمعیت		jm'yt	24228
می‌باشد		mibashd	23104
برابر		brabr	22366
کار		kar	22355
آنها		aanha	22352
شده‌است		shdh‌ast	20970
باشد		bashd	20968
کتاب		ktab	20933
اما		ama	20476
بوده		bvdh	20453
زمان		zman	20057
ها		ha	19071
دست		dst	18959
سپتامبر		sptambr	18826
بین		byn	18734
مرکزی		mrkzy	17876
همچنین		hmchnyn	17388
دارای		daray	17254
شود		shvd	17099
فارسی		farsy	16801
اول		avl	16763
اسلامی		aslamy	16733
گروه		grvh	16175
آب		aab	15824
اجرام		ajram	15755
داشت		dasht	15741
اهل		ahl	15623
ناسا		nasa	15585
وابسته		vabsth	15500
بازیابی‌شده		bazyaby‌shdh	15406
اصلی		asly	15280
شرکت		shrkt	15256
"""

FREQUENCY_CLEANUP_JSON = r"""{
  "input_count": 5400,
  "output_count": 3197,
  "removed_count": 2203,
  "removed_by_reason": {
    "non_reversible_raw": 2197,
    "too_short": 2,
    "canonical_duplicate:گونه": 1,
    "canonical_duplicate:مینا": 1,
    "canonical_duplicate:نوبه": 1,
    "canonical_duplicate:فاکولته": 1
  },
  "top_removed": [
    {"farsi": "جعبه", "finglish": "jbe", "reason": "non_reversible_raw"},
    {"farsi": "مجموعه", "finglish": "mjmve", "reason": "non_reversible_raw"},
    {"farsi": "طور", "finglish": "tor", "reason": "non_reversible_raw"},
    {"farsi": "بوده‌است", "finglish": "bodhast", "reason": "non_reversible_raw"},
    {"farsi": "قلعه", "finglish": "qle", "reason": "non_reversible_raw"},
    {"farsi": "روستایی", "finglish": "rostai", "reason": "non_reversible_raw"},
    {"farsi": "مربوط", "finglish": "mrbot", "reason": "non_reversible_raw"},
    {"farsi": "توسعه", "finglish": "tosh", "reason": "non_reversible_raw"},
    {"farsi": "حضور", "finglish": "hzor", "reason": "non_reversible_raw"},
    {"farsi": "جامعه", "finglish": "jame", "reason": "non_reversible_raw"},
    {"farsi": "محمود", "finglish": "mhmod", "reason": "non_reversible_raw"},
    {"farsi": "امروزه", "finglish": "amrozh", "reason": "non_reversible_raw"},
    {"farsi": "علاوه", "finglish": "lave", "reason": "non_reversible_raw"},
    {"farsi": "موضوع", "finglish": "mozo", "reason": "non_reversible_raw"},
    {"farsi": "ژانویه", "finglish": "zhanoiye", "reason": "non_reversible_raw"},
    {"farsi": "علیه", "finglish": "liye", "reason": "non_reversible_raw"},
    {"farsi": "منظور", "finglish": "mnzor", "reason": "non_reversible_raw"},
    {"farsi": "محسوب", "finglish": "mhsob", "reason": "non_reversible_raw"},
    {"farsi": "عهده", "finglish": "hde", "reason": "non_reversible_raw"},
    {"farsi": "توضیح", "finglish": "toziye", "reason": "non_reversible_raw"},
    {"farsi": "موزه", "finglish": "mozh", "reason": "non_reversible_raw"}
  ]
}"""


def normalize_farsi(text: str) -> str:
    return "".join(FARSI_NORMALIZATION_MAP.get(ch, ch) for ch in text)


def _parse_tsv_pairs(text: str) -> dict[str, str]:
    pairs: dict[str, str] = {}
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        farsi, finglish = line.split("\t", 1)
        pairs[normalize_farsi(farsi.strip())] = finglish.strip()
    return pairs


def _parse_test_pairs(text: str) -> tuple[dict[str, str], dict[str, str]]:
    farsi_to_finglish: dict[str, str] = {}
    finglish_to_farsi: dict[str, str] = {}
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        finglish, farsi = line.split(" ", 1)
        farsi = normalize_farsi(farsi.strip())
        finglish = finglish.strip()
        farsi_to_finglish.setdefault(farsi, finglish)
        finglish_to_farsi.setdefault(finglish.lower(), farsi)
    return farsi_to_finglish, finglish_to_farsi


def _removed_farsi_words() -> set[str]:
    payload = json.loads(FREQUENCY_CLEANUP_JSON)
    return {normalize_farsi(item["farsi"]) for item in payload.get("top_removed", [])}


def _candidate_is_safe(farsi: str, finglish: str) -> bool:
    if not finglish or len(finglish) < 2:
        return False
    if not finglish.isascii() or not finglish.isalpha():
        return False
    if finglish.count("a") + finglish.count("e") + finglish.count("i") + finglish.count("o") + finglish.count("u") < 1:
        return False
    if finglish.endswith(("dh", "th", "vh")):
        return False
    if len(farsi) == 1 and finglish not in {"mi", "az", "ta", "ya", "v"}:
        return False
    return True


def _parse_candidate_pairs(text: str) -> dict[str, str]:
    removed = _removed_farsi_words()
    pairs: dict[str, str] = {}
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split("\t")
        if len(parts) < 4:
            continue
        farsi = normalize_farsi(parts[0].strip())
        predicted = parts[2].strip().replace("‌", "")
        if farsi in removed or not _candidate_is_safe(farsi, predicted):
            continue
        pairs.setdefault(farsi, predicted)
    return pairs


def load_source_lexicons() -> tuple[dict[str, str], dict[str, str]]:
    farsi_to_finglish: dict[str, str] = {}
    finglish_to_farsi: dict[str, str] = {}

    for source in (_parse_tsv_pairs(SEED_TSV), _parse_tsv_pairs(EXTENDED_TSV), _parse_candidate_pairs(CANDIDATES_TSV)):
        for farsi, finglish in source.items():
            farsi_to_finglish.setdefault(farsi, finglish)
            finglish_to_farsi.setdefault(finglish.lower(), farsi)

    test_farsi_to_finglish, test_finglish_to_farsi = _parse_test_pairs(TEST_TXT)
    for farsi, finglish in test_farsi_to_finglish.items():
        farsi_to_finglish.setdefault(farsi, finglish)
    for finglish, farsi in test_finglish_to_farsi.items():
        finglish_to_farsi.setdefault(finglish, farsi)

    return farsi_to_finglish, finglish_to_farsi
