"""Nutrition calculation and analysis tools."""

from typing import Literal

from ..models.schemas import ActivityLevel, HealthGoalType, NutritionInfo, UserProfile


def calculate_bmr(age: int, gender: str, weight: float, height: float) -> float:
    """
    Calculate Basal Metabolic Rate (BMR) using Mifflin-St Jeor Equation.

    Args:
        age: Age in years
        gender: 'male' or 'female'
        weight: Weight in kg
        height: Height in cm

    Returns:
        BMR in calories per day
    """
    if gender.lower() == "male":
        bmr = 10 * weight + 6.25 * height - 5 * age + 5
    else:
        bmr = 10 * weight + 6.25 * height - 5 * age - 161

    return round(bmr, 2)


def calculate_tdee(bmr: float, activity_level: ActivityLevel) -> float:
    """
    Calculate Total Daily Energy Expenditure (TDEE).

    Args:
        bmr: Basal Metabolic Rate
        activity_level: Activity level enum

    Returns:
        TDEE in calories per day
    """
    activity_multipliers = {
        ActivityLevel.SEDENTARY: 1.2,
        ActivityLevel.LIGHT: 1.375,
        ActivityLevel.MODERATE: 1.55,
        ActivityLevel.ACTIVE: 1.725,
        ActivityLevel.VERY_ACTIVE: 1.9,
    }

    multiplier = activity_multipliers.get(activity_level, 1.2)
    tdee = bmr * multiplier

    return round(tdee, 2)


def calculate_macros(
    tdee: float,
    goal_type: HealthGoalType,
    diet_type: str = "balanced",
) -> dict[str, float]:
    """
    Calculate recommended macronutrient distribution.

    Args:
        tdee: Total Daily Energy Expenditure
        goal_type: Health goal type
        diet_type: Type of diet (balanced, keto, high_protein, etc.)

    Returns:
        Dictionary with calories, protein, carbs, and fat in grams
    """
    # Adjust calories based on goal
    if goal_type == HealthGoalType.WEIGHT_LOSS:
        target_calories = tdee * 0.8  # 20% deficit
        protein_ratio = 0.30
        carb_ratio = 0.40
        fat_ratio = 0.30
    elif goal_type == HealthGoalType.WEIGHT_GAIN or goal_type == HealthGoalType.MUSCLE_GAIN:
        target_calories = tdee * 1.1  # 10% surplus
        protein_ratio = 0.30
        carb_ratio = 0.45
        fat_ratio = 0.25
    else:  # Maintain or general health
        target_calories = tdee
        protein_ratio = 0.25
        carb_ratio = 0.45
        fat_ratio = 0.30

    # Adjust for diet type
    if diet_type == "keto":
        protein_ratio = 0.25
        carb_ratio = 0.05
        fat_ratio = 0.70
    elif diet_type == "high_protein":
        protein_ratio = 0.35
        carb_ratio = 0.35
        fat_ratio = 0.30

    # Convert calories to grams (protein: 4 cal/g, carbs: 4 cal/g, fat: 9 cal/g)
    protein_grams = (target_calories * protein_ratio) / 4
    carb_grams = (target_calories * carb_ratio) / 4
    fat_grams = (target_calories * fat_ratio) / 9

    return {
        "calories": round(target_calories, 2),
        "protein": round(protein_grams, 2),
        "carbohydrates": round(carb_grams, 2),
        "fat": round(fat_grams, 2),
    }


def search_nutrition_database(food_name: str) -> dict[str, any]:
    """
    Search nutrition database for food information.

    This is a placeholder that would connect to USDA FoodData Central API
    or similar nutrition database in production.

    Args:
        food_name: Name of the food to search

    Returns:
        Dictionary with nutrition information
    """
    # Placeholder implementation
    # In production, this would call an external API like:
    # - USDA FoodData Central
    # - Nutritionix API
    # - Edamam Nutrition API

    return {
        "food_name": food_name,
        "found": False,
        "message": "This is a placeholder. Connect to a real nutrition API in production.",
        "suggestion": f"Search for '{food_name}' in USDA FoodData Central or similar API",
    }


def validate_meal_nutrition(
    meal_nutrition: NutritionInfo,
    target_nutrition: dict[str, float],
    tolerance: float = 0.15,
) -> dict[str, any]:
    """
    Validate if a meal's nutrition meets target requirements.

    Args:
        meal_nutrition: Actual nutrition of the meal
        target_nutrition: Target nutrition values
        tolerance: Acceptable deviation (default 15%)

    Returns:
        Validation result with pass/fail and deviations
    """
    results = {
        "is_valid": True,
        "deviations": {},
        "recommendations": [],
    }

    for nutrient in ["calories", "protein", "carbohydrates", "fat"]:
        if nutrient not in target_nutrition:
            continue

        actual = getattr(meal_nutrition, nutrient)
        target = target_nutrition[nutrient]

        deviation = (actual - target) / target if target > 0 else 0
        results["deviations"][nutrient] = round(deviation * 100, 2)  # as percentage

        if abs(deviation) > tolerance:
            results["is_valid"] = False
            if deviation > 0:
                results["recommendations"].append(
                    f"Reduce {nutrient} by {abs(round(deviation * 100, 1))}%"
                )
            else:
                results["recommendations"].append(
                    f"Increase {nutrient} by {abs(round(deviation * 100, 1))}%"
                )

    return results


def analyze_nutritional_gaps(
    current_nutrition: NutritionInfo,
    recommended_nutrition: dict[str, float],
) -> dict[str, float]:
    """
    Analyze gaps between current and recommended nutrition.

    Args:
        current_nutrition: Current nutritional intake
        recommended_nutrition: Recommended nutritional values

    Returns:
        Dictionary of nutritional gaps (positive = need more, negative = need less)
    """
    gaps = {}

    for nutrient in ["calories", "protein", "carbohydrates", "fat"]:
        if nutrient not in recommended_nutrition:
            continue

        current = getattr(current_nutrition, nutrient)
        recommended = recommended_nutrition[nutrient]
        gap = recommended - current

        gaps[nutrient] = round(gap, 2)

    return gaps
