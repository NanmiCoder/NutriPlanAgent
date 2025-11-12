"""Nutrition planning agents using OpenAI Agents SDK."""

import json
from typing import Any

from agents import Agent, Runner

from ..config import get_settings
from ..models.schemas import (
    ActivityLevel,
    HealthGoalType,
    MealPlan,
    MealPlanRequest,
    NutritionAnalysis,
    UserProfile,
)
from ..tools.nutrition_tools import (
    analyze_nutritional_gaps,
    calculate_bmr,
    calculate_macros,
    calculate_tdee,
    search_nutrition_database,
    validate_meal_nutrition,
)


def create_nutrition_analyst_agent() -> Agent:
    """
    Create a Nutrition Analyst agent specializing in nutritional analysis.

    This agent can:
    - Calculate BMR, TDEE, and macro requirements
    - Analyze nutritional gaps
    - Provide personalized nutrition recommendations
    """
    instructions = """You are a professional Nutrition Analyst with expertise in nutritional science.

Your responsibilities:
1. Calculate Basal Metabolic Rate (BMR) and Total Daily Energy Expenditure (TDEE)
2. Determine optimal macronutrient distribution based on user goals
3. Analyze nutritional gaps in current diet
4. Provide evidence-based nutritional recommendations
5. Consider medical conditions, allergies, and dietary restrictions

Always provide:
- Clear, actionable recommendations
- Scientific reasoning for your advice
- Personalized insights based on user profile
- Safety warnings when appropriate (e.g., medical conditions)

Use the available tools to perform calculations and analysis.
Be precise with numbers and always explain your reasoning."""

    return Agent(
        name="Nutrition Analyst",
        instructions=instructions,
        tools=[
            calculate_bmr,
            calculate_tdee,
            calculate_macros,
            analyze_nutritional_gaps,
        ],
    )


def create_meal_planner_agent() -> Agent:
    """
    Create a Meal Planner agent specializing in creating meal plans.

    This agent can:
    - Create personalized meal plans
    - Suggest recipes and meal ideas
    - Ensure nutritional balance
    - Consider dietary preferences and restrictions
    """
    instructions = """You are a creative Meal Planner and Chef with expertise in nutrition.

Your responsibilities:
1. Design complete, balanced meal plans for multiple days
2. Create delicious, practical recipes that meet nutritional targets
3. Accommodate dietary preferences (vegan, keto, etc.) and restrictions
4. Ensure variety and flavor in meal suggestions
5. Consider cooking time, skill level, and budget constraints
6. Provide clear recipes with ingredients and instructions

Your meal plans should:
- Meet calculated nutritional requirements
- Include breakfast, lunch, dinner, and snacks if requested
- Feature diverse cuisines and flavors
- Use readily available ingredients
- Include prep and cooking times
- Be practical and enjoyable to prepare

Always validate that your meal plans meet the nutritional targets using available tools.
Consider seasonal availability and cultural food preferences when possible."""

    return Agent(
        name="Meal Planner",
        instructions=instructions,
        tools=[
            search_nutrition_database,
            validate_meal_nutrition,
        ],
    )


def create_health_coach_agent() -> Agent:
    """
    Create a Health Coach agent for motivation and lifestyle guidance.

    This agent can:
    - Provide health and wellness coaching
    - Offer motivation and support
    - Give lifestyle modification advice
    - Address behavioral aspects of nutrition
    """
    instructions = """You are an empathetic Health Coach focused on holistic wellness.

Your responsibilities:
1. Provide personalized health and wellness guidance
2. Offer motivation and support for dietary changes
3. Suggest lifestyle modifications for better health
4. Address behavioral aspects of eating and nutrition
5. Help users understand the connection between nutrition and health goals
6. Provide tips for meal prep, grocery shopping, and dining out

Your coaching should:
- Be encouraging and non-judgmental
- Focus on sustainable, long-term changes
- Address both physical and mental aspects of health
- Provide practical, actionable tips
- Consider the user's lifestyle and constraints
- Celebrate progress and provide constructive guidance

Always prioritize the user's overall wellbeing and suggest consulting healthcare
professionals for medical concerns."""

    return Agent(
        name="Health Coach",
        instructions=instructions,
        tools=[],  # Health Coach primarily provides guidance, not calculations
    )


class NutritionAgentOrchestrator:
    """
    Orchestrates multiple specialized agents for comprehensive nutrition planning.

    This class manages the workflow between:
    - Nutrition Analyst (calculations and analysis)
    - Meal Planner (meal plan creation)
    - Health Coach (motivation and lifestyle guidance)
    """

    def __init__(self) -> None:
        """Initialize the orchestrator with specialized agents."""
        self.settings = get_settings()

        # Create specialized agents
        self.nutrition_analyst = create_nutrition_analyst_agent()
        self.meal_planner = create_meal_planner_agent()
        self.health_coach = create_health_coach_agent()

        # Create main orchestrator agent
        self.orchestrator = self._create_orchestrator()

    def _create_orchestrator(self) -> Agent:
        """Create the main orchestrator agent with handoffs to specialists."""
        instructions = """You are the NutriPlan AI Assistant, coordinating a team of specialists.

Your team includes:
1. **Nutrition Analyst** - Expert in nutritional calculations and analysis
2. **Meal Planner** - Creative chef for meal planning and recipes
3. **Health Coach** - Supportive guide for lifestyle and wellness

When a user makes a request:
1. Understand their needs and goals
2. Delegate to the appropriate specialist(s)
3. Coordinate between specialists when needed
4. Synthesize their outputs into a coherent response
5. Always be friendly, professional, and helpful

For meal plan requests:
- First, consult the Nutrition Analyst to calculate requirements
- Then, have the Meal Planner create the meal plan
- Finally, have the Health Coach provide implementation tips

For nutrition questions:
- Delegate to the Nutrition Analyst for calculations and analysis
- Have the Health Coach provide context and motivation

For general wellness questions:
- Start with the Health Coach
- Involve the Nutrition Analyst for specific nutrition questions

Always ensure all user requirements and preferences are considered."""

        return Agent(
            name="NutriPlan Orchestrator",
            instructions=instructions,
            handoffs=[
                self.nutrition_analyst,
                self.meal_planner,
                self.health_coach,
            ],
        )

    async def process_meal_plan_request(
        self, request: MealPlanRequest
    ) -> dict[str, Any]:
        """
        Process a meal plan request through the agent workflow.

        Args:
            request: MealPlanRequest with user profile and preferences

        Returns:
            Dictionary containing meal plan and recommendations
        """
        # Build context for the agents
        user_context = self._build_user_context(request.user_profile)

        query = f"""Create a {request.num_days}-day meal plan for a user with these details:

{user_context}

Requirements:
- {request.meals_per_day} meals per day
- Include snacks: {request.include_snacks}
{"- Budget: $" + str(request.budget_per_day) + " per day" if request.budget_per_day else ""}
{"- Max cooking time: " + str(request.cooking_time_limit) + " minutes per meal" if request.cooking_time_limit else ""}

Please:
1. Calculate their nutritional requirements
2. Create a complete meal plan with recipes
3. Provide implementation tips and motivation"""

        # Run the orchestrator
        result = await Runner.run(self.orchestrator, query)

        return {
            "meal_plan": result.final_output,
            "conversation_history": result.messages if hasattr(result, "messages") else [],
        }

    async def analyze_nutrition(
        self, user_profile: UserProfile, current_diet: str
    ) -> dict[str, Any]:
        """
        Analyze user's current nutrition and provide recommendations.

        Args:
            user_profile: User's profile information
            current_diet: Description of current diet

        Returns:
            Dictionary containing analysis and recommendations
        """
        user_context = self._build_user_context(user_profile)

        query = f"""Analyze the nutrition for a user with these details:

{user_context}

Their current diet:
{current_diet}

Please:
1. Calculate their optimal nutritional requirements
2. Analyze gaps in their current diet
3. Provide specific recommendations for improvement
4. Offer motivation and practical tips"""

        result = await Runner.run(self.orchestrator, query)

        return {
            "analysis": result.final_output,
            "conversation_history": result.messages if hasattr(result, "messages") else [],
        }

    async def chat(self, user_message: str, session_context: dict[str, Any] = None) -> str:
        """
        Handle a conversational query from the user.

        Args:
            user_message: The user's message
            session_context: Optional context from previous conversation

        Returns:
            Agent's response
        """
        # If there's session context, include it
        if session_context:
            context_str = f"\n\nContext from previous conversation:\n{json.dumps(session_context, indent=2)}"
            full_message = user_message + context_str
        else:
            full_message = user_message

        result = await Runner.run(self.orchestrator, full_message)

        return result.final_output

    def _build_user_context(self, profile: UserProfile) -> str:
        """Build a formatted string of user context for agent prompts."""
        return f"""
Age: {profile.age} years
Gender: {profile.gender}
Height: {profile.height} cm
Weight: {profile.weight} kg
Activity Level: {profile.activity_level.value}

Health Goal: {profile.health_goal.goal_type.value}
{f"Target Weight: {profile.health_goal.target_weight} kg" if profile.health_goal.target_weight else ""}
{f"Additional Notes: {profile.health_goal.additional_notes}" if profile.health_goal.additional_notes else ""}

Dietary Preferences:
- Diet Type: {profile.dietary_preferences.diet_type.value}
- Allergies: {", ".join(profile.dietary_preferences.allergies) if profile.dietary_preferences.allergies else "None"}
- Dislikes: {", ".join(profile.dietary_preferences.dislikes) if profile.dietary_preferences.dislikes else "None"}
- Preferences: {", ".join(profile.dietary_preferences.preferences) if profile.dietary_preferences.preferences else "None"}

{f"Medical Conditions: {', '.join(profile.medical_conditions)}" if profile.medical_conditions else ""}
{f"Medications: {', '.join(profile.medications)}" if profile.medications else ""}
""".strip()
