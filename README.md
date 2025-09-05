🚀 Simulatics-AI

Simulatics-AI is a ROS2 + AI powered simulation system that lets you control and visualize robotic simulations through a modern web frontend and backend orchestrator.
It integrates ROS2 Humble, turtlesim, Docker, and an AI assistant to generate and run simulation commands.

✨ Features

🐢 ROS2 Humble with turtlesim simulation

🤖 AI-powered orchestration to convert natural language into ROS commands

🌐 Web frontend (Next.js 15) for user interaction

⚡ FastAPI backend for request orchestration and LLM integration

🐳 Docker + docker-compose setup for reproducible environment

🔒 Secure .env management (with .env.example for reference)

📂 Project Structure
Simulatics-AI/
│
├── backend/                  # FastAPI backend (LLM + orchestrator)
│   ├── main.py
│   ├── llm_adapter.py
│   ├── orchestrator.py
│   ├── validator.py
│   ├── requirements.txt
│   └── Dockerfile.api
│
├── frontend/rosai/           # Next.js frontend
│
├── sandbox/                  # ROS2 sandbox (turtlesim + user nodes)
│   ├── Dockerfile.sandbox
│   └── ros_entry/user_pkg/
│       ├── package.xml
│       ├── setup.py
│       └── user_node.py
│
├── scripts/                  # Helper scripts
│   ├── deploy_simulation.py
│   ├── fetch_llm_code.py
│   ├── run_gazebo.py
│   └── utils.py
│
├── docker-compose.yml        # Compose file to run all services
├── .env.example              # Example environment variables
├── .gitignore
└── README.md

⚙️ Setup Instructions
1. Clone the repository
git clone https://github.com/<your-username>/Simulatics-AI.git
cd Simulatics-AI

2. Configure environment variables

Create a .env file by copying the example:

cp .env.example .env


Then fill in your actual values:

OPENAI_API_KEY=your_real_api_key_here
BACKEND_PORT=8000
FRONTEND_PORT=3000
SANDBOX_PORT=11345


⚠️ Never commit your real .env file.

3. Run with Docker Compose

Build and run everything:

docker-compose up --build


This will start:

🖥️ Frontend → http://localhost:3000

⚙️ Backend (FastAPI) → http://localhost:8000

🐢 Sandbox (ROS2 + turtlesim) inside container

💻 Development Workflow

If you are actively coding:

# Start frontend (Next.js)
cd frontend/rosai
npm install
npm run dev

# Start backend (FastAPI)
cd backend
pip install -r requirements.txt
uvicorn main:app --reload


Sandbox still runs via Docker (docker-compose up sandbox).

📸 Screenshots

(Add screenshots here after you run the frontend, e.g., /simulation page with turtle movement.)

🛡️ Security

.env is ignored by Git.

Example variables are provided in .env.example.

Never commit API keys.

📌 Roadmap

 Support Gazebo-based simulations

 Multi-robot orchestration

 User authentication system

 Cloud deployment (GitHub Actions + DockerHub)

🤝 Contributing

Contributions welcome! Fork the repo and create a PR 🚀
