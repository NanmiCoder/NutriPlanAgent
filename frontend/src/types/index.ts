export interface Message {
  role: 'user' | 'assistant'
  content: string
  timestamp: string
}

export interface UserProfile {
  user_id: string
  age: number
  gender: string
  height: number
  weight: number
  activity_level: 'sedentary' | 'light' | 'moderate' | 'active' | 'very_active'
  health_goal: {
    goal_type: 'weight_loss' | 'weight_gain' | 'muscle_gain' | 'maintain' | 'general_health' | 'athletic_performance'
    target_weight?: number
    target_date?: string
    additional_notes?: string
  }
  dietary_preferences: {
    diet_type: 'omnivore' | 'vegetarian' | 'vegan' | 'pescatarian' | 'keto' | 'paleo' | 'mediterranean'
    allergies: string[]
    dislikes: string[]
    preferences: string[]
  }
  medical_conditions?: string[]
  medications?: string[]
}

export interface MealPlanRequest {
  user_profile: UserProfile
  num_days: number
  meals_per_day: number
  include_snacks: boolean
  budget_per_day?: number
  cooking_time_limit?: number
}

export interface ChatRequest {
  message: string
  user_id: string
  session_context?: Record<string, any>
}

export interface ChatResponse {
  user_id: string
  message: string
  response: string
  timestamp: string
}
