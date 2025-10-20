Step 1 – Start the backend (FastAPI + PostgreSQL)

Open Terminal 1

cd ~/Desktop/"Notes App"/notes-backend
source .venv/bin/activate        # activate your virtual environment
uvicorn main:app --reload        # start FastAPI


Backend will run at 👉 http://127.0.0.1:8000

You can test it:

http://127.0.0.1:8000/
 → should show "Backend is running 🚀"

http://127.0.0.1:8000/docs
 → interactive API docs

🧩 Step 2 – Start the frontend (React + Vite)

Open a new Terminal 2

cd ~/Desktop/"Notes App"/notes-frontend
npm install            # (only needed the first time or if packages changed)
npm run dev


Frontend will run at 👉 http://127.0.0.1:5173

Make sure the backend is still running when you open this.