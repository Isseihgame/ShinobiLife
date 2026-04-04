"""Nutrition module — fuel the machine, show the results."""

from shinobi_glow.modules.base import BaseModule

APPEARANCE_NUTRITION = {
    "skin_foods": [
        "Fatty fish (omega-3s reduce inflammation)",
        "Berries (antioxidants fight oxidative skin damage)",
        "Avocado (healthy fats for skin elasticity)",
        "Sweet potato (beta-carotene = natural warm glow)",
        "Nuts — especially walnuts and almonds",
        "Green tea (EGCG protects against UV + reduces redness)",
    ],
    "avoid": [
        "Excess dairy (linked to acne in some people — experiment)",
        "High glycemic foods (sugar spikes = inflammation = breakouts)",
        "Excess alcohol (dehydrates skin, disrupts sleep, bloats face)",
        "Processed seed oils in excess (inflammatory)",
    ],
    "hydration": {
        "baseline": "Half your body weight (lbs) in ounces of water, minimum",
        "signs_of_dehydration": [
            "Dark urine", "Dry lips", "Dull skin", "Under-eye hollows",
            "Headaches", "Low energy",
        ],
    },
    "lean_face": [
        "Caloric deficit of 300-500 cal for fat loss (slow and steady)",
        "High protein (0.8-1g per lb bodyweight) to preserve muscle",
        "Reduce sodium to minimize water retention / face bloat",
        "Limit alcohol — it hits the face first",
    ],
}


class NutritionModule(BaseModule):

    def respond(self, question: str, profile: dict) -> str:
        goals = profile.get("goals", [])
        if "clear_skin" in goals:
            foods = ", ".join(APPEARANCE_NUTRITION["skin_foods"][:3])
            return f"For skin: prioritize {foods}. Cut excess sugar and dairy for 2 weeks and see what happens."
        return "Set appearance goals in your profile for targeted nutrition advice."

    def daily(self, profile: dict) -> list[str]:
        return [
            f"Water: {APPEARANCE_NUTRITION['hydration']['baseline']}",
            "Protein at every meal — your skin and muscles need amino acids",
            "Eat something green. Non-negotiable.",
            "One handful of nuts or seeds (zinc + vitamin E for skin)",
        ]

    def weekly_check(self, profile: dict) -> list[str]:
        return [
            "Review diet adherence — track for at least 3 days this week",
            "Check for bloating patterns (food diary helps)",
            "Evaluate energy levels — low energy = something's off nutritionally",
            "Assess skin clarity — diet changes take 2-4 weeks to show on skin",
        ]
