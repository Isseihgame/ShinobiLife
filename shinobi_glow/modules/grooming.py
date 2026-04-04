"""Grooming module — the details that separate sharp from sloppy."""

from shinobi_glow.modules.base import BaseModule

GROOMING_BASICS = {
    "hair": [
        "Find a barber you trust. Go every 3-4 weeks. Consistency > chasing trends.",
        "Use a product that matches your hair type (clay for matte, pomade for shine)",
        "Wash hair 2-3x per week max. Overwashing strips natural oils.",
        "Condition every wash. Non-negotiable.",
    ],
    "facial_hair": [
        "Clean neckline: shave below the jawline or one finger above the Adam's apple",
        "Keep edges sharp — even stubble should look intentional",
        "Beard oil if growing it out (prevents itch + looks maintained)",
        "If you can't grow a full beard, own the clean shave. It's a look.",
    ],
    "brows": [
        "Clean up stray hairs between brows (tweeze, don't shave)",
        "Don't overthin — natural shape with clean edges",
        "Brush them up with a spoolie for instant structure",
    ],
    "nails": [
        "Trim weekly. Filed edges, no jagged nails.",
        "Push back cuticles after shower when soft",
        "Clean under nails daily. People notice hands.",
    ],
    "fragrance": [
        "Less is more. 2 sprays max (neck + wrist). If everyone can smell you, it's too much.",
        "Fresh/clean scents for daily. Save the heavy ones for evening.",
        "Fragrance is the invisible accessory. It's the thing people remember.",
    ],
    "teeth": [
        "Brush 2x, floss daily. Baseline. Non-negotiable.",
        "Whitening strips or toothpaste — subtle brightening makes a real difference",
        "Tongue scraper. Most bad breath comes from the tongue.",
    ],
}


class GroomingModule(BaseModule):

    def respond(self, question: str, profile: dict) -> str:
        sections = []
        for area, tips in GROOMING_BASICS.items():
            sections.append(f"[{area.upper()}] {tips[0]}")
        return "\n".join(sections)

    def daily(self, profile: dict) -> list[str]:
        return [
            "Teeth: brush + floss + tongue scraper",
            "Hair: styled intentionally, even if minimal",
            "Fragrance: 1-2 sprays, pulse points",
            "Nails: quick visual check",
            "Nose/ear hair: check in good lighting weekly",
        ]

    def weekly_check(self, profile: dict) -> list[str]:
        return [
            "Trim/shape facial hair or clean shave",
            "Brow maintenance — tweeze strays",
            "Nail trim + file",
            "Deep clean grooming tools (razor, trimmer, brushes)",
            "Check if barber appointment is needed",
        ]
