# 🚀 AI Hunger Games - Deployment Guide (Railway)

This guide walks you through deploying AI Hunger Games to Railway with **two services**: a Python backend and a React frontend.

## Prerequisites

- [Railway Account](https://railway.app/) (free tier available)
- [GitHub Account](https://github.com/) with this repo pushed
- Your **GROQ_API_KEY** ready

---

## Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    Railway Project                       │
│                                                          │
│  ┌──────────────────┐      ┌──────────────────┐         │
│  │   Backend API    │      │     Frontend     │         │
│  │   (Python)       │ ◄──► │     (React)      │         │
│  │   Port 8000      │      │     Static       │         │
│  └──────────────────┘      └──────────────────┘         │
│            │                        │                    │
│            ▼                        ▼                    │
│   api.your-app.railway.app  your-app.railway.app        │
└─────────────────────────────────────────────────────────┘
```

---

## Step 1: Push to GitHub

Make sure your code is pushed to GitHub:

```bash
git add .
git commit -m "Add Railway deployment configuration"
git push origin main
```

---

## Step 2: Create Railway Project

1. Go to [railway.app](https://railway.app/) and sign in
2. Click **"New Project"**
3. Select **"Deploy from GitHub repo"**
4. Authorize Railway to access your GitHub
5. Select your `AI-hunger-games` repository

---

## Step 3: Configure Backend Service

Railway will auto-detect your Python project. Configure it:

### Settings Tab:
- **Root Directory**: Leave empty (uses repo root)
- **Start Command**: `uvicorn backend.main:app --host 0.0.0.0 --port $PORT`

### Variables Tab (⚠️ IMPORTANT):
Add these environment variables:

| Variable | Value |
|----------|-------|
| `GROQ_API_KEY` | Your Groq API key |
| `CORS_ORIGINS` | `*` (or your frontend URL after deployment) |

### Generate Domain:
1. Go to **Settings** → **Networking**
2. Click **"Generate Domain"**
3. Copy the URL (e.g., `https://ai-hunger-games-backend-production.up.railway.app`)

---

## Step 4: Create Frontend Service

1. In your Railway project, click **"+ New"** → **"GitHub Repo"**
2. Select the same repository
3. Configure:

### Settings Tab:
- **Root Directory**: `frontend`
- **Build Command**: `npm install && npm run build`
- **Start Command**: `npx serve dist -s -l $PORT`

### Variables Tab:
Add:

| Variable | Value |
|----------|-------|
| `VITE_API_URL` | `https://YOUR-BACKEND-URL.railway.app/api` (from Step 3) |

### Generate Domain:
1. Go to **Settings** → **Networking**
2. Click **"Generate Domain"**
3. This is your live frontend URL!

---

## Step 5: Update CORS (Optional but Recommended)

After both services are deployed, update the backend's CORS:

1. Go to Backend service → **Variables**
2. Update `CORS_ORIGINS` to your frontend URL:
   ```
   https://your-frontend.railway.app
   ```

---

## Step 6: Verify Deployment

1. **Backend Health Check**:
   ```
   https://your-backend.railway.app/health
   ```
   Should return: `{"status": "healthy", "service": "ai-hunger-games-backend"}`

2. **Frontend**:
   Visit your frontend URL and try running a simulation!

---

## Environment Variables Reference

### Backend

| Variable | Required | Description |
|----------|----------|-------------|
| `GROQ_API_KEY` | ✅ Yes | Groq API key for LLM access |
| `GEMINI_API_KEY` | ❌ No | Optional Google Gemini key |
| `COHERE_API_KEY` | ❌ No | Optional Cohere key |
| `CORS_ORIGINS` | ❌ No | Comma-separated allowed origins (default: `*`) |

### Frontend

| Variable | Required | Description |
|----------|----------|-------------|
| `VITE_API_URL` | ✅ Yes | Backend API URL (include `/api` suffix) |

---

## Troubleshooting

### Backend won't start
- Check Railway logs for errors
- Verify `GROQ_API_KEY` is set correctly
- Ensure `requirements.txt` is in repo root

### Frontend shows "Failed to connect to backend"
- Verify `VITE_API_URL` is set correctly
- Make sure it ends with `/api`
- Check CORS is configured properly

### Simulation hangs
- Check backend logs in Railway dashboard
- Groq API might be rate-limited - wait a few minutes

---

## Estimated Costs

Railway's free tier includes **$5/month** in credits.

| Usage | Estimated Cost |
|-------|----------------|
| Idle backend | ~$0.50/month |
| 100 simulations/month | ~$1-2/month |
| 500 simulations/month | ~$3-4/month |

**You'll likely stay within free tier for demo/portfolio use!**

---

## Quick Commands (Local Development)

```bash
# Run backend locally
uvicorn backend.main:app --reload

# Run frontend locally
cd frontend && npm run dev
```

---

## Support

If you encounter issues:
1. Check Railway dashboard logs
2. Open an issue on GitHub
3. Verify all environment variables are set
