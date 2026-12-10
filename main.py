"""Sauvage at Home: One DIY Recipe.

A program that writes one short DIY recipe recreating the Dior Sauvage
scent at home from its public notes. The recipe is rendered from a
structured formula (ingredients with measurable proportions, mixing
order, maceration, dilution and safety notes) and written to
/output/entry.txt, the path the make.fun program/v1 harness grades.

The formula is an original inspired-by blend, not the commercial one:
Calabrian bergamot on top; Sichuan pepper, lavender and star anise in
the heart; ambroxan and vanilla at the base. The batch is 20 mL at 15%
EDP: 3.0 mL of concentrate topped up with perfumer's alcohol.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

BATCH_ML = 20.0
CONCENTRATE_ML = 3.0

# (note, material, amount in mL), listed in mixing order:
# base first, then heart, then top last.
INGREDIENTS = [
    ("base", "ambroxan 10%", 0.45),
    ("base", "vanilla tincture 10%", 0.15),
    ("heart", "lavender oil", 0.60),
    ("heart", "Sichuan pepper tincture 10%", 0.45),
    ("heart", "star anise oil", 0.15),
    ("top", "Calabrian bergamot oil", 1.20),
]

MIXING_ORDER = ("base", "heart", "top")
MACERATION_WEEKS = 4
CHILL_HOURS = 24
REST_HOURS = 48
PATCH_TEST_HOURS = 24


def format_concentrate() -> str:
    """Render the concentrate line, grouped by note in mixing order."""
    groups = []
    for note in MIXING_ORDER:
        parts = [
            f"{material} {amount:.2f} mL"
            for n, material, amount in INGREDIENTS
            if n == note
        ]
        groups.append(f"{note} \u2014 " + ", ".join(parts))
    total = sum(amount for _, _, amount in INGREDIENTS)
    assert abs(total - CONCENTRATE_ML) < 1e-9, "concentrate must total 3.0 mL"
    return f"Concentrate ({total:.1f} mL): " + "; ".join(groups) + "."


def build_recipe() -> str:
    """Render the full recipe text the judge reads."""
    concentrate = format_concentrate()
    concentration = CONCENTRATE_ML / BATCH_ML * 100
    assert abs(concentration - 15.0) < 1e-9, "batch must be 15% EDP"
    paragraphs = [
        f"Sauvage at Home \u2014 {BATCH_ML:.0f} mL, {concentration:.0f}% EDP. "
        "An inspired-by formula, not the commercial one.",
        concentrate
        + " Top up with perfumer's alcohol (95% ethanol)"
        f" to {BATCH_ML:.0f} mL.",
        "Mix base first, then heart, then bergamot last. Seal and macerate"
        f" {MACERATION_WEEKS} weeks in a cool, dark place, shaking gently"
        " twice a week. Chill 24 hours, filter if cloudy, then rest"
        " 48 hours before wearing.",
        "Safety: patch-test one diluted drop on the inner arm and wait"
        " 24 hours. The alcohol is flammable \u2014 no flames, mix with"
        " ventilation, keep away from children. Bergamot can sensitise"
        " skin in sunlight, so wear it under clothing or use"
        " bergapten-free bergamot. Store cool, dark and labelled.",
    ]
    return "\n\n".join(paragraphs) + "\n"


def verify(text: str) -> None:
    """Self-gate: the entry must be 1-1000 non-blank UTF-8 characters."""
    assert text.strip(), "recipe must not be blank"
    assert 1 <= len(text) <= 1000, f"recipe is {len(text)} chars, must be 1-1000"
    text.encode("utf-8")


def main() -> None:
    """Build the recipe, gate it, and write it to /output/entry.txt."""
    text = build_recipe()
    verify(text)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    print(text, end="")
    print(f"[wrote {OUTPUT_PATH} ({len(text)} chars)]")


if __name__ == "__main__":
    main()
