"""Tests for nutrition tools."""

import pytest
from backend.src.tools.nutrition_tools import (
    calculate_bmr,
    calculate_tdee,
    calculate_macros,
)
from backend.src.models.schemas import ActivityLevel, HealthGoalType


def test_calculate_bmr_male():
    """Test BMR calculation for males."""
    bmr = calculate_bmr(age=30, gender="male", weight=75, height=175)
    assert bmr > 0
    assert isinstance(bmr, float)
    # Expected BMR for this profile is around 1700-1800
    assert 1600 < bmr < 1900


def test_calculate_bmr_female():
    """Test BMR calculation for females."""
    bmr = calculate_bmr(age=30, gender="female", weight=65, height=165)
    assert bmr > 0
    assert isinstance(bmr, float)
    # Expected BMR for this profile is around 1400-1500
    assert 1300 < bmr < 1600


def test_calculate_tdee():
    """Test TDEE calculation."""
    bmr = 1700
    tdee = calculate_tdee(bmr, ActivityLevel.MODERATE)
    assert tdee > bmr
    assert isinstance(tdee, float)
    # For moderate activity, multiplier is 1.55
    expected = bmr * 1.55
    assert abs(tdee - expected) < 1


def test_calculate_macros_weight_loss():
    """Test macro calculation for weight loss."""
    tdee = 2000
    macros = calculate_macros(tdee, HealthGoalType.WEIGHT_LOSS)

    assert "calories" in macros
    assert "protein" in macros
    assert "carbohydrates" in macros
    assert "fat" in macros

    # Should be in caloric deficit
    assert macros["calories"] < tdee
    assert macros["protein"] > 0
    assert macros["carbohydrates"] > 0
    assert macros["fat"] > 0


def test_calculate_macros_weight_gain():
    """Test macro calculation for weight gain."""
    tdee = 2000
    macros = calculate_macros(tdee, HealthGoalType.WEIGHT_GAIN)

    # Should be in caloric surplus
    assert macros["calories"] > tdee
