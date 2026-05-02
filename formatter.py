from syllabifier import syllable
from matcher import MATCH

def _pada_position(abs_position, p_length):
    p_number = (abs_position // p_length) + 1
    pos_in_p = (abs_position % p_length) + 1
    return (p_number, pos_in_p)

def _build_caret_line(syllables_weights, mismatches, p_length, p_number):
    # get syllables for pāda numbered p_number
    begin = (p_number - 1) * p_length
    end = p_number * p_length
    pada_pairs = syllables_weights[begin:end]

    pada = "".join(t.name for t in pada_pairs)

    syllable_start = []
    pos = 0
    for t in pada_pairs:
        syllable_start.append(pos)
        pos = pos + len(t.name)

    mismatchat = {
        m[0] % p_length
        for m in mismatches
        if m[0] // p_length == p_number - 1
    }

    carets = [" "] * len(pada)
    for i in mismatchat:
        start = syllable_start[i]
        length = len(pada_pairs[i].name)
        for j in range(start, start + length):
            carets[j] = "^"

    return pada, "".join(carets)

def _format_mismatches(mismatches, syllables_weights, p_length):
    lines = []

    pada_w_abberation = sorted({m[0] // p_length + 1 for m in mismatches})

    for pada_i in pada_w_abberation:
        pada, carets = _build_caret_line(syllables_weights, mismatches, p_length, pada_i)
        lines.append(f"\tPāda {pada_i}:")
        lines.append(f"\t\t{pada}")
        lines.append(f"\t\t{carets}")

        pada_mismatches = [m for m in mismatches if m[0] // p_length + 1 == pada_i]

        for pos, expected, found in pada_mismatches:
            _, within = _pada_position(pos, p_length)
            lines.append(f"\tPosition {within} - expected {expected}, found {found}")

        lines.append("")
    
    return "\n".join(lines)

def _format_result(result, syllables_weights, p_length):
    lines = []

    if result["match_type"] == MATCH.EXACT:
        pass

    elif result["match_type"] == MATCH.POSITIONAL:
        if result["mismatches"]:
            lines.append("\tDeviations from canonical pattern:")
            lines.append(_format_mismatches(result["mismatches"], syllables_weights, p_length))

    elif result["match_type"] == MATCH.INDEL:
        if result["correction"] is not None:
            op = result["correction"]["operation"]
            pos = result["correction"]["src_pos"] if op == "delete" else result["correction"]["dst_pos"]
            lines.append(f"\tLength anomaly - {op} suggested at position {pos}")
        else:
            lines.append("Length anomaly, multiple edits required to make match perfect.")
        
    return "\n".join(lines)

def format_match_output(weight_string, results, syllables_weights, gap=5):
    top_score = results[0]["score"]
    top_type = results[0]["match_type"]
    p_length = results[0]["length"]
    output = [f"Weight string: {weight_string}\n"]

    if top_score == 100.0:
        top = results[0]
        output.append(f"Identified metre: {top["name"]}")
        output.append("This is an exact match!")
    
    else:
        ### CLEAN THIS UP. Handle =1 case better
        competing = [r for r in results if r["score"] >= top_score - gap]

        if len(competing) == 1:
            output.append(f"Most likely metre: {results[0]["name"]}\t{top_score:.2f}")
            output.append("No close competitors. This is a confident identification.")
            output.append(_format_result(results[0], syllables_weights, results[0]["length"]))

        else:
            output.append("This is an ambiguous verse. The following are close competitors:\n")
            
            for i, r in enumerate(competing, 1):
                output.append(f"\t{i}. {r["name"]:<30} - {r["score"]:.2f}\t[{r["match_type"].name}]")
                output.append(_format_result(r, syllables_weights, r["length"]))
                output.append("-"*50)
            
    return "\n".join(output)
                