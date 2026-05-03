from syllabifier import pipeline
from loader import load_meter_dictionary
from matcher import match_verse
from formatter import format_match_output
from transliterater import devanagari_SLP1

db = load_meter_dictionary("meters.json")

dn_verse_upendra = "त्वमेव माता च पिता त्वमेव । त्वमेव बन्धुश्च सखा त्वमेव । त्वमेव विद्या द्रविणं त्वमेव । त्वमेव सर्वं मम देव देव ॥"
dn_verse_jagati = "भवन्ति नम्रास्तरवः फलोद्गमैः नवाम्बुभिर्दूरविलम्बिनो घनाः । अनुद्धताः सत्पुरुषाः समृद्धिभिः स्वभाव एवैष परोपकारिणाम् ॥"

verse_anushtup1 = "tapaHsvADyAyanirataM tapasvi vAgvidAM varam nAradaM paripapracCa vAlmIkir munipuMgavam"
verse_anushtup2 = "konvasmin sAmpratam loke guNavAn kaSca vIryavAn dharmajYaSca kftajYaSca satyavAkyo dfQavrataH"
verse_madalekha = "raMge bAhuvirugRAd daMtIMdrAnmadaleKA lagnABUnpuraSatrO kastUrIrasacarcA "
verse_upendra = devanagari_SLP1(dn_verse_upendra)
verse_jagati = devanagari_SLP1(dn_verse_jagati)

def run(input):
    ws, sw = pipeline(input)

    results = match_verse(ws, db)
    print(format_match_output(ws, results, sw, 10))
    print()


run(verse_anushtup2)