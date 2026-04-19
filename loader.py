import json
import re

def _validate(entry):   # this will change depending on class!!
    required = ["family", "name", "class", "length", "type", "p1", "p2"]

    for field in required:
        if field not in entry:
            raise ValueError(f"{entry.get('name', '?')}: missing field '{field}'")
        
    valid_chars = set("GL.")

    for pattern in ["p1", "p2"]:
        if len(entry[pattern]) != entry["length"]:
            raise ValueError(f"{entry['name']}: {pattern} length mismatch")
        if not all(ch in valid_chars for ch in entry[pattern]):
            raise ValueError(f"{entry['name']}: {pattern} contains invalid characters")
        
def _to_regex(pattern):
    regex_str = ""

    for ch in pattern:
        if ch == 'G':
            regex_str += "G"
        elif ch == 'L':
            regex_str += "L"
        elif ch == '.':
            regex_str += "[GL]"
    
    return re.compile(regex_str)
    # return re.compile("^" + regex_str + "$")

def _specificity(pattern):
    fixed = sum(1 for ch in pattern if ch in "GL")
    return fixed / len(pattern)

def load_meter_dictionary(filepath):
    with open(filepath) as f:
        raw = json.load(f)

    db = []
    for entry in raw:
        _validate(entry)

        meter = dict(entry)

        if meter["class"] == "akṣaravṛtta":
            if meter["type"] == "ardhasama":
                p_prime = (meter["p1"] + meter["p2"]) * 2
            else: # add other types, sama, viṣama etc
                pass
        # add mātravṛtta-s

        # p_prime = P'. repstar = regex compiled pstar string
        meter["p_prime"] = p_prime
        meter["rep_prime"] = _to_regex(p_prime)
        meter["specp_prime"] = _specificity(p_prime)

        db.append(meter)
    
    return db