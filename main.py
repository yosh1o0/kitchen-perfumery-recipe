import os

# Weights in grams; must sum to TOTAL_GRAMS. "10%" = 10% dilution.
INGREDIENTS = [
    ("perfumer's alcohol 96%", 24.0),
    ("blackcurrant 10%", 0.6),
    ("pear accord", 1.2),
    ("iris 10%", 1.5),
    ("jasmine 10%", 0.9),
    ("orange blossom 10%", 0.6),
    ("praline accord", 1.8),
    ("vanilla 10%", 1.2),
    ("patchouli 10%", 0.9),
    ("tonka bean 10%", 0.9),
    ("dipropylene glycol", 6.4),
]
TOTAL_GRAMS = 40.0


def build_text():
    lines = [
        "KITCHEN PERFUMERY (inspired-by La Vie Est Belle)",
        "Top blackcurrant/pear; heart iris/jasmine/orange blossom;",
        "base praline/vanilla/patchouli/tonka.",
        f"{TOTAL_GRAMS:.1f} g total; 10% = 10% dilution",
    ]
    lines += [f"- {name} {grams:.1f} g" for name, grams in INGREDIENTS]
    lines += [
        "Method: weigh base, heart, top into glass; add glycol,",
        "swirl, add alcohol; cap, shake 30s, label date/weight.",
        "Macerate 3-4 weeks cool/dark, shake every few days;",
        "chill overnight, coffee-filter if cloudy, bottle.",
        "Safety: patch-test inner elbow, wait 24h; keep from flame,",
        "do not ingest; stop if irritation. Home blend,",
        "not the branded product.",
    ]
    return "\n".join(lines) + "\n"


def main():
    assert abs(sum(g for _, g in INGREDIENTS) - TOTAL_GRAMS) < 1e-9
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(build_text())


if __name__ == "__main__":
    main()
