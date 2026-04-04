"""
Personal profile — the agent's knowledge of YOU.

A real consultant measures before they advise.
This stores everything the agent needs to give tailored, specific guidance.
"""

import json
from pathlib import Path

PROFILE_PATH = Path(__file__).parent.parent / "my_profile.json"

DEFAULT_PROFILE = {
    # === BODY ===
    "body": {
        "height_cm": None,
        "weight_kg": None,
        "body_fat_pct": None,
        "waist_cm": None,
        "chest_cm": None,
        "shoulder_cm": None,
        "hip_cm": None,
        "neck_cm": None,
        "arm_cm": None,  # relaxed bicep
        "thigh_cm": None,
        "wrist_cm": None,  # frame size indicator
        "frame_size": None,  # small / medium / large (derived from wrist)
        "body_type": None,  # ectomorph / mesomorph / endomorph (self-assessed or derived)
    },

    # === FACE ===
    "face": {
        "shape": None,  # oval / round / square / heart / oblong / diamond
        "skin_type": None,  # oily / dry / combination / sensitive / normal
        "skin_tone": None,  # fair / light / medium / olive / tan / dark / deep
        "undertone": None,  # warm / cool / neutral
        "problem_areas": [],  # e.g. ["acne_chin", "dark_circles", "hyperpigmentation"]
        "facial_hair_growth": None,  # none / patchy / moderate / full
        "hair_type": None,  # straight / wavy / curly / coily
        "hair_color": None,
        "eye_color": None,
    },

    # === STYLE CONTEXT ===
    "style": {
        "shirt_size": None,
        "pant_waist": None,
        "pant_length": None,
        "shoe_size": None,
        "preferred_fit": None,  # slim / regular / relaxed
        "color_palette": [],  # colors that work for them
        "current_wardrobe_rating": None,  # 1-10 self assessment
        "style_inspirations": [],  # people or aesthetics they like
        "budget_monthly": None,
    },

    # === FITNESS ===
    "fitness": {
        "training_experience": None,  # beginner / intermediate / advanced
        "current_split": None,
        "days_per_week": None,
        "main_lifts": {  # current 1RM or working weight
            "bench": None,
            "squat": None,
            "deadlift": None,
            "ohp": None,
        },
        "cardio_preference": [],
        "goal_physique": None,  # e.g. "lean athletic" or a reference
        "injuries_limitations": [],
    },

    # === GOALS ===
    "goals": {
        "primary": [],  # e.g. ["clear_skin", "lean_physique", "clean_style"]
        "timeline": None,  # e.g. "3 months", "ongoing"
        "priority_order": [],  # ranked
    },

    # === META ===
    "age": None,
    "gender": None,
    "location": None,  # for climate-appropriate advice
    "budget": None,  # low / moderate / high
    "experience_level": None,  # beginner / intermediate / advanced (overall)
}


def load_profile() -> dict:
    """Load profile from disk, or return defaults."""
    if PROFILE_PATH.exists():
        with open(PROFILE_PATH) as f:
            saved = json.load(f)
        # Merge with defaults so new fields are always present
        return _deep_merge(DEFAULT_PROFILE, saved)
    return DEFAULT_PROFILE.copy()


def save_profile(profile: dict) -> None:
    """Save profile to disk."""
    with open(PROFILE_PATH, "w") as f:
        json.dump(profile, f, indent=2)


def get_derived_stats(profile: dict) -> dict:
    """Calculate useful derived metrics from raw measurements."""
    body = profile.get("body", {})
    derived = {}

    height = body.get("height_cm")
    weight = body.get("weight_kg")

    if height and weight:
        height_m = height / 100
        derived["bmi"] = round(weight / (height_m ** 2), 1)

    waist = body.get("waist_cm")
    if waist and height:
        derived["waist_to_height"] = round(waist / height, 3)
        # < 0.43 = very lean, 0.43-0.52 = healthy/lean, > 0.58 = elevated risk

    shoulder = body.get("shoulder_cm")
    hip = body.get("hip_cm")
    if shoulder and hip:
        derived["shoulder_to_hip"] = round(shoulder / hip, 2)
        # Men: > 1.4 is broad/athletic. Women: varies.

    if shoulder and waist:
        derived["shoulder_to_waist"] = round(shoulder / waist, 2)
        # The "V-taper" ratio. Men: > 1.6 is the golden ratio target.

    wrist = body.get("wrist_cm")
    if wrist:
        if wrist < 16.5:
            derived["frame_size"] = "small"
        elif wrist < 19:
            derived["frame_size"] = "medium"
        else:
            derived["frame_size"] = "large"

    bf = body.get("body_fat_pct")
    if bf:
        if bf < 12:
            derived["leanness"] = "very lean — facial definition high, vascularity visible"
        elif bf < 16:
            derived["leanness"] = "lean — good facial definition, some ab visibility"
        elif bf < 20:
            derived["leanness"] = "moderate — face holds some softness, focus on diet"
        else:
            derived["leanness"] = "higher bf — biggest visual ROI is fat loss"

    return derived


def profile_completeness(profile: dict) -> dict:
    """Check how complete the profile is and what's missing."""
    total = 0
    filled = 0
    missing = []

    def _check(d, prefix=""):
        nonlocal total, filled
        for key, val in d.items():
            if isinstance(val, dict):
                _check(val, f"{prefix}{key}.")
            else:
                total += 1
                if val is not None and val != [] and val != {}:
                    filled += 1
                else:
                    missing.append(f"{prefix}{key}")

    _check(profile)
    pct = round((filled / total) * 100) if total > 0 else 0
    return {"completeness_pct": pct, "filled": filled, "total": total, "missing": missing}


def _deep_merge(base: dict, override: dict) -> dict:
    """Merge override into base, keeping base keys that override doesn't have."""
    result = base.copy()
    for key, val in override.items():
        if key in result and isinstance(result[key], dict) and isinstance(val, dict):
            result[key] = _deep_merge(result[key], val)
        else:
            result[key] = val
    return result
