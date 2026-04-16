# DescribeAI — AI Product Description Writer

An AI-powered web app that generates 3 SEO-optimised product descriptions from simple inputs. Built with FastAPI + Claude API + HTML/CSS/JS.

---

## Project Structure

```
describeai/
├── backend/
│   ├── main.py           ← FastAPI app + Claude API integration
│   ├── requirements.txt  ← Python dependencies
│   ├── render.yaml       ← Render deployment config
│   ├── .env.example      ← Copy to .env for local dev
│   └── .gitignore
└── frontend/
    └── index.html        ← Complete frontend (deploy to Vercel)
```

---

## Day 2: Run Locally

### 1. Set up the backend

```bash
cd backend
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Add your API key

```bash
cp .env.example .env
# Open .env and paste your Anthropic API key
```

Get your key at: https://console.anthropic.com

### 3. Start the backend

```bash
uvicorn main:app --reload
```

Backend runs at: http://localhost:8000
API docs at: http://localhost:8000/docs  ← interactive Swagger UI

### 4. Open the frontend

Just open `frontend/index.html` in your browser. It calls `localhost:8000` automatically.

---

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Health check |
| GET | `/health` | Health check |
| POST | `/generate` | Generate 3 product descriptions |

### POST /generate — Request body

```json
{
  "product_name": "Handmade Ceramic Mug",
  "category": "Home & Kitchen",
  "features": "350ml, dishwasher safe, earthy glaze, handmade",
  "audience": "coffee lovers",
  "tone": "Professional"
}
```

### POST /generate — Response

```json
{
  "variations": [
    { "tone": "Professional", "description": "..." },
    { "tone": "SEO-Optimised", "description": "..." },
    { "tone": "Short & Punchy", "description": "..." }
  ]
}
```

---

## Day 3: Deploy

- **Backend** → Render.com (free tier) — add `ANTHROPIC_API_KEY` in dashboard
- **Frontend** → Vercel (free tier) — update `API_BASE` in index.html to your Render URL

---

## Tech Stack

| Layer | Tech |
|-------|------|
| Frontend | HTML, Tailwind CSS, Vanilla JS |
| Backend | Python, FastAPI |
| AI | Anthropic Claude API |
| Deployment | Vercel (frontend) + Render (backend) |
