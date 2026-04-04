"""Skincare module — the foundation of the stack."""

from shinobi_glow.modules.base import BaseModule

ROUTINES = {
    "morning": {
        "minimal": ["Gentle cleanser", "Moisturizer with SPF 30+"],
        "standard": ["Gentle cleanser", "Vitamin C serum", "Moisturizer", "SPF 30+ (non-negotiable)"],
        "advanced": [
            "Gentle cleanser", "Vitamin C serum (L-ascorbic acid 15-20%)",
            "Niacinamide 5%", "Moisturizer", "SPF 50 PA++++",
        ],
    },
    "evening": {
        "minimal": ["Cleanser", "Moisturizer"],
        "standard": ["Oil cleanser (if wearing SPF)", "Water-based cleanser", "Retinol 0.3-0.5%", "Moisturizer"],
        "advanced": [
            "Oil cleanser", "Water-based cleanser", "Exfoliant (AHA/BHA, 2-3x/week)",
            "Retinoid (tretinoin 0.025-0.05%)", "Peptide serum", "Moisturizer", "Occlusive (if dry)",
        ],
    },
}

SKIN_TYPE_TIPS = {
    "oily": "Use gel-based moisturizers. Don't skip moisturizer — dehydrated skin overproduces oil.",
    "dry": "Layer hydration: humectant (hyaluronic acid) → emollient → occlusive. Avoid foaming cleansers.",
    "combination": "Treat zones differently. Lighter products on T-zone, richer on cheeks.",
    "sensitive": "Minimal ingredients. Patch test everything. Fragrance-free always.",
    "normal": "Keep it simple. Don't fix what isn't broken. Focus on prevention (SPF + retinoid).",
}


class SkinModule(BaseModule):

    def respond(self, question: str, profile: dict) -> str:
        skin_type = profile.get("skin_type", "normal")
        tip = SKIN_TYPE_TIPS.get(skin_type, SKIN_TYPE_TIPS["normal"])
        return f"[Skin — {skin_type}] {tip}"

    def daily(self, profile: dict) -> list[str]:
        level = _get_level(profile)
        am = ROUTINES["morning"][level]
        pm = ROUTINES["evening"][level]
        steps = [f"AM: {step}" for step in am] + [f"PM: {step}" for step in pm]
        return steps

    def weekly_check(self, profile: dict) -> list[str]:
        return [
            "Check skin for new breakouts or irritation — adjust actives if needed",
            "Replace pillowcase (bacteria builds up)",
            "Review water intake — dehydration shows on your face first",
            "Evaluate if any product is causing issues (one change at a time)",
        ]


def _get_level(profile: dict) -> str:
    exp = profile.get("experience", "beginner")
    if exp in ("advanced", "expert"):
        return "advanced"
    if exp == "intermediate":
        return "standard"
    return "minimal"
