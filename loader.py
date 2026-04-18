import json
import re

def _validate(entry):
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

        meter["re_p1"] = _to_regex(entry["p1"])
        meter["re_p2"] = _to_regex(entry["p2"])

        meter["spec_p1"] = _specificity(entry["p1"])
        meter["spec_p2"] = _specificity(entry["p2"])

        db.append(meter)
    
    return db