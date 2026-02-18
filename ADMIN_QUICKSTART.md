# Admin System - Quick Start Guide

## 🎯 What's New

**Admin-Controlled Teacher Signups** - Teachers can no longer self-signup. All new teacher accounts require admin approval before they can access the system.

---

## 🚀 Setup (3 Steps)

### **Step 1: Deploy to Render**

```bash
# Deploy the updated code (same as before)
git add .
git commit -m "Add admin system for teacher approval"
git push origin main

# Render will auto-deploy
```

### **Step 2: Create First Admin Account**

**After deployment**, SSH into your Render instance or run locally:

```bash
python init_admin.py
```

Follow the prompts:
```
Enter admin username: admin
Enter admin password: YourSecurePassword123
Confirm password: YourSecurePassword123
✅ Admin account created successfully!
```

**Or insert directly in MongoDB:**
```javascript
// In MongoDB Compass or Shell
db.admins.insertOne({
  "_id": "admin_yourname",
  "username": "yourname",
  "password": "secure_password",
  "created_at": "2026-02-18 10:00:00",
  "last_active": "2026-02-18 10:00:00"
})
```

### **Step 3: Login as Admin**

1. Go to: `https://your-app.onrender.com/admin/login`
2. Enter your admin credentials
3. Access the admin dashboard

---

## 📱 How It Works

### **Teacher Workflow**

```
1. Teacher signs up at /signup?type=teacher
   ↓
2. Account created with status: "PENDING"
   ↓
3. Message shown: "Account pending admin approval"
   ↓
4. Teacher CANNOT login yet
   ↓
5. Admin approves in dashboard
   ↓
6. Teacher CAN now login
```

### **Admin Workflow**

```
1. Login at /admin/login
   ↓
2. See pending teachers in dashboard
   ↓
3. Click "✅ Approve" or "❌ Reject"
   ↓
4. Approved teachers can login immediately
```

---

## 🎨 Admin Dashboard Features

**Statistics Panel:**
- 👨‍🎓 Total Students
- 👨‍🏫 Total Teachers  
- ⏳ Pending Approvals
- ✅ Approved Teachers

**Pending Approvals Section:**
- See all teachers waiting for approval
- One-click approve/reject
- Add rejection reason

**All Teachers Section:**
- View all teachers (all statuses)
- Delete teachers permanently
- See approval/rejection history

---

## ⚡ Quick Actions

### **Approve a Teacher**
1. Admin Dashboard → Pending Approvals
2. Click "✅ Approve"
3. Done! Teacher can login

### **Reject a Teacher**
1. Admin Dashboard → Pending Approvals  
2. Click "❌ Reject"
3. Enter reason (e.g., "Does not meet requirements")
4. Teacher cannot login (sees rejection message)

### **Delete a Teacher**
1. Admin Dashboard → All Teachers
2. Find teacher
3. Click "🗑️ Delete"
4. Permanently removed

---

## 🔐 Security Notes

**⚠️ Important:**
- Current version stores passwords in plain text
- **For production:** Add password hashing (bcrypt)
- Use strong admin passwords (12+ characters)
- Don't share admin credentials

---

## 📁 New Files

| File | Description |
|------|-------------|
| `templates/admin_login.html` | Admin login page |
| `templates/admin_dashboard.html` | Main admin interface |
| `init_admin.py` | Script to create admin accounts |
| `ADMIN_SYSTEM.md` | Full documentation |
| `ADMIN_QUICKSTART.md` | This file |

---

## 🔍 Testing

### **Test Teacher Signup**
1. Go to `/signup?type=teacher`
2. Fill in: Name, Username, Password
3. Click "Sign Up"
4. ✅ Should see: "Account pending admin approval"
5. Try to login → ❌ Should fail (pending)

### **Test Admin Approval**
1. Login as admin at `/admin/login`
2. See teacher in pending list
3. Click "Approve"
4. Teacher can now login successfully

### **Test Teacher Login (Approved)**
1. Login with teacher credentials
2. ✅ Should work
3. Access teacher dashboard

---

## 🆘 Troubleshooting

**Cannot create admin account:**
```bash
# Make sure MongoDB is connected
# Check MONGODB_URI environment variable
# Try manual insert in MongoDB
```

**Admin dashboard blank:**
```bash
# Check you're logged in as admin
# Session might have expired
# Login again at /admin/login
```

**Teachers not showing as pending:**
```bash
# Check MongoDB teachers collection
# Verify status field exists
# Old teachers might not have status field (defaults to "approved")
```

---

## 📚 Full Documentation

For complete details, see: **ADMIN_SYSTEM.md**

---

## 🎉 You're Done!

The admin system is now active. All new teacher signups require your approval!

**Next Steps:**
1. Create your first admin account
2. Test the approval workflow
3. Share admin login with authorized personnel
4. Monitor pending approvals regularly

**Admin Login:** `/admin/login`
