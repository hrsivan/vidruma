import re

VOWELS = {
    'अ':'a', 'आ':'A', 'इ':'i', 'ई':'I', 'उ':'u', 'ऊ':'U', 'ऋ':'q', 'ॠ':'Q', 'ऌ':'L', 'ॡ':'LV',
    'ए':'e', 'ऐ':'E', 'ओ':'o', 'औ':'O', 
}

CONSONANTS = {
    'क':'k', 'ख':'K', 'ग':'g', 'घ':'G', 'ङ':'f', 
    'च':'c', 'छ':'C', 'ज':'j', 'झ':'J', 'ञ':'F',
    'ट':'t', 'ठ':'T', 'ड':'d', 'ढ':'D', 'ण':'N',
    'त':'w', 'थ':'W', 'द':'x', 'ध':'X', 'न':'n',
    'प':'p', 'फ':'P', 'ब':'b', 'भ':'B', 'म':'m',
    'य':'y', 'र':'r', 'ल':'l', 'व':'v', 
    'श':'S', 'ष':'R', 'स':'s', 'ह':'h'
}

MATRA_S = {
    'ा':'A', 'ि':'i', 'ी':'I', 'ु':'u', 'ू':'U', 'ृ':'q', 'ॄ':'Q', 'ॢ':'L', 'ॣ':'LV',
    'े':'e', 'ै':'E', 'ो':'o', 'ौ':'O'
}

BINDU_S_AVAGRAHA = {
    'ऽ':'Z', 'ं':'M', 'ँ':'z', 'ः':'H'
}

HALANTYA = '्'

PUNCT_NUMS = {
    'ॐ':'oM', ' ':' ', '।':'.', '॥':'.', '?':'?', '!':'!', ':':':', ';':';', ',':',',
    '०':'0', '१':'1', '२':'2', '३':'3', '४':'4', '५':'5', '६':'6', '७':'7', '८':'8', '९':'9'
}

def devanagari_WX(text):
    chars = [ch for ch in text]
    # print(chars)
    n = len(chars)
    output = ""
    
    for i in range(n):
        if chars[i] in CONSONANTS:
            if i + 1 < n:
                if chars[i + 1] in CONSONANTS or chars[i + 1] in BINDU_S_AVAGRAHA or chars[i + 1] in PUNCT_NUMS:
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

print(devanagari_WX("स्वस्ति प्रजाभ्यः परिपालयन्तां न्याय्येन मार्गेण महीं महीशाः"))