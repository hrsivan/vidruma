from syllabifier import pipeline
from loader import load_meter_dictionary
from matcher import match_verse
from formatter import format_match_output
from transliterater import to_slp1

db = load_meter_dictionary("meters.json")

SAMPLE_VERSES = {
    "1": ("Anuṣṭup (SLP1)",    "tapaHsvADyAyanirataM tapasvi vAgvidAM varam nAradaM paripapracCa vAlmIkir munipuMgavam"),
    "2": ("Anuṣṭup (SLP1)",    "konvasmin sAmpratam loke guNavAn kaSca vIryavAn dharmajYaSca kftajYaSca satyavAkyo dfQavrataH"),
    "3": ("Upendravajrā (DN)", "त्वमेव माता च पिता त्वमेव । त्वमेव बन्धुश्च सखा त्वमेव । त्वमेव विद्या द्रविणं त्वमेव । त्वमेव सर्वं मम देव देव ॥"),
    "4": ("Jagati (DN)",       "भवन्ति नम्रास्तरवः फलोद्गमैः नवाम्बुभिर्दूरविलम्बिनो घनाः । अनुद्धताः सत्पुरुषाः समृद्धिभिः स्वभाव एवैष परोपकारिणाम् ॥"),
    "5": ("Mādalekhā (SLP1)", "raMge bAhuvirugRAd daMtIMdrAnmadaleKA lagnABUnpuraSatrO kastUrIrasacarcA"),
    "6": ("Anuṣṭup (IAST)", "vāgarthāviva sampraktau vāgartha pratipattaye jagataḥpitarau vande pārvatiparameśvarau "),
    "7": ("Anuṣṭup (IAST)", "vāgarthāviva sampratau vāgartha pratipattaye jagataḥpitarau vande pārvatiparameśvarau "),
    "8": ("Mandākrāntā (DN) Hindi", "बैठी खिन्ना यक दिवस वे गेह में थीं अकेली। आँसू आके दृग-युगल में थे धरा को भिगोते॥ आई धीरे इस सदन में पुष्प-सद्गन्ध को ले। प्रातःवाली सुपवन इसी काल वातायनों से॥ "),
    "9": ("Mattebhavikrīḍitam (IAST) Telugu", "ala vaikuṃṭha puraṃbulo nagarilo nā mūla saudhaṃbu dā pala maṃdāra vanāṃta rāmṛta saraḥ prāṃteṃdu kāṃtopalotpala paryaṃka ramāvinodi yagu nāpanna prasannuṃḍu vi hvala nāgeṃdramu pāhi pāhi yanam̐ guyyāliṃci saṃraṃbhi yai")
}

def run(raw_input):
    slp1    = to_slp1(raw_input)
    ws, sw  = pipeline(slp1)
    results = match_verse(ws, db)
    print(format_match_output(ws, results, sw))
    print()

def print_menu():
    print("=" * 60)
    print("           VIDRUMA — Sanskrit Metre Identifier")
    print("=" * 60)
    print("\nOptions:")
    print("  [1-9]  Run a sample verse")
    print("  [i]    Enter your own verse")
    print("  [q]    Quit")
    print()

def main():
    print_menu()
    while True:
        choice = input("Choice: ").strip().lower()
        print()

        if choice == 'q':
            print("Closing Vidruma.")
            break

        elif choice in SAMPLE_VERSES:
            label, verse = SAMPLE_VERSES[choice]
            print(f"Running sample: {label}")
            print(f"Input: {verse}\n")
            run(verse)

        elif choice == 'i':
            verse = input(f"Enter your verse: ")
            if verse.strip():
                run(verse)
            else:
                print("Empty input. Please try again.\n")

        else:
            print("Invalid choice. Please enter 1-5, i, or q.\n")

if __name__ == "__main__":
    main()