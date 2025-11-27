# AI_WikiQuiz_Generator
The AI WikiQuiz Generator is a full-stack web application that allows users to enter any Wikipedia URL and automatically generate a clean and concise summary, AI-generated quiz questions. All generated results are stored securely in a database, enabling users to revisit summaries and quizzes anytime.
How to Run the project:

Backend:
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
Create .env with:
GEMINI_API_KEY=your_key
DATABASE_URL=mysql+pymysql://user:pass@localhost/dbname

Frontend:
cd frontend
npm install
npm run dev
Create .env with:
VITE_BACKEND_URL=http://127.0.0.1:8000
This project integrates web scraping, LLM-based quiz generation, MySQL storage, and a simple UI for viewing generated quizzes and history.
