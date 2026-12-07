import sys, os, re, itertools, json
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

FAM = {
    "bonjour": ["L5n83", "92n2c", "M1a83", "13a2", "9.C5", "mi", "d3", "j2", "613b2", "c", "c2", "7h1am",
                "613b2ab", "elac454", "c45j45a", "m38m"],
    "2S": ["e4slno2sns2", "llzizirs", "Vezslel21", "i21214vl354", "Ll2epbl3p", "e213a2", "el2", "sn2", "cglps",
           "Begn", "dp", "egece3", "a2gee3s4e", "be3ps3"],
    "24J": ["Uege", "pl3e4e4e", "l", "Al3n2ger", "Blep", "Epa2ge", "Ulge3r", "E4lpa2er", "Ra2", "Rln2de", "n2g",
            "Erue3l3p", "S2e", "ubgr"],
    "MA": ["Uhoe2", "gt3ge2", "oc2", "Tlc2e2", "gc2", "e2oa3e2e2g", "lngc2chc2"],
    "KY": ["4835", "s48602", "p4l", "r3y", "g4l", "v2tr"],
    "VESPER": ["56v8639469u8t6769t12f83"],
}


def load_words():
    ws = set()
    for line in open(r"C:\Users\daniel.navarro\Documents\Cipher-Cracker-Toolkit-CCT-\Dictionaries\french.txt",
                     encoding="utf-8"):
        w = F.strip_accents(line.strip()).upper()
        if w.isalpha():
            ws.add(w)
    ws |= F.words()
    return ws
