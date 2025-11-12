import { Link } from 'react-router-dom'
import { MessageSquare, CalendarDays, Sparkles } from 'lucide-react'

const HomePage = () => {
  return (
    <div className="min-h-screen flex flex-col">
      {/* Header */}
      <header className="bg-white/80 backdrop-blur-sm border-b border-gray-200 sticky top-0 z-10">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-2">
              <Sparkles className="w-8 h-8 text-primary-600" />
              <h1 className="text-2xl font-bold text-gray-900">NutriPlan Agent</h1>
            </div>
            <nav className="flex gap-4">
              <Link
                to="/chat"
                className="px-4 py-2 text-gray-700 hover:text-primary-600 transition-colors"
              >
                Chat
              </Link>
              <Link
                to="/meal-plan"
                className="px-4 py-2 text-gray-700 hover:text-primary-600 transition-colors"
              >
                Meal Plans
              </Link>
            </nav>
          </div>
        </div>
      </header>

      {/* Hero Section */}
      <main className="flex-1 flex items-center justify-center px-4">
        <div className="max-w-4xl mx-auto text-center">
          <div className="inline-flex items-center gap-2 bg-primary-100 text-primary-700 px-4 py-2 rounded-full text-sm font-medium mb-8">
            <Sparkles className="w-4 h-4" />
            <span>Powered by OpenAI Agents SDK</span>
          </div>

          <h2 className="text-5xl md:text-6xl font-bold text-gray-900 mb-6">
            Your AI-Powered
            <br />
            <span className="text-primary-600">Nutrition Assistant</span>
          </h2>

          <p className="text-xl text-gray-600 mb-12 max-w-2xl mx-auto">
            Get personalized meal plans, nutrition analysis, and expert guidance from our
            team of AI nutrition specialists.
          </p>

          <div className="grid md:grid-cols-2 gap-6 max-w-3xl mx-auto">
            {/* Chat Card */}
            <Link
              to="/chat"
              className="card hover:shadow-lg transition-all group cursor-pointer"
            >
              <div className="flex flex-col items-center text-center">
                <div className="w-16 h-16 bg-primary-100 rounded-full flex items-center justify-center mb-4 group-hover:bg-primary-200 transition-colors">
                  <MessageSquare className="w-8 h-8 text-primary-600" />
                </div>
                <h3 className="text-xl font-semibold text-gray-900 mb-2">
                  Chat with AI Nutritionist
                </h3>
                <p className="text-gray-600">
                  Ask questions, get instant nutrition advice, and receive personalized
                  recommendations
                </p>
              </div>
            </Link>

            {/* Meal Plan Card */}
            <Link
              to="/meal-plan"
              className="card hover:shadow-lg transition-all group cursor-pointer"
            >
              <div className="flex flex-col items-center text-center">
                <div className="w-16 h-16 bg-blue-100 rounded-full flex items-center justify-center mb-4 group-hover:bg-blue-200 transition-colors">
                  <CalendarDays className="w-8 h-8 text-blue-600" />
                </div>
                <h3 className="text-xl font-semibold text-gray-900 mb-2">
                  Generate Meal Plans
                </h3>
                <p className="text-gray-600">
                  Create custom meal plans tailored to your goals, preferences, and dietary
                  needs
                </p>
              </div>
            </Link>
          </div>

          {/* Features */}
          <div className="mt-16 grid md:grid-cols-3 gap-8 max-w-3xl mx-auto">
            <div className="text-center">
              <div className="text-3xl font-bold text-primary-600 mb-2">3</div>
              <div className="text-gray-600">Specialized AI Agents</div>
            </div>
            <div className="text-center">
              <div className="text-3xl font-bold text-primary-600 mb-2">24/7</div>
              <div className="text-gray-600">Always Available</div>
            </div>
            <div className="text-center">
              <div className="text-3xl font-bold text-primary-600 mb-2">100%</div>
              <div className="text-gray-600">Personalized</div>
            </div>
          </div>
        </div>
      </main>

      {/* Footer */}
      <footer className="bg-white/80 backdrop-blur-sm border-t border-gray-200 py-8">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 text-center text-gray-600">
          <p>NutriPlan Agent v0.1.0 - Built with OpenAI Agents SDK</p>
        </div>
      </footer>
    </div>
  )
}

export default HomePage
