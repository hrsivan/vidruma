from syllabifier import pipeline
from loader import load_meter_dictionary
from matcher import match_verse
from formatter import format_match_output

db = load_meter_dictionary("meterscopy.json")

verse_anushtup = "tapaHsvADyAyanirataM tapasvi vAgvidAM varam nAradaM paripapracCa vAlmIkir munipuMgavam"
verse_madalekha = "raMge bAhuvirugRAd daMtIMdrAnmadaleKA lagnABUnpuraSatrO kastUrIrasacarcA "

def run(input):
    ws, sw = pipeline(input)

    results = match_verse(ws, db)
    print(format_match_output(ws, results, sw, 100))
    print()

run(verse_anushtup)