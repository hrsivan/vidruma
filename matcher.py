from rapidfuzz.distance import Indel
from enum import Enum

MATCH = Enum('MATCH', [('EXACT', 0), ('POSITIONAL', 1), ('INDEL', 2)])

def _compare_unequal(weight_string, p_prime):
    max_len = max(len(weight_string), len(p_prime))
    indel_dist = Indel.distance(weight_string, p_prime)
    
    return ((1 - indel_dist / max_len) * 100, len(p_prime) - len(weight_string))

def _compare_equal(weight_string, p_prime):
    matches = 0
    for ws, pat in zip(weight_string, p_prime):
        if pat == '.' or pat == ws:
            matches += 1
    
    return ((matches / len(p_prime)) * 100, 0)

def scorer(weight_string, p_prime, **kwargs):
    # if unequal lengths, use indel score
    if len(weight_string) != len(p_prime):
        return _compare_unequal(weight_string, p_prime)
    
    return _compare_equal(weight_string, p_prime)
    
def _evaluate_entry(weight_string, entry):
    p_prime = entry["p_prime"]

    score, len_diff = scorer(weight_string, p_prime)

    mismatches = None
    correction = None

    if len_diff == 0:
        mismatches = []

        if score < 100:
            for i, (ws, pat) in enumerate(zip(weight_string, p_prime)):
                if pat != '.' and pat != ws:
                    mismatches.append((i, pat, ws))
            
            match_type = MATCH.POSITIONAL
        elif score == 100:
            match_type = MATCH.EXACT
    
    elif len_diff != 0:
        match_type = MATCH.INDEL

        if abs(len_diff) == 1:
            operations = Indel.editops(weight_string, p_prime)

            if len(operations) == 1:
                correction = {
                    "operation": operations[0][0],
                    "src_pos": operations[0][1],
                    "dst_pos": operations[0][2] 
                }

    result = {
        "name":         entry["name"],
        "family":       entry.get("family"),
        "class":        entry["class"],
        "type":         entry["type"],
        "lengths":      entry["lengths"],
        "pattern":      entry["p_prime"],
        "yatis":        entry["yatis"],
        "score":        score,
        "match_type":   match_type,
        "mismatches":   mismatches,
        "specficity":   entry["specp_prime"],
        "correction":   correction
    }

    return result

def match_verse(weight_string, meter_db, cutoff=0):
    results = [_evaluate_entry(weight_string, entry) for entry in meter_db]
    results = [r for r in results if r["score"] >= cutoff]
    results.sort(key=lambda r: r["score"], reverse=True)

    return results