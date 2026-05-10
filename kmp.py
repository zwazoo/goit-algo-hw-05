# Knuth–Morris–Pratt algorithm
def compute_lps(pattern):
    """Compute the longest proper prefix which is also a suffix (LPS) array."""
    lps = [0] * len(pattern)
    length = 0
    i = 1

    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1

    return lps

def kmp_search(text, pattern):
    """Search for pattern in text using Knuth-Morris-Pratt algorithm."""
    if not pattern or not text:
        return -1
    
    pattern_length = len(pattern)
    text_length = len(text)

    lps = compute_lps(pattern)

    text_index = pattern_index = 0

    while text_index < text_length:
        if pattern[pattern_index] == text[text_index]:
            text_index += 1
            pattern_index += 1
        elif pattern_index != 0:
            pattern_index = lps[pattern_index - 1]
        else:
            text_index += 1

        if pattern_index == pattern_length:
            return text_index - pattern_index

    return -1

