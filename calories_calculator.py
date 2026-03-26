"""
Calories Burned Calculator

Estimates calories burned based on exercise type, duration, and body weight.
Uses MET (Metabolic Equivalent of Task) values for calculations.

Formula: Calories = MET × weight_kg × duration_hours
"""

# MET values for common exercises
MET_VALUES = {
    "stairs": 9.0,
    "incline_treadmill": 6.0,
    "bike": 5.5,
    "running": 8.0,
    "walking": 3.5,
    "elliptical": 5.0,
    "rowing": 7.0,
    "jump_rope": 12.0,
}


def calc_calories(exercise: str, duration_min: float, weight_kg: float = 70.0) -> float:
    """Calculate calories burned for a given exercise."""
    met = MET_VALUES.get(exercise)
    if met is None:
        raise ValueError(
            f"Unknown exercise: '{exercise}'. "
            f"Available: {', '.join(sorted(MET_VALUES))}"
        )
    duration_hours = duration_min / 60.0
    return round(met * weight_kg * duration_hours, 1)


def calc_workout(workout: list[tuple[str, float]], weight_kg: float = 70.0) -> dict:
    """Calculate calories for a full workout session.

    Args:
        workout: List of (exercise_name, duration_minutes) tuples.
        weight_kg: Body weight in kilograms.

    Returns:
        Dict with per-exercise breakdown and total.
    """
    breakdown = []
    total = 0.0
    for exercise, duration in workout:
        cals = calc_calories(exercise, duration, weight_kg)
        breakdown.append({"exercise": exercise, "duration_min": duration, "calories": cals})
        total += cals
    return {"breakdown": breakdown, "total_calories": round(total, 1), "weight_kg": weight_kg}


if __name__ == "__main__":
    # Example: 15 min stairs, 15 min incline treadmill, 10 min bike
    workout = [
        ("stairs", 15),
        ("incline_treadmill", 15),
        ("bike", 10),
    ]

    weight_kg = 70.0
    result = calc_workout(workout, weight_kg)

    print(f"Workout Summary (body weight: {result['weight_kg']} kg)")
    print("-" * 45)
    for item in result["breakdown"]:
        print(f"  {item['exercise']:<20} {item['duration_min']:>3} min  →  {item['calories']:>6} cal")
    print("-" * 45)
    print(f"  {'TOTAL':<20} {sum(i['duration_min'] for i in result['breakdown']):>3} min  →  {result['total_calories']:>6} cal")
