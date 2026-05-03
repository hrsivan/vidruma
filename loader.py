import json
import re

def _validate(entry):   # this will change depending on class!!
    required = ["name", "class", "length", "type", "p1"]

    for field in required:
        if field not in entry:
            raise ValueError(f"{entry.get('name', '?')}: missing field '{field}'")
        
    valid_chars = set("GL.")

    if entry["class"] == "varṇavṛtta":
        if entry["type"] == "sama":    
                if len(entry["p1"]) != entry["length"]:
                    raise ValueError(f"{entry['name']}: {entry['p1']} length mismatch")
                if not all(ch in valid_chars for ch in entry["p1"]):
                    raise ValueError(f"{entry['name']}: {entry['p1']} contains invalid characters")
            
        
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


        if meter["class"] == "varṇavṛtta" or meter["class"] == "śloka":
            if meter["type"] == "sama":
                p1 = meter["p1"][:-1] + '.'
                p_prime = p1 * 4
                
                lengths = [meter["length"]] * 4
                if "yati" not in meter:
                    yatis = [[]] * 4
                else:
                    yatis = [meter["yati"]] * 4

            elif meter["type"] == "ardhasama":
                p1 = meter["p1"][:-1] + '.'
                p2 = meter["p2"][:-1] + '.'
                p_prime = (p1 + p2) * 2

                lengths = meter["length"] * 2
                if "yati" not in meter:
                    yatis = [[]] * 4
                else:
                    yatis = [meter["yati"]] * 2

            else: # add other types, viṣama etc
                print(f"THIS IS UNACCOUNTED FOR: {meter["name"]}")
        # add mātravṛtta-s

        # p_prime = P'. repstar = regex compiled pstar string
        meter["p_prime"] = p_prime
        meter["rep_prime"] = _to_regex(p_prime)
        meter["specp_prime"] = _specificity(p_prime)

        meter["lengths"] = lengths
        meter["yatis"] = yatis

        db.append(meter)
    
    return db