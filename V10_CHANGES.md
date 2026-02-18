# Smart Speak V10 - Bug Fixes

## Fixed Issues

### 🏆 1. Leaderboard Not Showing Students
**Problem:** Students weren't appearing on the leaderboard even when they had XP.

**Root Cause:** 
- No weekly XP tracking system existed
- Student's own class wasn't auto-selected
- Case-sensitive class matching

**Fixes:**
- Added `update_weekly_xp()` function to track XP earned per ISO week
- Added `backfill_weekly_xp()` to seed existing students on first boot
- Leaderboard now auto-selects student's class/division on page load
- Changed sorting to prioritize weekly XP (with total XP as tiebreaker)
- Fixed case-insensitive class matching in `get_weekly_leaderboard()`
- Added "This Week ⭐" column showing weekly progress

### 🏅 2. Badges Not Displaying / "Could Not Load Badges"
**Problem:** Profile page showed "Could not load badges" error.

**Root Causes:**
- Some users had `achievements` stored as a list (from older code version)
- Missing null-safety checks in JavaScript
- No badge recalculation on login/profile view

**Fixes:**
- `check_and_award_badges()` now auto-repairs list-format achievements
- `migrate_all_users_levels_and_badges()` repairs all users at startup
- Added `/api/ensure-badges` endpoint called silently on profile load
- Profile.html JS now has full null-safety and error logging
- `check_and_award_badges()` called on every login

### 📊 3. XP Level Progression
**Status:** ✅ Already correct - no changes needed

**Current Formula (as requested):**
- Level 1→2: 25 XP
- Level 2→3: 50 XP (total 75)
- Level 3→4: 100 XP (total 175)
- Level 4→5: 200 XP (total 375)
- Formula: Each level requires 2× the previous gap

## Database Changes

### New Fields
- `weekly_xp.{YYYY-Wnn}` - Tracks XP earned per ISO week (e.g., `weekly_xp.2026-W08`)

### Migration (Auto-runs on startup)
- Recalculates all user levels from total_xp
- Repairs achievements stored as lists → dicts
- Awards all missing badges based on current stats
- Backfills weekly_xp for existing users

## Files Modified
- `database.py` - Added weekly XP tracking, fixed badge checks, improved error handling
- `app.py` - Added badge refresh endpoints, weekly XP updates, leaderboard class passing
- `templates/leaderboard.html` - Auto-select class, show weekly XP, auto-load
- `templates/profile.html` - Robust badge loading with null-safety

## Deployment Notes
All changes are backward-compatible. The migration runs automatically on first startup and is safe to run multiple times (idempotent).
