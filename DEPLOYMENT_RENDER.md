# 🚀 AI Hunger Games - Render Deployment (Easiest Method)

This method deploys both frontend and backend as a **single service** on Render. This is the simplest and most robust way.

## Prerequisites

- [Render Account](https://render.com/) (free)
- [GitHub Account](https://github.com/)
- Your **GROQ_API_KEY**

---

## Step 1: Push to GitHub

Since I've already initialized the git repo, you just need to create a new repository on GitHub and push.

1. Create a new repository on GitHub named `AI-hunger-games`.
2. Run these commands in your terminal:
   ```bash
   git remote add origin https://github.com/YOUR_USERNAME/AI-hunger-games.git
   git push -u origin master
   ```

---

## Step 2: Deploy on Render

1. Go to [dashboard.render.com](https://dashboard.render.com/)
2. Click **New +** -> **Blueprint** (Infrastructure as Code)
3. Connect your `AI-hunger-games` repository
4. Give it a name (e.g., `ai-hunger-games-stack`)
5. Click **Apply**

 Render will automatically:
 - Build the React frontend
 - Install Python dependencies
 - Deploy everything as one service

---

## Step 3: Configure Environment Variables

During the setup or in the **Environment** tab of your service:

| Variable | Value |
|----------|-------|
| `GROQ_API_KEY` | **Required** - Your Groq API key |

---

## Verification

Once deployed, visit your Render URL (e.g., `https://ai-hunger-games.onrender.com`).
- The generic URL will serve your React App
- The app will automatically talk to the backend on the same URL

## Troubleshooting

- **Build Failures**: Check the logs. If Node version is too old, set an environment variable `NODE_VERSION` to `20` in Render.
- **Frontend not loading**: Ensure `frontend/dist` was created during build (the build command handles this).
