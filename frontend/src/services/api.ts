import axios from 'axios'
import { ChatRequest, ChatResponse, MealPlanRequest } from '@/types'

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000/api/v1'

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
})

export const chatApi = {
  sendMessage: async (request: ChatRequest): Promise<ChatResponse> => {
    const response = await api.post('/chat', request)
    return response.data
  },
}

export const mealPlanApi = {
  create: async (request: MealPlanRequest) => {
    const response = await api.post('/meal-plan', request)
    return response.data
  },
}

export const healthApi = {
  check: async () => {
    const response = await api.get('/health')
    return response.data
  },
}

export default api
