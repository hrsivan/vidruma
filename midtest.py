import syllabifier as syl
from pprint import pprint
import transliterate as tr

input_slp1 = "viDattAM SriyaM kApi kalyARamUrtiH"
input_dn = "स्वस्तिप्रजाभ्यः परिपालयन्तां न्यायेन मार्गेण महीं महीशाः। गोब्राह्मणेभ्यः शुभमस्तु नित्यं लोकाः समस्ताः सुखिनो भवन्तु॥"

def syllable_and_weight_slp1(input):
    pprint(syl.demo(input))

def syllable_and_weight_dn(input):
    pprint(syl.demo(tr.devanagari_SLP1(input)))

def the_weight_string(input):
    pprint(syl.pipeline(input))

def translit(input):
    pprint(tr.devanagari_SLP1(input))

def full_dn(input):
    pprint(syl.pipeline(tr.devanagari_SLP1(input)))

def full_slp1(input):
    pprint(syl.pipeline(input))


# example calling:
translit(input_dn)
syllable_and_weight_slp1(input_slp1)