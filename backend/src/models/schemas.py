"""Pydantic schemas for API requests and responses."""

from datetime import datetime
from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field, field_validator


class ActivityLevel(str, Enum):
    """Physical activity level."""
    SEDENTARY = "sedentary"
    LIGHT = "light"
    MODERATE = "moderate"
    ACTIVE = "active"
    VERY_ACTIVE = "very_active"


class DietType(str, Enum):
    """Dietary preference types."""
    OMNIVORE = "omnivore"
    VEGETARIAN = "vegetarian"
    VEGAN = "vegan"
    PESCATARIAN = "pescatarian"
    KETO = "keto"
    PALEO = "paleo"
    MEDITERRANEAN = "mediterranean"


class HealthGoalType(str, Enum):
    """Health goal types."""
    WEIGHT_LOSS = "weight_loss"
    WEIGHT_GAIN = "weight_gain"
    MUSCLE_GAIN = "muscle_gain"
    MAINTAIN = "maintain"
    GENERAL_HEALTH = "general_health"
    ATHLETIC_PERFORMANCE = "athletic_performance"


class DietaryPreferences(BaseModel):
    """User's dietary preferences and restrictions."""
    diet_type: DietType = DietType.OMNIVORE
    allergies: list[str] = Field(default_factory=list)
    dislikes: list[str] = Field(default_factory=list)
    preferences: list[str] = Field(default_factory=list)


class HealthGoal(BaseModel):
    """User's health and fitness goals."""
    goal_type: HealthGoalType
    target_weight: Optional[float] = Field(None, description="Target weight in kg")
    target_date: Optional[datetime] = None
    additional_notes: Optional[str] = None


class UserProfile(BaseModel):
    """Complete user profile for personalized nutrition planning."""
    # Basic Info
    user_id: str
    age: int = Field(..., gt=0, lt=150)
    gender: str
    height: float = Field(..., gt=0, description="Height in cm")
    weight: float = Field(..., gt=0, description="Weight in kg")

    # Activity and Goals
    activity_level: ActivityLevel
    health_goal: HealthGoal
    dietary_preferences: DietaryPreferences

    # Optional Medical Info
    medical_conditions: list[str] = Field(default_factory=list)
    medications: list[str] = Field(default_factory=list)


class NutritionInfo(BaseModel):
    """Nutritional information for a meal or food item."""
    calories: float
    protein: float = Field(..., description="Protein in grams")
    carbohydrates: float = Field(..., description="Carbs in grams")
    fat: float = Field(..., description="Fat in grams")
    fiber: Optional[float] = Field(None, description="Fiber in grams")
    sugar: Optional[float] = Field(None, description="Sugar in grams")
    sodium: Optional[float] = Field(None, description="Sodium in mg")


class Meal(BaseModel):
    """A single meal in a meal plan."""
    meal_type: str = Field(..., description="e.g., breakfast, lunch, dinner, snack")
    name: str
    description: str
    ingredients: list[str]
    instructions: list[str]
    nutrition: NutritionInfo
    prep_time_minutes: int
    cook_time_minutes: int
    servings: int = 1


class MealPlan(BaseModel):
    """Complete meal plan for one or more days."""
    plan_id: str
    user_id: str
    start_date: datetime
    end_date: datetime
    meals: list[Meal]
    total_daily_nutrition: NutritionInfo
    notes: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.now)


class NutritionAnalysis(BaseModel):
    """Detailed nutrition analysis and recommendations."""
    user_id: str
    analysis_date: datetime = Field(default_factory=datetime.now)
    current_nutrition: NutritionInfo
    recommended_nutrition: NutritionInfo
    gaps: dict[str, float] = Field(
        default_factory=dict,
        description="Nutritional gaps (positive = need more, negative = need less)",
    )
    recommendations: list[str]
    health_insights: list[str]


class MealPlanRequest(BaseModel):
    """Request to generate a meal plan."""
    user_profile: UserProfile
    num_days: int = Field(default=7, ge=1, le=30, description="Number of days to plan")
    meals_per_day: int = Field(default=3, ge=1, le=6)
    include_snacks: bool = True
    budget_per_day: Optional[float] = Field(None, description="Daily budget in USD")
    cooking_time_limit: Optional[int] = Field(None, description="Max cooking time per meal in minutes")


class NutritionQuery(BaseModel):
    """Query for nutrition advice or analysis."""
    user_id: str
    query: str = Field(..., min_length=1, description="User's nutrition question")
    context: Optional[dict] = Field(default_factory=dict, description="Additional context")


class ChatMessage(BaseModel):
    """Chat message in conversation."""
    role: str = Field(..., description="'user' or 'assistant'")
    content: str
    timestamp: datetime = Field(default_factory=datetime.now)


class ConversationSession(BaseModel):
    """A conversation session with the agent."""
    session_id: str
    user_id: str
    messages: list[ChatMessage] = Field(default_factory=list)
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
