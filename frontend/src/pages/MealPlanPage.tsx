import { useState } from 'react'
import { Link } from 'react-router-dom'
import { Home, Sparkles, Loader2 } from 'lucide-react'
import toast from 'react-hot-toast'
import { mealPlanApi } from '@/services/api'

const MealPlanPage = () => {
  const [isLoading, setIsLoading] = useState(false)
  const [result, setResult] = useState<any>(null)

  const [formData, setFormData] = useState({
    age: 30,
    gender: 'male',
    height: 175,
    weight: 75,
    activity_level: 'moderate',
    goal_type: 'maintain',
    diet_type: 'omnivore',
    num_days: 3,
    meals_per_day: 3,
    include_snacks: true,
  })

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setIsLoading(true)
    setResult(null)

    try {
      const request = {
        user_profile: {
          user_id: 'demo-user',
          age: formData.age,
          gender: formData.gender,
          height: formData.height,
          weight: formData.weight,
          activity_level: formData.activity_level,
          health_goal: {
            goal_type: formData.goal_type,
          },
          dietary_preferences: {
            diet_type: formData.diet_type,
            allergies: [],
            dislikes: [],
            preferences: [],
          },
        },
        num_days: formData.num_days,
        meals_per_day: formData.meals_per_day,
        include_snacks: formData.include_snacks,
      }

      const response = await mealPlanApi.create(request)
      setResult(response)
      toast.success('Meal plan generated successfully!')
    } catch (error) {
      console.error('Error generating meal plan:', error)
      toast.error('Failed to generate meal plan. Please try again.')
    } finally {
      setIsLoading(false)
    }
  }

  return (
    <div className="min-h-screen flex flex-col">
      {/* Header */}
      <header className="bg-white/80 backdrop-blur-sm border-b border-gray-200 sticky top-0 z-10">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-2">
              <Sparkles className="w-6 h-6 text-primary-600" />
              <h1 className="text-xl font-bold text-gray-900">Generate Meal Plan</h1>
            </div>
            <Link to="/" className="p-2 hover:bg-gray-100 rounded-lg transition-colors">
              <Home className="w-5 h-5 text-gray-600" />
            </Link>
          </div>
        </div>
      </header>

      {/* Content */}
      <main className="flex-1 overflow-y-auto py-8">
        <div className="max-w-4xl mx-auto px-4">
          <div className="grid md:grid-cols-2 gap-8">
            {/* Form */}
            <div className="card">
              <h2 className="text-2xl font-bold text-gray-900 mb-6">Your Profile</h2>
              <form onSubmit={handleSubmit} className="space-y-4">
                <div className="grid grid-cols-2 gap-4">
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-1">
                      Age
                    </label>
                    <input
                      type="number"
                      value={formData.age}
                      onChange={(e) =>
                        setFormData({ ...formData, age: parseInt(e.target.value) })
                      }
                      className="input"
                      required
                    />
                  </div>
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-1">
                      Gender
                    </label>
                    <select
                      value={formData.gender}
                      onChange={(e) => setFormData({ ...formData, gender: e.target.value })}
                      className="input"
                    >
                      <option value="male">Male</option>
                      <option value="female">Female</option>
                    </select>
                  </div>
                </div>

                <div className="grid grid-cols-2 gap-4">
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-1">
                      Height (cm)
                    </label>
                    <input
                      type="number"
                      value={formData.height}
                      onChange={(e) =>
                        setFormData({ ...formData, height: parseInt(e.target.value) })
                      }
                      className="input"
                      required
                    />
                  </div>
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-1">
                      Weight (kg)
                    </label>
                    <input
                      type="number"
                      value={formData.weight}
                      onChange={(e) =>
                        setFormData({ ...formData, weight: parseInt(e.target.value) })
                      }
                      className="input"
                      required
                    />
                  </div>
                </div>

                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">
                    Activity Level
                  </label>
                  <select
                    value={formData.activity_level}
                    onChange={(e) =>
                      setFormData({ ...formData, activity_level: e.target.value })
                    }
                    className="input"
                  >
                    <option value="sedentary">Sedentary</option>
                    <option value="light">Light</option>
                    <option value="moderate">Moderate</option>
                    <option value="active">Active</option>
                    <option value="very_active">Very Active</option>
                  </select>
                </div>

                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">
                    Health Goal
                  </label>
                  <select
                    value={formData.goal_type}
                    onChange={(e) => setFormData({ ...formData, goal_type: e.target.value })}
                    className="input"
                  >
                    <option value="weight_loss">Weight Loss</option>
                    <option value="weight_gain">Weight Gain</option>
                    <option value="muscle_gain">Muscle Gain</option>
                    <option value="maintain">Maintain</option>
                    <option value="general_health">General Health</option>
                  </select>
                </div>

                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">
                    Diet Type
                  </label>
                  <select
                    value={formData.diet_type}
                    onChange={(e) => setFormData({ ...formData, diet_type: e.target.value })}
                    className="input"
                  >
                    <option value="omnivore">Omnivore</option>
                    <option value="vegetarian">Vegetarian</option>
                    <option value="vegan">Vegan</option>
                    <option value="pescatarian">Pescatarian</option>
                    <option value="keto">Keto</option>
                    <option value="paleo">Paleo</option>
                  </select>
                </div>

                <div className="grid grid-cols-2 gap-4">
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-1">
                      Number of Days
                    </label>
                    <input
                      type="number"
                      min="1"
                      max="7"
                      value={formData.num_days}
                      onChange={(e) =>
                        setFormData({ ...formData, num_days: parseInt(e.target.value) })
                      }
                      className="input"
                    />
                  </div>
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-1">
                      Meals per Day
                    </label>
                    <input
                      type="number"
                      min="1"
                      max="6"
                      value={formData.meals_per_day}
                      onChange={(e) =>
                        setFormData({
                          ...formData,
                          meals_per_day: parseInt(e.target.value),
                        })
                      }
                      className="input"
                    />
                  </div>
                </div>

                <div className="flex items-center">
                  <input
                    type="checkbox"
                    id="snacks"
                    checked={formData.include_snacks}
                    onChange={(e) =>
                      setFormData({ ...formData, include_snacks: e.target.checked })
                    }
                    className="w-4 h-4 text-primary-600 rounded"
                  />
                  <label htmlFor="snacks" className="ml-2 text-sm text-gray-700">
                    Include snacks
                  </label>
                </div>

                <button type="submit" disabled={isLoading} className="btn-primary w-full">
                  {isLoading ? (
                    <span className="flex items-center justify-center gap-2">
                      <Loader2 className="w-5 h-5 animate-spin" />
                      Generating...
                    </span>
                  ) : (
                    'Generate Meal Plan'
                  )}
                </button>
              </form>
            </div>

            {/* Result */}
            <div className="card">
              <h2 className="text-2xl font-bold text-gray-900 mb-6">Your Meal Plan</h2>
              {!result && !isLoading && (
                <div className="text-center text-gray-500 py-12">
                  <p>Fill out the form and click "Generate Meal Plan" to get started</p>
                </div>
              )}

              {isLoading && (
                <div className="flex flex-col items-center justify-center py-12">
                  <Loader2 className="w-12 h-12 animate-spin text-primary-600 mb-4" />
                  <p className="text-gray-600">
                    Creating your personalized meal plan...
                  </p>
                </div>
              )}

              {result && (
                <div className="space-y-4">
                  <div className="bg-primary-50 border border-primary-200 rounded-lg p-4">
                    <p className="text-sm text-primary-800 whitespace-pre-wrap">
                      {result.meal_plan}
                    </p>
                  </div>
                </div>
              )}
            </div>
          </div>
        </div>
      </main>
    </div>
  )
}

export default MealPlanPage
