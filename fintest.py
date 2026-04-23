from syllabifier import pipeline
from loader import load_meter_dictionary
from matcher import match_verse

db = load_meter_dictionary("meters.json")

verse_anushtup = "tapaHsvADyAyanirataM tapasvi vAgvidAM varam nAradaM paripapracCa vAlmIkir munipuMgavam"
verse_madalekha = "raMge bAhuvirugRAd daMtIMdrAnmadaleKA lagnABUnpuraSatrO kastUrIrasacarcA "
ws = pipeline(verse_madalekha)
print(ws)

results = match_verse(ws, db)

for r in results:
    print(r["name"], r["score"], r["match_type"], r["mismatches"])