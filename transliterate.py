import re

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

def devanagari_SLP1(text):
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