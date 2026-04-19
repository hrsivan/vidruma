from syllabifier import pipeline
from loader import load_meter_dictionary
from matcher import match_verse

db = load_meter_dictionary("meters.json")

verse = "tapaHsvADyAyanirataM tapasvi vAgvidAM varam nAradaM paripapracCa vAlmIkir munipuMgavam"
ws = pipeline(verse)
print(ws)

results = match_verse(ws, db)

for r in results:
    print(r["name"], r["score"], r["match_type"], r["mismatches"])