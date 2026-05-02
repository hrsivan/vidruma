import re
from typing import NamedTuple

SHORT_VOWELS = "aiufx"
LONG_VOWELS = "AIUeEoOFX"
CONSONANTS = "kKgGNcCjJYwWqQRtTdDnpPbBmyrlvSzshL"
ANUSVARA = "M"
VISARGA = "H"

short_vowel = set(SHORT_VOWELS)
long_vowel = set(LONG_VOWELS)
vowel = short_vowel | long_vowel
consonant = set(CONSONANTS)
anusvara = ANUSVARA
visarga = VISARGA

_sv = f"[{SHORT_VOWELS}]"
_lv = f"[{LONG_VOWELS}]"
_v = f"[{SHORT_VOWELS}{LONG_VOWELS}]"
_c = f"[{CONSONANTS}]"
_mh = F"[{ANUSVARA}{VISARGA}]"

laghu = rf"^{_c}*{_sv}$"
guru = rf"^{_c}*({_lv}|{_v}({_c}|{_mh})+)$"

class syllable(NamedTuple):
    name: str
    weight: str

# TAKE FORMATTED TEXT, AND CONVERT INTO STRINGS OF PHONEMES
def get_raw(input):
    permitted = vowel | consonant | {anusvara, visarga}
    return [ch for ch in input if ch in permitted]

# GET LIST OF SYLLABLES
def syllabify(phones):
    syllables = []
    current = ""

    i = 0
    n = len(phones)

    while i < n:
        char = phones[i]

        if char in vowel:
            current = current + char
            i = i + 1
            
            # if coda is anusvara or visarga, get it and continue
            if i < n and phones[i] in {anusvara, visarga}:
                current = current + phones[i]
                syllables.append(current)
                i = i + 1
                current = ""
                continue
            
            # find the codic consonant
            constclust = ""
            while i < n and phones[i] in consonant:
                constclust = constclust + phones[i]
                i = i + 1

            current = current + constclust[:-1]
            syllables.append(current)

            current = constclust[-1:]
        
        elif char in consonant:
            current = current + char
            i = i + 1

        else:
            i = i + 1
    
    if current:
        if syllables:
            syllables[-1] = syllables[-1] + current
        else:
            syllables.append(current)

    return syllables

# GET LIST OF TUPLES (STR, WEIGHT)
def get_weights(syllables):
    weights = []

    for s in syllables:
        if re.fullmatch(laghu, s):
            weights.append(syllable(s, 'L'))
        elif re.fullmatch(guru, s):
            weights.append(syllable(s, 'G'))
        else:
            weights.append(syllable(s, 'X'))

    return weights

# TAKES WEIGHT FROM A TUPLE LIST AND RETURNS THE WEIGHTS STRUNG IN A STRING
def get_weight_string(tuple_list):
    weight_list = [w[1] for w in tuple_list]
    return "".join(weight_list)

def pipeline(input):
    raw = get_raw(input)
    syllables = syllabify(raw)
    syllables_weights = get_weights(syllables)
    ws = get_weight_string(syllables_weights)

    return ws, syllables_weights