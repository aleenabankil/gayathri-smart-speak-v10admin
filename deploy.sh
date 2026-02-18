#!/bin/bash

# Smart Speak V10 - Quick Git Deployment Script
# This script helps you commit and push changes to GitHub

echo "========================================="
echo "Smart Speak V10 - Git Deployment"
echo "========================================="
echo ""

# Check if git is initialized
if [ ! -d ".git" ]; then
    echo "❌ Error: Not a git repository"
    echo "Please run: git init"
    exit 1
fi

# Check for uncommitted changes
if [[ -z $(git status -s) ]]; then
    echo "✅ No changes to commit - repository is clean"
    exit 0
fi

echo "📝 Files changed:"
git status -s
echo ""

# Show git remote
echo "📡 Current remote:"
git remote -v
echo ""

# Confirm
read -p "Commit these changes? (y/n): " -n 1 -r
echo
if [[ ! $REPLY =~ ^[Yy]$ ]]; then
    echo "❌ Deployment cancelled"
    exit 1
fi

# Add all files
echo "➕ Adding files..."
git add .

# Commit
echo "💾 Committing..."
git commit -m "V10: Fix leaderboard, badges, and weekly XP tracking

- Add weekly XP tracking for leaderboard rankings
- Fix badge display issues (handle list-format achievements)
- Auto-select student class on leaderboard
- Improve error handling and null-safety
- Add startup migration to repair old user data"

# Get current branch
BRANCH=$(git rev-parse --abbrev-ref HEAD)
echo ""
echo "🌿 Current branch: $BRANCH"

# Push
read -p "Push to GitHub? (y/n): " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "🚀 Pushing to GitHub..."
    git push origin $BRANCH
    
    echo ""
    echo "========================================="
    echo "✅ Deployment Complete!"
    echo "========================================="
    echo ""
    echo "Next steps:"
    echo "1. Go to Render dashboard: https://dashboard.render.com"
    echo "2. Your service will auto-deploy the new commit"
    echo "3. Monitor the deployment logs"
    echo ""
    echo "Or manually deploy:"
    echo "- Service → Manual Deploy → Deploy latest commit"
else
    echo "⏸️  Committed locally but not pushed"
    echo "Run 'git push origin $BRANCH' when ready"
fi
