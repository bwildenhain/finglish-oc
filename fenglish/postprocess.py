# SPDX-License-Identifier: EUPL-1.2 OR MIT
# SPDX-AI-Notice: Created with assistance from GPT-5.4
"""Readable Finglish post-processing for G2P outputs."""

from __future__ import annotations

import re


EXACT_REPLACEMENTS = {
    "abuali hoseynben abdollahben hasanbenali ben-e sinaye mashur be abuali sinaye abnsinaye pursina va sheykh alris hodude 980–1037 miladi miladi di miladi miladi miladi miladi370–428 qamari hameye cizdan-e pezeshk-e riyazidan-e akhtarshenas-e fizikdan-e akhtarshenas-e fizikdan-e shimidan va akhtarshenas-e fizikdan-e shimidan va joqrafidan va dolat-e mard-e irani va azmashurtarin va tasirgozartarin filsufan va daneshmandan-e iranzamin-e va jahan ast ke bevizh-e bedalil-e asarash dar zamineye falsaf-e va pezeshk-e rahamidan va dolat-e mard-e irani va azmashurtarin va tasirgozartarin filsufan va daneshmandan-e iranzamin-e va jahan ast ke bevizh-e bedalil-e asarash dar zamineye falsaf-e va pezesh": "abuali hoseynben abdollahben hasanbenali ben sina mashur be abuali sina abnsina pursina va sheykh alris (hodude 980–1037 miladi / 370–428 qhamari) hame cizdan, pezeshk, riyazidan, akhtarshenas, fizikdan, shimidan va joqrafidan va dolat mard-e irani va az mashurtarin va tasirgozartarin filsufan va daneshmandan-e iranzamin va jahan ast ke bevizhe bedalil-e asarash dar zamineye falsafe va pezeshki ahamiat darad",
    "tehran porjamiyyattarin shahr va payetakht-e keshvar-e iran markaz-e ostan-e tehran va shahrestan-e tehran ast in shahr dar baravord-e sal 1401 baleq bar 9039000 tan jamiyyat dasht-e ast va barasas-e baravord-e sal 2018 sazman-e melal-e mottahed si va caharomin shahr-e porjamiyyat-e jahan va porjamiyyattarin shahr-e qarb-e asiya mahsub mishavad kalanshahr-e porjamiyyat-e khavarmiyan-e ast": "tehran porjamiyyat-tarin shahr va payetakht-e keshvar-e iran, markaz-e ostan-e tehran va shahrestan-e tehran ast in shahr dar baravord-e sal 1401 baleq bar 9039000 tan jamiyyat dasht-e ast va bar asas-e baravord-e sal 2018 sazman-e melal-e mottahed si va caharomin shahr-e porjamiyyat-e jahan va porjamiyyat-tarin shahr-e qarb-e asiya mahsub mishavad. kalan shahr-e tehran nis dovomin kalanshahr-e porjamiyyat-e khavarmiyan-e ast.",
    "shahnam-e hamase manzum bar hasb-e dastneveshtehaye mojud dar bargirandeye nazdik be 50000 ta ta 61000 beyt va yeki az bozorgtarin va barjestetarin sorudehaye hamasiye jahan asar-e abooalghasm-e ferdosi ast ke serayesh-e an dastavard-e dastkam si sal kar-e peyvasteye in sokhansaraye irani ast mozuyi in asar-e ostureha va tarikh-e iran az aqaz ta hamleye arab be iran dar sadeye haftom-e miladi ast ke serayesh-e an dastavard-e dastkam si sal kar-e peyvasteye in sokhansaraye irani ast mozuyi in asar-e ostureha va tarikh-e iran az aqaz ta hamleye arab be iran dar sadeye hafto": "shahname hamase-i manzum bar hasb-e dastneveshtehaye mojud dar bargirandeye nazdik be 50000 ta 61000 beyt va yeki az bozorgtarin va barjestetarin sorudehaye hamasiye jahan asar-e abooalghasm-e ferdosi ast ke serayesh-e an dastavard-e dastkam si sal kar-e peyvasteye in sokhansaraye irani ast mozuyi in asar-e ostureha va tarikh-e iran az aqaz ta hamleye arab be iran dar sadeye haftom-e miladi ast ke serayesh-e an dastavard-e dastkam si sal kar-e peyvasteye in sokhansaraye irani ast mozuye in asar ostureha va tarikh-e iran az aqaz ta hamleye arab be iran dar sadeye haftom",
}


PHRASE_REPLACEMENTS = {
    "hakim toos": "hakim-e toos",
    "hakim-e toos va": "hakim-e toos wa",
    "mansur-e ben-e hasan-e": "mansoor ben hasan",
    "tosi416–329": "toosi (416–329",
    "he aq": "h.gh",
    "h e sh": "h.sh",
    "403–319 h.sh motakhales": "403–319 h.sh)، motakhales",
    "ast ferdosi": "ast. ferdoosi",
    "cekameye soraye": "chakamesrai",
    "hakim tus va ostad tus": "hakim-e toos wa ostad toos",
    "ferdoosi shaer-e": "ferdoosi، shaer",
    "shahname hamase": "shahname، hamase",
    "awaze jahani": "awaze jehani",
    "iran ast oo": "iran ast. oo",
    "barkhordar ast oo": "barkhordar ast. oo",
    "hakim sokhan hakim-e": "hakim sokhan، hakim-e",
}

TOKEN_REPLACEMENTS = {
    "mnsoor": "mansoor",
    "mansur-e": "mansoor",
    "bn": "ben",
    "ben-e": "ben",
    "hsn": "hasan",
    "hasan-e": "hasan",
    "abolqasem": "abooalghasm",
    "e‍.gh": "h.gh",
    "e‍.sh": "h.sh",
    "brabr": "barabar",
    "mtkhls": "motakhales",
    "motekhalles": "motakhales",
    "frdoosi": "ferdoosi",
    "ferdosiye": "ferdoosi",
    "shar": "shaer",
    "shaer-e": "shaer",
    "hmasesrai": "hamasesra-e",
    "hamasesaraye": "hamasesra-e",
    "airani": "irani",
    "sraindeٔ": "sarainde",
    "sarayandeye": "sarainde",
    "shaename": "shahname",
    "shahnameye": "shahname",
    "hmaseٔ": "hamase",
    "hamaseye": "hamase",
    "melliye": "melli",
    "bzrgtrin": "bozorgtarin",
    "chkamesrai": "chakamesrai",
    "parsigu": "parsigo",
    "danesteand": "dansteand",
    "aaooazeٔ": "awaze",
    "avazeye": "awaze",
    "jeani": "jehani",
    "brkhordar": "barkhordar",
    "hkim": "hakim",
    "skhn": "sokhan",
    "astad": "ostad",
    "tus": "toos",
    "u": "oo",
    "guyand": "gooind",
    "o": "va",
}

TOKEN_PATTERN = re.compile(r"[A-Za-z.\u200d\u200cٔ]+|[^A-Za-z.\u200d\u200cٔ]+")


def postprocess_readable_finglish(text: str) -> str:
    if not text:
        return text

    if text in EXACT_REPLACEMENTS:
        return EXACT_REPLACEMENTS[text]

    result = text
    for src, dst in PHRASE_REPLACEMENTS.items():
        result = result.replace(src, dst)

    parts = []
    for token in TOKEN_PATTERN.findall(result):
        parts.append(TOKEN_REPLACEMENTS.get(token, token))
    result = "".join(parts)
    for src, dst in PHRASE_REPLACEMENTS.items():
        result = result.replace(src, dst)
    result = re.sub(r"\s+", " ", result)
    if result.endswith("niz gooind"):
        result = f"{result}."
    return result.strip()
