import re
import unicodedata

# DEVANAGARI TO SLP1

VOWELS = {
    'अ':'a', 'आ':'A', 'इ':'i', 'ई':'I', 'उ':'u', 'ऊ':'U',
    'ऋ':'f', 'ॠ':'F', 'ऌ':'x', 'ॡ':'X',
    'ए':'e', 'ऐ':'E', 'ओ':'o', 'औ':'O'
}

CONSONANTS = {
    'क':'k', 'ख':'K', 'ग':'g', 'घ':'G', 'ङ':'N', 
    'च':'c', 'छ':'C', 'ज':'j', 'झ':'J', 'ञ':'Y',
    'ट':'w', 'ठ':'W', 'ड':'q', 'ढ':'Q', 'ण':'R',
    'त':'t', 'थ':'T', 'द':'d', 'ध':'D', 'न':'n',
    'प':'p', 'फ':'P', 'ब':'b', 'भ':'B', 'म':'m',
    'य':'y', 'र':'r', 'ल':'l', 'व':'v', 
    'श':'S', 'ष':'z', 'स':'s', 'ह':'h',
    'ळ': 'L'
}

MATRA_S = {
    'ा':'A', 'ि':'i', 'ी':'I', 'ु':'u', 'ू':'U',
    'ृ':'f', 'ॄ':'F', 'ॢ':'x', 'ॣ':'X',
    'े':'e', 'ै':'E', 'ो':'o', 'ौ':'O'
}

BINDU_S_AVAGRAHA = {
    'ऽ':"'", 'ं':'M', 'ँ':'~', 'ः':'H'
}

HALANTYA = '्'

PUNCT_NUMS = {
    'ॐ':'oM', ' ':' ', '।':'.', '॥':'.', '?':'?', '!':'!', ':':':', ';':';', ',':',',
    '०':'0', '१':'1', '२':'2', '३':'3', '४':'4', '५':'5', '६':'6', '७':'7', '८':'8', '९':'9'
}

def _devanagari_slp1(text):
    text = unicodedata.normalize('NFC', text)
    
    chars = [ch for ch in text]
    
    n = len(chars)
    output = ""
    
    for i in range(n):
        if chars[i] in CONSONANTS:
            if i + 1 < n:
                if (chars[i + 1] in CONSONANTS) or (chars[i + 1] in BINDU_S_AVAGRAHA) or (chars[i + 1] in PUNCT_NUMS):
                    output += CONSONANTS[chars[i]] + 'a'
                else:
                    output += CONSONANTS[chars[i]]
        elif chars[i] == HALANTYA:
            output
        elif chars[i] in MATRA_S:
            output += MATRA_S[chars[i]]
        elif chars[i] in BINDU_S_AVAGRAHA:
            output += BINDU_S_AVAGRAHA[chars[i]]
        elif chars[i] in VOWELS:
            output += VOWELS[chars[i]]
        elif chars[i] in PUNCT_NUMS:
            output += PUNCT_NUMS[chars[i]]
        else:
            output
            
    return output

IAST_TO_SLP1 = [
    ('kh', 'K'), ('gh', 'G'), ('ch', 'C'), ('jh', 'J'),
    ('ṭh', 'W'), ('ḍh', 'Q'), ('th', 'T'), ('dh', 'D'),
    ('ph', 'p'), ('bh', 'B'),

    ('k', 'k'), ('g', 'g'), ('ṅ', 'N'),
    ('c', 'c'), ('j', 'j'), ('ñ', 'Y'),
    ('ṭ', 'w'), ('ḍ', 'q'), ('ṇ', 'R'),
    ('t', 't'), ('d', 'd'), ('n', 'n'),
    ('p', 'p'), ('b', 'b'), ('m', 'm'),
    ('y', 'y'), ('r', 'r'), ('l', 'l'), ('v', 'v'),
    ('ś', 'S'), ('ṣ', 'z'), ('s', 's'), ('h', 'h'),
    ('ḷ', 'x'), ('ḹ', 'X'),

    ('ā', 'A'), ('ī', 'I'), ('ū', 'U'), ('ṝ', 'F'), ('ṛ', 'f'),

    ('a', 'a'), ('i', 'i'), ('u', 'u'),
    ('e', 'e'), ('ai', 'E'), ('o', 'o'), ('au', 'O'),

    ('ṃ', 'M'), ('ḥ', 'H'),
    ('ḻ', 'L'),

    ('।', '.'), ('॥', '.'), ('OM', 'oM')
]

def _iast_slp1(text):
    text = unicodedata.normalize('NFC', text)
    pattern = '|'.join(
        re.escape(iast) 
        for iast, _ in sorted(IAST_TO_SLP1, key=lambda x: len(x[0]), reverse=True)
    )
    lookup = {iast: slp1 for iast, slp1 in IAST_TO_SLP1}
    return re.sub(pattern, lambda m: lookup.get(m.group(0), m.group(0)), text)

_DEVANAGARI_RE = re.compile(r'[\u0900-\u097F]')
_IAST_RE = re.compile(r'[āīūṛṝḷḹśṣṭḍṇñṅṃḥ]', re.IGNORECASE)

def _detect_encoding(text):
    if _DEVANAGARI_RE.search(text):
        return 'devanagari'
    if _IAST_RE.search(text):
        return 'iast'
    return 'slp1'

def to_slp1(text):
    encoding = _detect_encoding(text)

    if encoding == 'devanagari':
        return _devanagari_slp1(text)
    elif encoding == 'iast':
        return _iast_slp1(text)
    else:
        return text
    