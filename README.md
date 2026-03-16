# Smart Course AI Platform

A premium course discovery platform that uses AI-powered semantic search and web scraping to help users find the best courses across Udemy, Coursera, and more.

## Tech Stack
- **Frontend**: React.js (Vite), Lucide Icons, Vanilla CSS (Premium Dark Theme)
- **Backend**: FastAPI (Python), SQLAlchemy (SQLite/PostgreSQL)
- **AI/Search**: ChromaDB (Vector Search), Sentence-Transformers (Embeddings)
- **Scraping**: BeautifulSoup4

## How to Run

### 1. Start the Backend
1. Open a terminal and navigate to the `backend` directory.
2. Activate the virtual environment:
   ```powershell
   .\venv\Scripts\activate
   ```
3. Run the FastAPI server:
   ```bash
   uvicorn main:app --reload
   ```
   *Note: On the first run, it will download the embedding model (approx 80MB).*

### 2. Start the Frontend
1. Open a new terminal and navigate to the `frontend` directory.
2. Install dependencies (if not already done):
   ```bash
   npm install
   ```
3. Run the development server:
   ```bash
   npm run dev
   ```
4. Open your browser to `http://localhost:5173`.

## Features
- **Intent-Based Search**: Search for "I want to start a career in data" instead of just keywords.
- **Dynamic Filters**: Filter by difficulty, pricing, and certificates.
- **Premium UI**: Modern dark mode with glassmorphism effects and smooth transitions.
- **Scraping**: Simulated real-time fetching from Coursera and Udemy.
