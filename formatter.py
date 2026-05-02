def _pada_position(abs_position, p_length):
    p_number = (abs_position // p_length) + 1
    pos_in_p = (abs_position % p_length) + 1
    return (p_number, pos_in_p)

def _format_mismatches(mismatches, p_length):
    lines = []

    for pos, expected, found in mismatches:
        pada, within = _pada_position(pos, p_length)
        lines.append(f"\tPāda {pada}, position {within} - expected {expected}, found {found}")
    
    return lines