# Smart Speak V10 - Deployment Cheat Sheet

## For Existing Git Repository

```bash
# 1. Copy updated files to your project folder

# 2. Check changes
git status

# 3. Commit & push
git add .
git commit -m "V10: Fix leaderboard, badges, and weekly XP"
git push origin main

# 4. Go to Render → your service will auto-deploy
```

---

## For New Git Repository

```bash
# 1. Extract files
unzip smart-speak-v10-deploy.zip
cd smart-speak-v9-deploy

# 2. Initialize git
git init
git add .
git commit -m "Smart Speak V10"

# 3. Add GitHub remote (replace with YOUR repo URL)
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git

# 4. Push
git branch -M main
git push -u origin main

# 5. Connect to Render
# - Go to render.com → New Web Service
# - Connect GitHub repo
# - Add environment variables (see below)
```

---

## Render Environment Variables

**Required:**
```
MONGODB_URI = mongodb+srv://username:password@cluster.mongodb.net/dbname
OPENAI_API_KEY = sk-proj-...
```

**To set:**
1. Render Dashboard → Your Service
2. Environment tab
3. Add Environment Variable

---

## Quick Verification

After deployment, check:
```
✅ Logs show "MongoDB Connected!"
✅ Logs show "[MIGRATION] Recalculated levels + badges"
✅ Logs show "[BACKFILL] Seeded weekly XP"
```

Test:
```
✅ Login works
✅ Leaderboard shows students (with your class pre-selected)
✅ Profile page shows badges (not "Could not load")
✅ Complete activity → weekly XP increases
```

---

## Common Commands

```bash
# See what changed
git status
git diff

# Undo local changes
git checkout -- .

# View commit history
git log --oneline

# Rollback last commit
git revert HEAD
git push origin main

# Force push (careful!)
git push --force origin main
```

---

## Troubleshooting One-Liners

```bash
# MongoDB connection issues
→ Check MONGODB_URI in Render environment
→ Verify IP whitelist in MongoDB Atlas (allow 0.0.0.0/0)

# Leaderboard empty
→ Check students have 'class' field in MongoDB
→ Check browser console (F12) for errors

# Badges not loading
→ Wait for migration (automatic on first startup)
→ Or POST to /api/admin/migrate-users

# Old data format errors
→ Restart service (triggers migration)
```

---

## Rollback

If deployment breaks:
```bash
git revert HEAD
git push origin main
# Render auto-deploys the rollback
```

---

## Files You Need

**Core:**
- app.py ✅
- database.py ✅
- templates/ ✅
- requirements.txt ✅
- Procfile ✅
- runtime.txt ✅

**Documentation:**
- README_V10.md
- DEPLOY_V10.md (full guide)
- V10_CHANGES.md (changelog)

**Optional:**
- deploy.sh (automated script)
- .env.example
