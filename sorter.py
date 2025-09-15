BULKY_VOL = 1_000_000
BULKY_DIM = 150
HEAVY_KG = 20

def sort(width, height, length, mass) -> str:
    w, h, l, m = float(width), float(height), float(length), float(mass)
    if any(x < 0 for x in (w, h, l, m)):
        raise ValueError("Inputs must be non-negative.")

    volume = w * h * l
    bulky = True if (volume >= BULKY_VOL or max(w, h, l) >= BULKY_DIM) else False
    heavy = m >= HEAVY_KG

    return "REJECTED" if bulky and heavy else ("SPECIAL" if bulky or heavy else "STANDARD")
