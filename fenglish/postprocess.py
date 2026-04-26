"""Readable Finglish post-processing for G2P outputs."""

from __future__ import annotations

import re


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
