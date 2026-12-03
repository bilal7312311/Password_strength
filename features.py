"""Feature extraction - identical to the one used when the model was trained in Colab."""
import math
from collections import Counter


def _entropy(s):
    c, n = Counter(s), len(s)
    return -sum(v / n * math.log2(v / n) for v in c.values())


def _seq_run(s):
    """Longest run of identical / consecutive ascending / descending characters."""
    best = cur = 1
    prev_d = None
    for i in range(1, len(s)):
        d = ord(s[i]) - ord(s[i - 1])
        if i > 1 and d == prev_d and d in (-1, 0, 1):
            cur += 1
        else:
            cur = 2 if d in (-1, 0, 1) else 1
        prev_d = d
        best = max(best, cur)
    return best if len(s) > 1 else 1


def extract_features(pw):
    L = len(pw)
    up = sum(c.isupper() for c in pw)
    lo = sum(c.islower() for c in pw)
    di = sum(c.isdigit() for c in pw)
    sp = L - up - lo - di
    return {
        "length": L,
        "n_upper": up, "n_lower": lo, "n_digit": di, "n_special": sp,
        "ratio_upper": up / L, "ratio_lower": lo / L,
        "ratio_digit": di / L, "ratio_special": sp / L,
        "n_unique_chars": len(set(pw)),
        "unique_ratio": len(set(pw)) / L,
        "n_char_classes": int(up > 0) + int(lo > 0) + int(di > 0) + int(sp > 0),
        "entropy": _entropy(pw),
        "starts_with_digit": int(pw[0].isdigit()),
        "ends_with_digit": int(pw[-1].isdigit()),
        "longest_seq_run": _seq_run(pw),
    }
