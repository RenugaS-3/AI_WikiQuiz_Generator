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
the requirements.txt 
fastapi==0.115.0
uvicorn==0.29.0
sqlalchemy==2.0.29
requests==2.31.0
beautifulsoup4==4.12.3
langchain-core==0.1.18
langchain-community==0.0.20
langchain-google-genai==0.3.0
python-dotenv==1.0.1
pymysql==1.1.0
