# password_utils.py
import string
import secrets
from dataclasses import dataclass
from typing import List, Tuple

AMBIGUOUS = set("il1Lo0O")

@dataclass
class Options:
    length: int = 16
    use_lower: bool = True
    use_upper: bool = True
    use_digits: bool = True
    use_symbols: bool = True
    exclude_chars: str = ""
    avoid_ambiguous: bool = True
    ensure_each_selected_type: bool = True
    count: int = 1  # generate multiple passwords

def _build_charset(opts: Options) -> Tuple[str, List[Tuple[str, str]]]:
    """Return final charset string and list of (label, charset) for selected types."""
    parts = []
    chosen_sets = []
    if opts.use_lower:
        s = string.ascii_lowercase
        chosen_sets.append(("lower", s))
    if opts.use_upper:
        s = string.ascii_uppercase
        chosen_sets.append(("upper", s))
    if opts.use_digits:
        s = string.digits
        chosen_sets.append(("digits", s))
    if opts.use_symbols:
        # remove space from punctuation for usability
        s = ''.join(ch for ch in string.punctuation if ch != ' ')
        chosen_sets.append(("symbols", s))

    # Combine and apply exclusions
    combined = ''.join(cs for _label, cs in chosen_sets for cs in cs)  # placeholder wrong — fix below
    # Build combined properly:
    combined = ''.join(cs for (_label, cs) in chosen_sets)

    # Remove ambiguous characters if requested
    if opts.avoid_ambiguous:
        combined = ''.join(ch for ch in combined if ch not in AMBIGUOUS)

    # Remove excluded characters
    if opts.exclude_chars:
        exclude = set(opts.exclude_chars)
        combined = ''.join(ch for ch in combined if ch not in exclude)

    return combined, chosen_sets

def generate_password(opts: Options) -> List[str]:
    """Generate one or more secure passwords according to options.
       Returns list of passwords of length opts.count."""
    if opts.length < 4:
        raise ValueError("Minimum password length is 4 for security reasons.")
    if opts.count < 1 or opts.count > 50:
        raise ValueError("Count must be between 1 and 50.")

    final_charset, chosen_sets = _build_charset(opts)
    if not final_charset:
        raise ValueError("Final character set is empty. Enable some character types or remove exclude characters.")

    passwords = []
    for _ in range(opts.count):
        # If ensuring at least one char from each selected type, reserve slots
        if opts.ensure_each_selected_type and chosen_sets:
            if opts.length < len(chosen_sets):
                raise ValueError(f"Length {opts.length} too small to include one char from each selected type ({len(chosen_sets)}).")
            # pick one from each chosen set
            pw_chars = [secrets.choice(''.join(ch for ch in cs if (not opts.avoid_ambiguous or ch not in AMBIGUOUS)
                                                 and ch not in set(opts.exclude_chars))) for (_label, cs) in chosen_sets]
            # Fill remaining
            remaining = opts.length - len(pw_chars)
            for _ in range(remaining):
                pw_chars.append(secrets.choice(final_charset))
            # Shuffle securely
            secrets.SystemRandom().shuffle(pw_chars)
            passwords.append(''.join(pw_chars))
        else:
            passwords.append(''.join(secrets.choice(final_charset) for _ in range(opts.length)))
    return passwords

def estimate_strength(pw: str) -> str:
    """Rough estimate: Weak / Moderate / Strong based on entropy heuristic."""
    # Estimate entropy bits ~ length * log2(unique_charset_size)
    unique_charset = set(pw)
    charset_size = len(unique_charset)
    # fallback: approximate by categories present
    categories = 0
    if any(c.islower() for c in pw): categories += 26
    if any(c.isupper() for c in pw): categories += 26
    if any(c.isdigit() for c in pw): categories += 10
    if any(not c.isalnum() for c in pw): categories += 32
    if categories == 0:
        categories = max(2, charset_size)

    import math
    entropy = len(pw) * math.log2(categories)
    if entropy < 40:
        return "Weak"
    if entropy < 80:
        return "Moderate"
    return "Strong"
