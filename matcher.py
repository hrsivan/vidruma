from rapidfuzz import distance

def scorer(weight_string, p_prime, **kwargs):
    # if unequal lengths, use indel score
    if len(weight_string) != len(p_prime):
        max_len = max(len(weight_string), len(p_prime))
        indel_dist = distance.Indel.distance(weight_string, p_prime)
        return ((1 - indel_dist / max_len) * 100, "unequal")
    
    # if equal lenght, do a position by position match
    matches = 0
    for ws, pat in zip(weight_string, p_prime):
        if pat == '.' or pat == ws:
            matches += 1
    
    return ((matches / len(p_prime)) * 100, "equal")

def _evaluate_entry(weight_string, entry):
    p_prime = entry["p_prime"]

    score, branch = scorer(weight_string, p_prime)

    if branch == "unequal":
        match_type = "indel"
        mismatches = None
    elif score == 100.00:
        match_type = "exact"
        mismatches = []
    else:
        match_type = "positional"
        mismatches = []
        for i, (ws, pat) in enumerate(zip(weight_string, p_prime)):
            if pat != '.' and pat != ws:
                mismatches.append((i, pat, ws))

    pada_len = entry["length"]

    if branch == "equal":
        pass