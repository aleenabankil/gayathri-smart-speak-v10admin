# V8 → V9 Changes

## 1. XP / Level Formula Overhaul
- **Old formula:** L1→L2 = 25 XP, then every level = +30 XP (flat)
- **New formula:** L1→L2 = 25 XP, L2→L3 = 50 XP, L3→L4 = 100 XP, L4→L5 = 200 XP … (doubles each level)
- Files changed: `database.py` (new functions `xp_threshold_for_level`, `calculate_level_from_xp`), `app.py` (wrapper functions updated)

## 2. Automatic Migration of Existing Users
- On every startup, `migrate_all_users_levels_and_badges()` is called.
- It recalculates every student's level using the new XP formula.
- It awards all badges they should already have based on their current XP and activity counts.
- Also available as a teacher-only POST endpoint: `POST /api/admin/migrate-users`

## 3. Badge Assignment Fixed
- Badges are now awarded retroactively to existing users via the migration function.
- `check_and_award_badges()` is called after every XP update, activity increment, and during migration.

## 4. Leaderboard – Live Updates
- Leaderboard already used total (all-time) XP. No change needed there.
- Auto-refresh every 60 seconds when a class is selected (was already present).
- Verified leaderboard correctly reads real-time data from MongoDB.

## 5. Weekly Challenges – Fixed Labels
- `get_daily_challenges()` in `database.py` already reset weekly (by ISO week key). Labels were wrong in UI.
- Fixed `profile.html`: "Today's Challenges" → "**Weekly Challenges**", "resets daily at midnight" → "resets every Monday".
- The `challenges.html` page was already correctly labelled "Weekly Challenges".

## 6. Student Activity Levels Now Displayed
- The **Activity Statistics** section in `profile.html` previously only showed `mode_stats.repeat` and `mode_stats.spellbee` from the server template, which were often empty.
- Now replaced with a dynamic JS-driven section that calls `/api/get-achievements` and displays **all 6 activity types**: Conversations, Roleplay Sessions, Sentences Repeated, Words Spelled Correctly, Words Looked Up, Perfect Pronunciations.
- The `activityGrid` div is populated on page load (same API call used for badges, zero extra network requests).

## 7. `update_challenge_progress` Fixed
- Removed leftover `from app import calculate_level` (circular import risk). Now uses `calculate_level_from_xp` directly from `database.py`.
