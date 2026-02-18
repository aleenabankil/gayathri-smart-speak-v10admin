# Smart Speak V10 - Quick Start

## 🚀 Deploy to GitHub + Render (3 steps)

### Step 1: Extract Files
```bash
unzip smart-speak-v10-deploy.zip
cd smart-speak-v9-deploy
```

### Step 2: Push to GitHub

**If you have an existing repo:**
```bash
# Copy these files to your existing repo folder
# Then:
./deploy.sh
# (or use git commands manually - see DEPLOY_V10.md)
```

**If starting fresh:**
```bash
git init
git add .
git commit -m "Smart Speak V10"
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
git branch -M main
git push -u origin main
```

### Step 3: Deploy on Render
1. Go to https://dashboard.render.com
2. Find your Smart Speak service
3. It will **auto-deploy** when it detects the new commit
4. Or click **"Manual Deploy"** → **"Deploy latest commit"**

---

## ✅ What's Fixed in V10

### 1. Leaderboard
- ✅ Students now appear on leaderboard
- ✅ Ranked by **weekly XP** (resets Monday)
- ✅ Auto-selects your class/division

### 2. Badges
- ✅ Fixed "Could not load badges" error
- ✅ Badges auto-awarded on login
- ✅ Activity stats display correctly

### 3. XP Levels
- ✅ Progressive doubling: 25→50→100→200 XP per level

---

## 📋 Files in This Package

- **app.py** - Main application (updated)
- **database.py** - Database functions (updated)
- **templates/** - HTML templates (updated)
- **V10_CHANGES.md** - Detailed changelog
- **DEPLOY_V10.md** - Full deployment guide
- **deploy.sh** - Automated git deployment script
- **README_V10.md** - This file

---

## 🔧 Environment Variables Needed

Set these in Render → Service → Environment:
- `MONGODB_URI` - Your MongoDB Atlas connection string
- `OPENAI_API_KEY` - Your OpenAI API key

---

## 📊 After Deployment

### Check Logs
Render → Service → Logs

Look for:
```
✅ MongoDB Connected!
[MIGRATION] Recalculated levels + badges for X users
[BACKFILL] Seeded weekly XP for X students
```

### Test Features
1. Login as student
2. Check **Leaderboard** - should show students
3. Check **Profile** - badges should load
4. Complete an activity - weekly XP should increase

---

## 🆘 Need Help?

**Full documentation:** See `DEPLOY_V10.md`

**Common issues:**
- Badges not loading → Wait for migration (runs on first startup)
- Leaderboard empty → Check students have `class` field in MongoDB
- MongoDB error → Verify `MONGODB_URI` in Render environment

**Quick rollback:**
```bash
git revert HEAD
git push origin main
```

---

## 📞 Support

For deployment issues:
- Check Render logs
- Verify MongoDB connection
- See troubleshooting in `DEPLOY_V10.md`
