"""Fitness module — build the frame, not the ego."""

from shinobi_glow.modules.base import BaseModule

# Appearance-focused training splits
SPLITS = {
    "lean_physique": {
        "focus": "Low body fat + muscle definition. Not bulk — structure.",
        "weekly": [
            "Day 1: Upper (push) — bench, OHP, lateral raises, triceps",
            "Day 2: Lower (quad) — squats, leg press, lunges, calves",
            "Day 3: Cardio + core — 20-30 min LISS, hanging leg raises, planks",
            "Day 4: Upper (pull) — rows, pull-ups, face pulls, curls",
            "Day 5: Lower (hinge) — RDLs, hip thrusts, hamstring curls",
            "Day 6: Active recovery — walk, stretch, light cardio",
            "Day 7: Rest",
        ],
    },
    "posture": {
        "focus": "Posture changes your entire silhouette. Non-negotiable.",
        "daily": [
            "Face pulls — 3x15 (rear delts / external rotation)",
            "Dead hangs — 2x30-60s (decompress spine)",
            "Wall slides — 2x12 (scapular health)",
            "Hip flexor stretch — 2x30s each side",
        ],
    },
    "face_gains": {
        "focus": "Lean face comes from low body fat + jaw/neck work.",
        "notes": [
            "Body fat under 15% reveals facial structure",
            "Neck curls (light) 3x15 — thicker neck improves profile",
            "Chewing hard gum (mastic) — marginal but non-zero for masseter",
            "Mewing is mostly about proper tongue posture, not magic",
        ],
    },
}

CARDIO = {
    "stairs": {"met": 9.0, "note": "King of cardio for legs + glutes. 15-20 min is plenty."},
    "incline_treadmill": {"met": 6.0, "note": "Low impact, high calorie burn. 12-15% incline, 3.0-3.5 mph."},
    "bike": {"met": 5.5, "note": "Easy on joints. Good for active recovery or conditioning."},
}


class FitnessModule(BaseModule):

    def respond(self, question: str, profile: dict) -> str:
        goals = profile.get("goals", [])
        if "lean_physique" in goals:
            info = SPLITS["lean_physique"]
            return f"{info['focus']}\n" + "\n".join(f"  {d}" for d in info["weekly"])
        return "Set a goal in your profile to get a tailored plan."

    def daily(self, profile: dict) -> list[str]:
        tasks = SPLITS["posture"]["daily"].copy()
        tasks.append("Track today's workout — progressive overload is the only hack that works")
        return tasks

    def weekly_check(self, profile: dict) -> list[str]:
        return [
            "Progress photos (same lighting, same time) — the mirror lies, the camera averages",
            "Check if lifts are progressing — if not, eat more or sleep more",
            "Review sleep quality — muscle is built in bed, not the gym",
            "Posture check: are you slouching right now? Fix it.",
        ]
