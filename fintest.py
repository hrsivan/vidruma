from syllabifier import pipeline
from loader import load_meter_dictionary
from matcher import match_verse
from formatter import format_match_output
from transliterater import devanagari_SLP1

db = load_meter_dictionary("meters.json")

verse_anushtup = "tapaHsvADyAyanirataM tapasvi vAgvidAM varam nAradaM paripapracCa vAlmIkir munipuMgavam"
verse_madalekha = "raMge bAhuvirugRAd daMtIMdrAnmadaleKA lagnABUnpuraSatrO kastUrIrasacarcA "
dn_verse_upendra = "त्वमेव माता च पिता त्वमेव । त्वमेव बन्धुश्च सखा त्वमेव । त्वमेव विद्या द्रविणं त्वमेव । त्वमेव सर्वं मम देव देव ॥"
verse_upendra = devanagari_SLP1(dn_verse_upendra)

def run(input):
    ws, sw = pipeline(input)

    results = match_verse(ws, db)
    print(results[0])
    print(format_match_output(ws, results, sw, 10))
    print()


run(verse_anushtup)