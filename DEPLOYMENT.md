# Gayathri Smart Speak V9 – Deployment Guide

## Prerequisites
- A GitHub account
- A Render.com account (free tier works)
- A MongoDB Atlas account (free M0 cluster)

---

## Step 1 – Set Up MongoDB Atlas

1. Go to [https://cloud.mongodb.com](https://cloud.mongodb.com) and sign in.
2. Create a **free M0 cluster** if you don't have one already.
3. In **Database Access**, create a user with **Read/Write** privileges and note the password.
4. In **Network Access**, click **Add IP Address → Allow Access from Anywhere** (0.0.0.0/0).
5. Click **Connect → Drivers** and copy the connection string. It looks like:
   ```
   mongodb+srv://<username>:<password>@cluster0.xxxxx.mongodb.net/?retryWrites=true&w=majority
   ```
6. Replace `<username>` and `<password>` with your actual credentials.
7. Add `gayathri_smart_speak` as the database name (optional – it is created automatically on first use).

---

## Step 2 – Push to GitHub

1. Create a **new GitHub repository** (e.g. `gayathri-smart-speak`).
2. Unzip the provided `gayathri-smart-speak-v9.zip`.
3. Inside the extracted folder, run:
   ```bash
   git init
   git add .
   git commit -m "Initial commit – Smart Speak V9"
   git branch -M main
   git remote add origin https://github.com/<your-username>/gayathri-smart-speak.git
   git push -u origin main
   ```

> **Important:** The `.env` file is listed in `.gitignore` and will NOT be pushed.  
> You will set environment variables directly in Render (next step).

---

## Step 3 – Deploy on Render

1. Go to [https://render.com](https://render.com) and sign in.
2. Click **New → Web Service**.
3. Connect your **GitHub repository** (`gayathri-smart-speak`).
4. Fill in the settings:
   | Field | Value |
   |---|---|
   | **Name** | `gayathri-smart-speak` (or any name) |
   | **Environment** | `Python 3` |
   | **Build Command** | `pip install -r requirements.txt` |
   | **Start Command** | `gunicorn app:app` |
5. Scroll to **Environment Variables** and add:

   | Key | Value |
   |---|---|
   | `MONGODB_URI` | `mongodb+srv://...` ← your Atlas connection string |
   | `GROQ_API_KEY` | Your Groq API key |
   | `FLASK_SECRET_KEY` | Any long random string (e.g. `openssl rand -hex 32` output) |

6. Click **Create Web Service** and wait for the build to complete (~2 minutes).
7. Your app will be live at `https://gayathri-smart-speak.onrender.com` (or similar URL).

---

## Step 4 – Verify the Migration Ran

On first startup, the server automatically:
- Connects to MongoDB.
- Runs `migrate_all_users_levels_and_badges()`.
- Recalculates every student's level with the new XP formula.
- Awards all deserved badges.

You can check the **Render logs** (Dashboard → your service → Logs) and look for:
```
[MIGRATION] Recalculated levels + badges for N users (0 errors).
```

If you ever need to re-run the migration manually (e.g., after adding new badges), call this endpoint as a logged-in teacher:
```
POST /api/admin/migrate-users
```

---

## Step 5 – Updating the App

After making code changes locally:
```bash
git add .
git commit -m "Describe your changes"
git push origin main
```
Render automatically detects the push and redeploys.

---

## Environment Variables Reference

| Variable | Required | Description |
|---|---|---|
| `MONGODB_URI` | ✅ Yes | MongoDB Atlas connection string |
| `GROQ_API_KEY` | ✅ Yes | API key for LLM (conversation AI) |
| `FLASK_SECRET_KEY` | ✅ Yes | Secret key for Flask sessions |

---

## What Changed in V9 (Summary)

| # | Issue | Fix |
|---|---|---|
| 1 | XP formula flat after L2 | New doubling formula: 25, 50, 100, 200… XP per level |
| 2 | Existing users at wrong levels | Auto-migration recalculates all levels on startup |
| 3 | Badges not assigned to existing users | Migration also awards all earned badges |
| 4 | Weekly challenges shown as "daily" | Fixed labels throughout profile page |
| 5 | Activity stats not shown on student dashboard | New dynamic JS loads all 6 activity types from API |
| 6 | Circular import in challenge progress | Replaced `from app import calculate_level` with direct DB function |
