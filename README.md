# AgroVision AI: AI-based crop disease detection

React + Vite + Tailwind (JavaScript) · FastAPI · TensorFlow (MobileNetV2) · Supabase.

> AI-assisted screening results only. Not a replacement for agricultural experts.

## Requirements
Node.js 22.12+, Python 3.11 (for TensorFlow), Git.

## 1. Run locally (demo mode works without a model or database)
Terminal 1, backend:
```bash
cd backend
python -m venv .venv
# Windows: .venv\Scripts\activate     macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
copy .env.example .env      # macOS/Linux: cp .env.example .env
uvicorn app.main:app --reload --port 8000
```
Terminal 2, frontend:
```bash
cd frontend
npm install
copy .env.example .env      # macOS/Linux: cp .env.example .env
npm run dev
```
Open http://localhost:5173.

## 2. Supabase (scan history)
1. Create a project at supabase.com.
2. Run `supabase/schema.sql` in the SQL Editor.
3. Put the Project URL and the **secret** (or legacy service_role) key in `backend/.env`. Restart the backend.

Only real predictions are saved, never demo results. Images are not stored.

## 3. Train the model
From the project root, with the backend virtual environment active:
```bash
git clone --depth 1 https://github.com/spMohanty/PlantVillage-Dataset
python ml/prepare_data.py --source PlantVillage-Dataset/raw/color
python ml/train.py
```
This creates `backend/models/model.keras` and `labels.json`. Restart the backend and demo mode ends.
Training on a CPU can take hours; Google Colab with a GPU is faster (copy the project there, then download both files).
Keep the cloned dataset out of Git (move it outside the project folder).

**Limitations:** PlantVillage photos have plain backgrounds, so accuracy on real field photos is usually much lower than test accuracy. The model also cannot recognise "not a leaf" or unsupported crops and may still answer confidently.

## 4. Push to GitHub
```bash
git init
git add .
git commit -m "AgroVision AI"
git branch -M main
git remote add origin https://github.com/YOUR-NAME/AgroVision-AI.git
git push -u origin main
```
After training, the model is ignored by Git. To deploy it from GitHub:
`git add -f backend/models/model.keras backend/models/labels.json`, then commit and push.

## 5. Deploy
**Backend** (any Docker host with about 2 GB RAM):
- Render: New > Blueprint, select the repo (`render.yaml`). Check current plan prices.
- Hugging Face Spaces: create a Docker Space, upload the contents of `backend/` (model files need Git LFS), and add a README with `sdk: docker` and `app_port: 7860`. Check current free-tier terms.

Set `FRONTEND_ORIGIN`, `SUPABASE_URL`, `SUPABASE_SERVICE_KEY`, `DEMO_MODE=false`.

**Frontend** (Vercel): import the repo, set Root Directory to `frontend`, add `VITE_API_URL=https://your-backend-url`, deploy. Then set the backend's `FRONTEND_ORIGIN` to the Vercel URL.

## Tests
```bash
cd backend
pip install pytest
python -m pytest
```

## Notes
- History is tied to a random ID in the browser. It is not authentication; clearing browser data loses access.
- The public API has no rate limiting; add it before heavy public use.
- Disease names and symptoms are in English; interface and general advice are in English, Hindi and Marathi. Have a native speaker and an agriculture expert review the text.
