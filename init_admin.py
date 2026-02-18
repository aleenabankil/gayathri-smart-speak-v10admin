#!/usr/bin/env python3
"""
Admin Initialization Script
Creates the first admin account for Smart Speak

Usage: python init_admin.py
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Import database functions
from database import create_admin, get_admin_by_username

def create_first_admin():
    """Create the first admin account"""
    print("=" * 60)
    print("Smart Speak - Admin Account Creation")
    print("=" * 60)
    print()
    
    # Check if any admin exists
    existing_admin = get_admin_by_username("admin")
    if existing_admin:
        print("⚠️  An admin account already exists!")
        print("   Username: admin")
        print()
        response = input("Create another admin account? (y/n): ")
        if response.lower() != 'y':
            print("Cancelled.")
            return
    
    # Get admin details
    print("Create a new admin account:")
    print()
    
    username = input("Enter admin username (6-20 characters): ").strip()
    if len(username) < 6 or len(username) > 20:
        print("❌ Username must be 6-20 characters!")
        return
    
    # Check if username exists
    existing = get_admin_by_username(username)
    if existing:
        print(f"❌ Username '{username}' already exists!")
        return
    
    password = input("Enter admin password (min 8 characters): ").strip()
    if len(password) < 8:
        print("❌ Password must be at least 8 characters!")
        return
    
    confirm_password = input("Confirm password: ").strip()
    if password != confirm_password:
        print("❌ Passwords don't match!")
        return
    
    # Create admin
    admin_id = f"admin_{username}"
    admin = create_admin(admin_id, username, password)
    
    if admin:
        print()
        print("=" * 60)
        print("✅ Admin account created successfully!")
        print("=" * 60)
        print()
        print(f"Username: {username}")
        print(f"Admin ID: {admin_id}")
        print()
        print("You can now login at: /admin/login")
        print()
        print("⚠️  IMPORTANT: Keep these credentials safe!")
        print("=" * 60)
    else:
        print("❌ Error creating admin account!")

if __name__ == "__main__":
    try:
        create_first_admin()
    except KeyboardInterrupt:
        print("\n\nCancelled.")
    except Exception as e:
        print(f"\n❌ Error: {e}")
