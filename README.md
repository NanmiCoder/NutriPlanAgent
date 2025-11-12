# NutriPlan Agent 🥗

> Modern AI-powered nutrition planning system using OpenAI Agents SDK

NutriPlan Agent is a sophisticated nutrition planning application that leverages the power of AI agents to provide personalized meal plans, nutrition analysis, and health coaching. Built with the latest OpenAI Agents SDK, it features a multi-agent architecture where specialized AI agents collaborate to deliver comprehensive nutrition guidance.

## ✨ Features

### 🤖 Multi-Agent Architecture

- **Nutrition Analyst**: Expert in nutritional calculations, BMR/TDEE computation, and macro distribution
- **Meal Planner**: Creative chef specializing in personalized meal plans and recipes
- **Health Coach**: Supportive guide providing lifestyle advice and motivation
- **Orchestrator**: Coordinates specialist agents for comprehensive responses

### 🎯 Core Capabilities

- **Personalized Meal Plans**: Generate custom meal plans based on your profile, goals, and preferences
- **Nutrition Analysis**: Calculate BMR, TDEE, and optimal macronutrient distribution
- **Conversational AI**: Natural language chat interface for nutrition questions
- **Dietary Preferences**: Support for various diets (vegan, keto, paleo, etc.)
- **Health Goals**: Tailored plans for weight loss, muscle gain, or general health

### 🛠️ Technology Stack

**Backend:**
- Python 3.11+
- [OpenAI Agents SDK](https://github.com/openai/openai-agents-python) - Modern multi-agent framework
- FastAPI - High-performance web framework
- Pydantic - Data validation
- PostgreSQL - Database (optional)
- Redis - Caching (optional)

**Frontend:**
- React 18 + TypeScript
- Vite - Build tool
- Tailwind CSS - Styling
- React Router - Navigation
- Axios - HTTP client

**DevOps:**
- Docker & Docker Compose
- Nginx - Production server
- GitHub Actions - CI/CD (planned)

## 📁 Project Structure

```
NutriPlanAgent/
├── backend/
│   ├── src/
│   │   ├── agents/          # AI agent implementations
│   │   │   └── nutrition_agents.py
│   │   ├── api/             # FastAPI routes
│   │   │   └── routes.py
│   │   ├── models/          # Pydantic schemas
│   │   │   └── schemas.py
│   │   ├── tools/           # Agent tools (calculations)
│   │   │   └── nutrition_tools.py
│   │   ├── config.py        # Configuration management
│   │   └── main.py          # Application entry point
│   └── tests/               # Test suite
├── frontend/
│   ├── src/
│   │   ├── components/      # React components
│   │   ├── pages/           # Page components
│   │   ├── services/        # API services
│   │   ├── types/           # TypeScript types
│   │   └── App.tsx          # Main app component
│   └── package.json
├── docker-compose.yml       # Docker orchestration
├── Dockerfile.backend       # Backend container
├── Dockerfile.frontend      # Frontend container
├── pyproject.toml          # Python dependencies
├── Makefile                # Development commands
└── README.md
```

## 🚀 Quick Start

### Prerequisites

- Python 3.11 or higher
- Node.js 18 or higher
- Docker & Docker Compose (for containerized deployment)
- OpenAI API key

### Option 1: Docker (Recommended)

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd NutriPlanAgent
   ```

2. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env and add your OpenAI API key
   ```

3. **Start all services**
   ```bash
   make start
   # or
   docker-compose up -d
   ```

4. **Access the application**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - API Documentation: http://localhost:8000/docs

### Option 2: Local Development

1. **Clone and setup**
   ```bash
   git clone <repository-url>
   cd NutriPlanAgent
   ```

2. **Backend setup**
   ```bash
   # Create virtual environment
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate

   # Install dependencies
   pip install -e ".[dev]"

   # Set up environment
   cp .env.example .env
   # Edit .env and add your OpenAI API key

   # Run backend
   cd backend
   uvicorn src.main:app --reload
   ```

3. **Frontend setup** (in a new terminal)
   ```bash
   cd frontend
   npm install
   npm run dev
   ```

4. **Access the application**
   - Frontend: http://localhost:3000
   - Backend: http://localhost:8000

## 📖 Usage

### Chat Interface

1. Navigate to the Chat page
2. Ask nutrition questions like:
   - "What should I eat to lose weight?"
   - "Create a vegetarian meal plan for me"
   - "How many calories should I consume daily?"

### Meal Plan Generator

1. Navigate to the Meal Plan page
2. Fill in your profile:
   - Age, gender, height, weight
   - Activity level
   - Health goals
   - Dietary preferences
3. Click "Generate Meal Plan"
4. Receive a personalized meal plan with recipes

### API Usage

The backend provides a RESTful API. See the interactive documentation at `http://localhost:8000/docs`.

**Example: Chat with Agent**
```bash
curl -X POST "http://localhost:8000/api/v1/chat" \
  -H "Content-Type: application/json" \
  -d '{
    "message": "What are good protein sources for vegans?",
    "user_id": "user123"
  }'
```

**Example: Generate Meal Plan**
```bash
curl -X POST "http://localhost:8000/api/v1/meal-plan" \
  -H "Content-Type: application/json" \
  -d @meal_plan_request.json
```

## 🧪 Testing

```bash
# Run all tests
make test
# or
pytest

# Run with coverage
pytest --cov=backend/src --cov-report=html
```

## 🔧 Development

### Available Make Commands

```bash
make help          # Show all available commands
make install       # Install dependencies
make dev           # Run development servers
make build         # Build Docker containers
make start         # Start all services
make stop          # Stop all services
make clean         # Clean up containers and caches
make test          # Run tests
make lint          # Run linters
make format        # Format code
```

### Code Quality

The project uses:
- **Ruff** - Fast Python linter
- **Black** - Code formatter
- **mypy** - Static type checker
- **ESLint** - JavaScript/TypeScript linter
- **Prettier** - Frontend code formatter

Run quality checks:
```bash
make lint
make format
```

## 🏗️ Architecture

### Agent Workflow

```
User Query
    ↓
Orchestrator Agent
    ↓
┌─────────────┬──────────────┬──────────────┐
│  Nutrition  │     Meal     │   Health     │
│   Analyst   │   Planner    │    Coach     │
└─────────────┴──────────────┴──────────────┘
    ↓
Coordinated Response
    ↓
User
```

### Key Components

1. **Agent System** (`backend/src/agents/`)
   - Multi-agent orchestration using OpenAI Agents SDK
   - Specialized agents with focused responsibilities
   - Automatic handoffs between agents

2. **Tools** (`backend/src/tools/`)
   - BMR/TDEE calculators
   - Macro distribution algorithms
   - Nutrition validation functions

3. **API Layer** (`backend/src/api/`)
   - RESTful endpoints
   - Request/response validation
   - Error handling

4. **Frontend** (`frontend/src/`)
   - Modern React with TypeScript
   - Responsive design with Tailwind CSS
   - Real-time chat interface

## 🔐 Environment Variables

Create a `.env` file based on `.env.example`:

```env
# Required
OPENAI_API_KEY=sk-...

# Optional (defaults provided)
OPENAI_MODEL=gpt-4o-2024-11-20
DEBUG=True
DATABASE_URL=postgresql+asyncpg://...
REDIS_URL=redis://localhost:6379/0
```

## 📝 API Documentation

Once the backend is running, visit:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### Main Endpoints

- `POST /api/v1/chat` - Chat with the AI assistant
- `POST /api/v1/meal-plan` - Generate a meal plan
- `POST /api/v1/nutrition/analyze` - Analyze nutrition
- `POST /api/v1/nutrition/query` - Answer nutrition questions
- `GET /health` - Health check

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Run tests and linters (`make test && make lint`)
5. Commit your changes (`git commit -m 'Add amazing feature'`)
6. Push to the branch (`git push origin feature/amazing-feature`)
7. Open a Pull Request

## 📄 License

This project is licensed under the GNU General Public License v3.0 - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [OpenAI Agents SDK](https://github.com/openai/openai-agents-python) - Modern agent framework
- [FastAPI](https://fastapi.tiangolo.com/) - High-performance web framework
- [React](https://react.dev/) - Frontend library
- [Tailwind CSS](https://tailwindcss.com/) - Utility-first CSS framework

## 📞 Support

For issues, questions, or suggestions:
- Open an issue on GitHub
- Check the documentation at http://localhost:8000/docs

## 🗺️ Roadmap

- [ ] User authentication and profiles
- [ ] Meal plan history and favorites
- [ ] Shopping list generation
- [ ] Nutrition tracking and progress monitoring
- [ ] Mobile app (React Native)
- [ ] Integration with fitness trackers
- [ ] Multi-language support
- [ ] Recipe recommendations based on available ingredients
- [ ] Meal photo analysis using vision models

---

Built with ❤️ using OpenAI Agents SDK