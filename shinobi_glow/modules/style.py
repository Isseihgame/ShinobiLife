"""Style module — the silent communicator."""

from shinobi_glow.modules.base import BaseModule

FUNDAMENTALS = {
    "fit": (
        "Fit is king. A $20 shirt that fits beats a $200 one that doesn't. "
        "Shoulders should hit at your shoulder. No excess fabric at the waist. "
        "Pants should break once at the shoe, maybe not at all."
    ),
    "color_theory": {
        "warm_undertone": ["Earth tones", "Olive", "Warm browns", "Burnt orange", "Cream over pure white"],
        "cool_undertone": ["Navy", "Charcoal", "Burgundy", "Forest green", "Pure white", "Black"],
        "neutral": ["You can wear almost anything. Lucky. Don't waste it."],
    },
    "capsule_wardrobe": [
        "Well-fitted dark jeans (no distressing)",
        "White crew-neck tee (heavyweight cotton)",
        "Black crew-neck tee",
        "Oxford button-down (white or light blue)",
        "Neutral chinos (olive, navy, or khaki)",
        "Clean minimal sneakers (white or black)",
        "One good jacket (bomber, denim, or harrington)",
        "Dark versatile boots (chelsea or minimal)",
    ],
}

STYLE_PRINCIPLES = [
    "Dress for your actual life, not an imaginary one.",
    "Monochrome is easy mode. Black + grey + white always works.",
    "One statement piece per outfit max. Let it breathe.",
    "Grooming > clothing. A clean face in a plain tee beats a sloppy look in designer.",
    "Iron or steam your clothes. Wrinkles undo everything.",
]


class StyleModule(BaseModule):

    def respond(self, question: str, profile: dict) -> str:
        return FUNDAMENTALS["fit"]

    def daily(self, profile: dict) -> list[str]:
        return [
            "Outfit should be intentional — even if simple, it was chosen",
            "Check for wrinkles, lint, stains before leaving",
            "Accessories: watch or bracelet max. Less is more.",
        ]

    def weekly_check(self, profile: dict) -> list[str]:
        return [
            "Laundry + closet maintenance — donate what you haven't worn in 6 months",
            "Check shoe condition — clean or replace if worn",
            "Review if wardrobe has gaps — missing any essentials?",
            "Seasonal swap check — store out-of-season pieces properly",
        ]
