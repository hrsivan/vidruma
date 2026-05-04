from syllabifier import syllable
from matcher import MATCH

def _pada_position(abs_position, p_lengths):
    pos = 0
    
    for i, l in enumerate(p_lengths):
        if abs_position < pos + l:
            return i + 1, abs_position - pos + 1
        pos = pos + l

    return None, None

def _build_caret_line(syllables_weights, p_mismatches, begin, end):
    # get the pāda for pāda numbered p_number
    pada_pairs = syllables_weights[begin:end]

    pada = "".join(t.name for t in pada_pairs)

    syllable_start = []
    pos = 0

    for t in pada_pairs:
        syllable_start.append(pos)
        pos = pos + len(t.name)

    mismatch_at = {
        m[0] - begin
        for m in p_mismatches
    }

    carets = [" "] * len(pada)
    for i in mismatch_at:
        start = syllable_start[i]
        length = len(pada_pairs[i].name)
        for j in range(start, start + length):
            carets[j] = "^"

    return pada, "".join(carets)

def _format_mismatches(mismatches, syllables_weights, p_lengths):
    lines = []

    pada_w_abberation = sorted({_pada_position(m[0], p_lengths)[0] for m in mismatches})

    for p_number in pada_w_abberation:
        pos = 0
        for l in p_lengths[:p_number - 1]:
            pos = pos + l

        begin = pos
        end = pos + p_lengths[p_number - 1]

        p_mismatches = [m for m in mismatches if begin <= m[0] < end]

        pada, carets = _build_caret_line(syllables_weights, p_mismatches, begin, end)

        lines.append(f"\tPāda {p_number}:")
        lines.append(f"\t\t{pada}")
        lines.append(f"\t\t{carets}")


        for pos, expected, found in p_mismatches:
            _, within = _pada_position(pos, p_lengths)
            lines.append(f"\tPosition {within} - expected {expected}, found {found}")

        lines.append("")
    
    return "\n".join(lines)

def _format_result(result, syllables_weights):
    lines = []
    
    if result["match_type"] == MATCH.EXACT:
        pass

    elif result["match_type"] == MATCH.POSITIONAL:
        if result["mismatches"]:
            lines.append("\tDeviations from canonical pattern:")
            lines.append(_format_mismatches(result["mismatches"], syllables_weights, result["lengths"]))

    elif result["match_type"] == MATCH.INDEL:
        if result["correction"] is not None:
            op = result["correction"]["operation"]
            pos = result["correction"]["src_pos"] if op == "delete" else result["correction"]["dst_pos"]
            lines.append(f"\tLength anomaly - {op} suggested at position {pos}")
        else:
            lines.append("Length anomaly, multiple edits required to make match perfect.")
        
    return "\n".join(lines)

def _format_verse(result, syllables_weights):
    lines = []
    p_lengths = result['lengths']
    p_yatis = result['yatis']

    lines.append(f"{result['name']}, from the family of {result['family']}.")
    lines.append(f"This is a {result['type']}{result['class']}. It follows the following weight pattern:")
    lines.append(f"\t{result['pattern']}")
    lines.append(f"With the yati-s in place, the verse would look like this:\n")

    verse = []
    pos = 0
    for p_number in range(1, 5):
        begin = pos
        end = pos + p_lengths[p_number - 1]

        pada_pairs = syllables_weights[begin:end]
        yati = set(p_yatis[p_number - 1])

        p = ""
        s = ""
        for i, t in enumerate(pada_pairs):
            width = len(t.name)

            p += t.name
            s += t.weight.ljust(width)
            if i < len(pada_pairs) - 1:
                sep = "-" if i in yati else " "
                p += sep
                s += " " * len(sep)

        verse.append(f"\t\t{p}\n\t\t{s}")
        pos = end
    
    lines.append("\n".join(verse))

    return "\n".join(lines)


def format_match_output(weight_string, results, syllables_weights, gap=4):
    top = results[0]
    output = [f"Weight string: {weight_string}\n"]

    if top["score"] == 100.0:
        perfects = [r for r in results if r["score"] == top["score"]]

        if len(perfects) == 1:
            output.append(f"Identified metre: {top["name"]}")
            output.append("This is an exact match!")
            output.append(_format_verse(top, syllables_weights))

        else:
            output.append(f"There are multiple metres which match perfectly. The difference is made by yati.")

            for i, r in enumerate(perfects, 1):
                output.append(f"\t{i}. {r["name"]:<30}")
                output.append(_format_verse(r, syllables_weights))
                output.append("-"*80)
    
    else:
        competing = [r for r in results if r["score"] >= top["score"] - gap]

        if len(competing) == 1:
            output.append(f"Most likely metre: {top["name"]}\t{top["score"]:.2f}")
            output.append("No close competitors. This is a confident identification.")
            output.append(_format_result(top, syllables_weights))

        else:
            output.append("This is an ambiguous verse. The following are close competitors:\n")
            
            for i, r in enumerate(competing, 1):
                output.append(f"\t{i}. {r["name"]:<30} - {r["score"]:.2f}\t[{r["match_type"].name}]")
                output.append(_format_result(r, syllables_weights))
                output.append("-"*80)
            
    return "\n".join(output)
