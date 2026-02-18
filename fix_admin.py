#!/usr/bin/env python3
"""
Fix Admin Script - Smart Speak
Run this from your project folder: python fix_admin.py
"""

import os
from dotenv import load_dotenv

# Load .env from same directory
load_dotenv()

MONGO_URI = os.getenv('MONGODB_URI') or os.getenv('MONGO_URI')
print(f"[INFO] Using MongoDB URI: {MONGO_URI[:40]}..." if MONGO_URI else "[ERROR] No MongoDB URI found in .env!")

if not MONGO_URI:
    print("\n❌ Your .env file is missing or MONGODB_URI is not set.")
    print("Make sure fix_admin.py is in the SAME folder as your .env file.")
    exit(1)

from pymongo import MongoClient

try:
    client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=8000)
    client.admin.command('ping')
    print("[INFO] ✅ Connected to MongoDB Atlas successfully!\n")
except Exception as e:
    print(f"[ERROR] ❌ Could not connect to MongoDB: {e}")
    exit(1)

db = client['gayathri_smart_speak']
admins_collection = db['admins']

# Show existing admins
existing = list(admins_collection.find({}))
print(f"[INFO] Found {len(existing)} admin(s) in the database:")
for a in existing:
    print(f"       - ID: {a.get('_id')} | Username: {a.get('username')} | Password: {a.get('password')}")

print()

if existing:
    print("✅ Admin(s) already exist. Try logging in with one of the usernames/passwords above.")
    print("   If those don't work, choose 'reset' below to delete and recreate.\n")
    choice = input("Type 'reset' to delete all admins and create a new one, or press Enter to quit: ").strip()
    if choice.lower() != 'reset':
        print("Exiting.")
        exit(0)
    admins_collection.delete_many({})
    print("🗑️  All admins deleted.\n")

# Create new admin
print("Create a new admin account:")
username = input("Enter admin username (6-20 characters): ").strip()
if len(username) < 6 or len(username) > 20:
    print("❌ Username must be 6-20 characters!")
    exit(1)

password = input("Enter admin password (min 8 characters): ").strip()
if len(password) < 8:
    print("❌ Password must be at least 8 characters!")
    exit(1)

confirm = input("Confirm password: ").strip()
if password != confirm:
    print("❌ Passwords don't match!")
    exit(1)

from datetime import datetime
admin_id = f"admin_{username}"
admin = {
    '_id': admin_id,
    'username': username,
    'password': password,
    'created_at': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    'last_active': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
}

try:
    admins_collection.insert_one(admin)
    print()
    print("=" * 60)
    print("✅ Admin account created successfully in Atlas!")
    print("=" * 60)
    print(f"   Username : {username}")
    print(f"   Password : {password}")
    print(f"   Admin ID : {admin_id}")
    print()
    print("👉 Now go to /admin/login and use these credentials.")
    print("=" * 60)
except Exception as e:
    print(f"❌ Error creating admin: {e}")
