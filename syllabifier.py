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

            if(len(constclust) > 1):
                current = current + constclust[0:1]
                syllables.append(current)
                current = constclust[1:]
            else:
                syllables.append(current)
                current = constclust
        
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

print(syllabify(get_raw("vAgarTAviva saMpfktO vAgarTapratipattaye | jagataH pitarO vande pArvatIparameSvarO ||")))
