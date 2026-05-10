def polynomial_hash(s, base=256, modulus=101):
    """Compute polynomial hash of a string."""
    n = len(s)
    hash_value = 0

    for i, char in enumerate(s):
        power_of_base = pow(base, n - i - 1) % modulus
        hash_value = (hash_value + ord(char) * power_of_base) % modulus

    return hash_value

def rabin_karp_search(text, pattern):
    """Search for pattern in text using Rabin-Karp algorithm."""
    if not pattern or not text:
        return -1
    
    pattern_length = len(pattern)
    text_length = len(text)

    base = 256 
    modulus = 101  

    pattern_hash = polynomial_hash(pattern, base, modulus)
    current_window_hash = polynomial_hash(text[:pattern_length], base, modulus)

    h_multiplier = pow(base, pattern_length - 1) % modulus

    for i in range(text_length - pattern_length + 1):
        if pattern_hash == current_window_hash:
            if text[i:i+pattern_length] == pattern:
                return i

        if i < text_length - pattern_length:
            current_window_hash = (current_window_hash - ord(text[i]) * h_multiplier) % modulus
            current_window_hash = (current_window_hash * base + ord(text[i + pattern_length])) % modulus
            if current_window_hash < 0:
                current_window_hash += modulus

    return -1
