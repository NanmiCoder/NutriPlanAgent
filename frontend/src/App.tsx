import { BrowserRouter as Router, Routes, Route } from 'react-router-dom'
import { Toaster } from 'react-hot-toast'
import HomePage from './pages/HomePage'
import ChatPage from './pages/ChatPage'
import MealPlanPage from './pages/MealPlanPage'

function App() {
  return (
    <Router>
      <div className="min-h-screen bg-gradient-to-br from-green-50 via-white to-blue-50">
        <Toaster position="top-right" />
        <Routes>
          <Route path="/" element={<HomePage />} />
          <Route path="/chat" element={<ChatPage />} />
          <Route path="/meal-plan" element={<MealPlanPage />} />
        </Routes>
      </div>
    </Router>
  )
}

export default App
