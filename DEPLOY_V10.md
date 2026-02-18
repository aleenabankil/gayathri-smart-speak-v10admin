# Smart Speak V10 - Deployment Guide

## Prerequisites
- Git installed and configured
- GitHub repository access
- Render account with existing service
- MongoDB Atlas connection string

---

## Step 1: Prepare Git Repository

### Option A: If you already have a local git repo
```bash
# Navigate to your project directory
cd path/to/your/smart-speak-project

# Copy the updated files from the zip to your project
# (Extract smart-speak-v10-deploy.zip and copy all files)

# Check what changed
git status
git diff

# Stage all changes
git add .

# Commit with descriptive message
git commit -m "V10: Fix leaderboard, badges, and weekly XP tracking

- Add weekly XP tracking for leaderboard rankings
- Fix badge display issues (handle list-format achievements)
- Auto-select student class on leaderboard
- Improve error handling and null-safety
- Add startup migration to repair old user data"

# Push to GitHub
git push origin main
```

### Option B: If starting fresh
```bash
# Create new directory
mkdir smart-speak-v10
cd smart-speak-v10

# Extract the zip contents here
unzip smart-speak-v10-deploy.zip
cd smart-speak-v9-deploy

# Initialize git
git init

# Add all files
git add .

# Initial commit
git commit -m "Smart Speak V10 - Initial deployment"

# Add your GitHub repository
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git

# Push to GitHub
git branch -M main
git push -u origin main
```

---

## Step 2: Deploy to Render

### Method 1: Automatic Deployment (If GitHub connected)
1. Go to your Render dashboard: https://dashboard.render.com/
2. Find your Smart Speak service
3. Click on the service
4. Render will **auto-deploy** when it detects the new commit
5. Monitor the deploy logs

### Method 2: Manual Deployment
1. Go to Render dashboard
2. Click your Smart Speak service
3. Click **"Manual Deploy"** → **"Deploy latest commit"**
4. Wait for deployment to complete (2-5 minutes)

---

## Step 3: Verify Environment Variables

Ensure these are set in Render:
- **MONGODB_URI** or **MONGO_URI** - Your MongoDB Atlas connection string
- **OPENAI_API_KEY** - Your OpenAI API key (if using GPT features)

To check/set in Render:
1. Service → **Environment** tab
2. Verify variables are present
3. If missing, click **"Add Environment Variable"**

---

## Step 4: Post-Deployment Verification

### Monitor Startup Logs
In Render → Service → **Logs** tab, verify:
```
✅ MongoDB Connected!
📊 Database: X users, Y teachers
[MIGRATION] Recalculated levels + badges for X users (0 errors).
[BACKFILL] Seeded weekly XP for X existing students for week 2026-W08
```

### Test Functionality

#### 1. Login as Student
- Go to your Render URL: `https://your-app.onrender.com`
- Login with existing student credentials

#### 2. Test Leaderboard
- Navigate to **Leaderboard** page
- ✅ Your class should be **pre-selected**
- ✅ Students should appear in the table
- ✅ "This Week ⭐" column should show XP
- ✅ Rankings should be visible

#### 3. Test Profile/Badges
- Navigate to **Profile** page
- ✅ Badges section should load (not "Could not load")
- ✅ Activity stats should display
- ✅ Earned badges should show "✅ Earned!"

#### 4. Earn XP
- Complete any activity (Conversation, Spell Bee, etc.)
- Check leaderboard again
- ✅ Weekly XP should increase

---

## Troubleshooting

### Issue: "Badge check error: 'list' object has no attribute 'get'"
**Solution:** This is fixed by the V10 update. If you still see it:
1. Wait for the migration to complete (runs automatically on startup)
2. Or manually trigger: POST to `/api/admin/migrate-users`

### Issue: Leaderboard still empty
**Checks:**
1. Verify students have `class` and `division` fields in MongoDB
2. Check browser console for errors (F12 → Console)
3. Verify `/api/get-leaderboard` returns data in Network tab

### Issue: MongoDB not connecting
**Checks:**
1. Verify `MONGODB_URI` environment variable in Render
2. Check MongoDB Atlas allows connections from anywhere (0.0.0.0/0)
3. Verify IP whitelist in Atlas

---

## Rollback (If Needed)

If something breaks:
```bash
# Revert to previous commit
git revert HEAD
git push origin main

# Render will auto-deploy the reverted version
```

---

## Support

**Log Files:**
- Render Dashboard → Your Service → **Logs**
- MongoDB Atlas → Your Cluster → **Monitoring**

**Common Commands:**
```bash
# Check git history
git log --oneline

# See what's different from remote
git diff origin/main

# Force push (use carefully!)
git push --force origin main
```

---

## Migration Notes

**Safe to redeploy:** The V10 migration is idempotent - safe to run multiple times.

**Data modifications:**
- Repairs `achievements` field from list → dict format
- Adds `weekly_xp` field to all users
- Recalculates levels from total_xp
- Awards missing badges

**No data loss:** All existing user XP, stars, and activity counts are preserved.
