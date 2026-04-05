import re
from typing import NamedTuple

short_vowel = set("aiufx")
long_vowel = set("AIUeEoOFX")
vowel = short_vowel | long_vowel
consonant = set("kKgGNcCjJYwWqQRtTdDnpPbBmyrlvSzshL")
anusvara = "M"
visarga = "H"

_anyvowel = r"[aAiIuUfFxXeEoO]"
_anyconsonant = r"[kKgGNcCjJYwWqQRtTdDnpPbBmyrlvSzshL]"
_anuvisa = r"[MH]"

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

# PLEASE ADD THIS FUNCTION
def get_weights(syllables):
    # syllables is a list of strings.
    # idea: to use regex, and generate a list of named tuples named something [(syllable, weight)] 
    # use defined regexes in lines 11 to 13
    pass

# TAKES WEIGHT FROM A TUPLE LIST AND RETURNS THE WEIGHTS STRUNG IN A STRING
def get_weight_string(tuple_list):
    weight_list = [w[1] for w in tuple_list]
    return "".join(weight_list)