"""API route handlers."""

from typing import Any

from fastapi import APIRouter, HTTPException, status
from loguru import logger

from ..agents import NutritionAgentOrchestrator
from ..models.schemas import (
    ChatMessage,
    ConversationSession,
    MealPlanRequest,
    NutritionQuery,
    UserProfile,
)

router = APIRouter()

# Global orchestrator instance
# In production, consider using dependency injection or singleton pattern
orchestrator = NutritionAgentOrchestrator()


@router.post("/meal-plan", response_model=dict[str, Any])
async def create_meal_plan(request: MealPlanRequest) -> dict[str, Any]:
    """
    Generate a personalized meal plan based on user profile and preferences.

    Args:
        request: MealPlanRequest containing user profile and plan parameters

    Returns:
        Generated meal plan with recipes and nutritional information
    """
    try:
        logger.info(f"Creating meal plan for user {request.user_profile.user_id}")
        result = await orchestrator.process_meal_plan_request(request)
        logger.info(f"Meal plan created successfully for user {request.user_profile.user_id}")
        return result
    except Exception as e:
        logger.error(f"Error creating meal plan: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to create meal plan: {str(e)}",
        )


@router.post("/nutrition/analyze")
async def analyze_nutrition(
    user_profile: UserProfile,
    current_diet_description: str,
) -> dict[str, Any]:
    """
    Analyze user's current nutrition and provide recommendations.

    Args:
        user_profile: User's profile information
        current_diet_description: Description of user's current diet

    Returns:
        Nutrition analysis with recommendations
    """
    try:
        logger.info(f"Analyzing nutrition for user {user_profile.user_id}")
        result = await orchestrator.analyze_nutrition(user_profile, current_diet_description)
        logger.info(f"Nutrition analysis completed for user {user_profile.user_id}")
        return result
    except Exception as e:
        logger.error(f"Error analyzing nutrition: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to analyze nutrition: {str(e)}",
        )


@router.post("/chat")
async def chat_with_agent(
    message: str,
    user_id: str,
    session_context: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """
    Chat with the NutriPlan AI assistant.

    Args:
        message: User's message
        user_id: User identifier
        session_context: Optional context from previous conversation

    Returns:
        Agent's response
    """
    try:
        logger.info(f"Processing chat message from user {user_id}")
        response = await orchestrator.chat(message, session_context)

        return {
            "user_id": user_id,
            "message": message,
            "response": response,
            "timestamp": ChatMessage(role="assistant", content=response).timestamp.isoformat(),
        }
    except Exception as e:
        logger.error(f"Error processing chat: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to process chat: {str(e)}",
        )


@router.get("/health")
async def health_check() -> dict[str, str]:
    """
    Health check endpoint.

    Returns:
        Service status
    """
    return {
        "status": "healthy",
        "service": "NutriPlan Agent API",
        "version": "0.1.0",
    }


@router.post("/nutrition/query")
async def nutrition_query(query: NutritionQuery) -> dict[str, Any]:
    """
    Answer a specific nutrition question.

    Args:
        query: Nutrition query with user context

    Returns:
        Answer with relevant information
    """
    try:
        logger.info(f"Processing nutrition query from user {query.user_id}")

        # Add context to the query if provided
        full_message = query.query
        if query.context:
            full_message += f"\n\nAdditional context: {query.context}"

        response = await orchestrator.chat(full_message)

        return {
            "user_id": query.user_id,
            "query": query.query,
            "answer": response,
        }
    except Exception as e:
        logger.error(f"Error processing nutrition query: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to process nutrition query: {str(e)}",
        )
