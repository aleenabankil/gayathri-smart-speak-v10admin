# Admin Dashboard System - Documentation

## Overview

The Admin Dashboard provides centralized control over teacher authentication and system oversight. Teachers can no longer self-signup and immediately access the system. Instead, all teacher signups require admin approval.

---

## How It Works

### **Teacher Signup Flow (NEW)**

```
Teacher fills signup form
          ↓
Account created with status: "PENDING"
          ↓
Teacher receives message: "Account pending admin approval"
          ↓
Admin logs into admin dashboard
          ↓
Admin sees pending teacher in approval queue
          ↓
Admin clicks "Approve" or "Reject"
          ↓
Status changes to "APPROVED" or "REJECTED"
          ↓
Approved teachers can login
Rejected teachers cannot login
```

### **What Changed**

**Before (V10):**
- Anyone could sign up as teacher
- Immediate access after signup
- No oversight or control

**After (Admin System):**
- Teachers sign up → status: "pending"
- Must wait for admin approval
- Admins review and approve/reject
- Only approved teachers can login

---

## Setup Instructions

### **Step 1: Create First Admin Account**

You need to create at least one admin account before you can use the system.

**Option A: Using the Script (Recommended)**

```bash
# In your project directory
python init_admin.py
```

Follow the prompts:
```
Enter admin username (6-20 characters): admin
Enter admin password (min 8 characters): YourSecurePassword123
Confirm password: YourSecurePassword123
✅ Admin account created successfully!
```

**Option B: Using MongoDB Compass/Shell**

Insert directly into the `admins` collection:

```javascript
{
  "_id": "admin_yourname",
  "username": "yourname",
  "password": "your_secure_password",
  "created_at": "2026-02-18 10:30:00",
  "last_active": "2026-02-18 10:30:00"
}
```

---

### **Step 2: Login as Admin**

1. Go to: `https://your-app.onrender.com/admin/login`
2. Enter your admin credentials
3. Click **"Login as Admin"**
4. You'll be redirected to the admin dashboard

---

## Admin Dashboard Features

### **📊 System Statistics**

View at-a-glance metrics:
- Total Students
- Total Teachers (all statuses)
- Pending Teacher Approvals
- Approved Teachers

### **⏳ Pending Teacher Approvals**

See all teachers waiting for approval:
- Teacher name
- Username
- Signup date
- **Actions:**
  - ✅ **Approve** - Grant access to teacher dashboard
  - ❌ **Reject** - Deny access (with reason)

### **👨‍🏫 All Teachers**

View complete teacher list with:
- Name
- Username
- Status (Pending/Approved/Rejected)
- Signup date
- **Actions:**
  - 🗑️ **Delete** - Permanently remove teacher

---

## Teacher Experience

### **Signup Process**

1. Teacher goes to `/signup?type=teacher`
2. Fills in:
   - Name
   - Username (6 characters)
   - Password (6 characters)
3. Clicks "Sign Up"
4. Sees message:
   ```
   ✅ Signup successful!
   Your account is pending admin approval.
   You'll be able to login once approved.
   ```
5. Redirected to login page

### **Login Attempt (Before Approval)**

If teacher tries to login before approval:
```
❌ Your account is pending admin approval.
   Please wait for approval before logging in.
```

### **Login Attempt (After Rejection)**

If teacher was rejected:
```
❌ Your account was rejected.
   Reason: [admin's reason]
```

### **Login (After Approval)**

Once approved, teacher can login normally and access the teacher dashboard.

---

## Admin Actions

### **Approving a Teacher**

1. Login to admin dashboard
2. Find teacher in "Pending Teacher Approvals" section
3. Click **"✅ Approve"**
4. Confirm the action
5. Teacher's status changes to "Approved"
6. Teacher can now login

### **Rejecting a Teacher**

1. Login to admin dashboard
2. Find teacher in "Pending Teacher Approvals" section
3. Click **"❌ Reject"**
4. Enter rejection reason (shown to teacher)
   - Example: "Does not meet requirements"
5. Confirm the action
6. Teacher's status changes to "Rejected"
7. Teacher cannot login (sees rejection message)

### **Deleting a Teacher**

1. Go to "All Teachers" section
2. Find teacher (approved or rejected)
3. Click **"🗑️ Delete"**
4. Confirm **permanent deletion**
5. Teacher account is removed from database

---

## API Endpoints

### **Admin Routes**

| Endpoint | Method | Auth | Description |
|----------|--------|------|-------------|
| `/admin/login` | GET | Public | Admin login page |
| `/admin/login` | POST | Public | Admin login handler |
| `/admin/dashboard` | GET | Admin | Main dashboard |
| `/admin/api/approve-teacher` | POST | Admin | Approve pending teacher |
| `/admin/api/reject-teacher` | POST | Admin | Reject pending teacher |
| `/admin/api/delete-teacher` | POST | Admin | Delete teacher permanently |
| `/admin/api/get-stats` | GET | Admin | Get system statistics |

### **Modified Routes**

| Endpoint | Change |
|----------|--------|
| `/signup` (teacher) | Now creates "pending" status instead of auto-login |
| `/login` (teacher) | Now checks status before allowing login |

---

## Database Schema

### **admins Collection**

```javascript
{
  "_id": "admin_username",
  "username": "username",
  "password": "hashed_password", // In production, use bcrypt!
  "created_at": "2026-02-18 10:30:00",
  "last_active": "2026-02-18 15:45:00"
}
```

### **teachers Collection (Updated)**

```javascript
{
  "_id": "teacher_abc123",
  "username": "abc123",
  "password": "hashed_password",
  "name": "John Doe",
  "status": "pending", // "pending" | "approved" | "rejected"
  "signup_date": "2026-02-18 10:00:00",
  "created_at": "2026-02-18 10:00:00",
  
  // Set when approved
  "approved_at": "2026-02-18 11:00:00",
  "approved_by": "admin_username",
  
  // Set when rejected
  "rejected_at": "2026-02-18 11:00:00",
  "rejected_by": "admin_username",
  "rejection_reason": "Does not meet requirements",
  
  "last_active": "2026-02-18 15:30:00"
}
```

---

## Security Considerations

### **⚠️ Important Notes**

1. **Password Hashing:** 
   - Current implementation stores passwords in plain text
   - **TODO:** Implement bcrypt hashing before production
   - Add `bcrypt` to requirements.txt
   - Hash passwords in `create_admin()` and `create_teacher()`

2. **Admin Account Security:**
   - Use strong passwords (12+ characters)
   - Don't share admin credentials
   - Create separate admin accounts for each admin
   - Change passwords regularly

3. **Session Management:**
   - Admin sessions expire when browser closes
   - Use `session['role'] = 'admin'` to check permissions
   - Always verify role before admin actions

### **Production Checklist**

Before going live:
- [ ] Implement password hashing (bcrypt)
- [ ] Add rate limiting on login routes
- [ ] Enable HTTPS (handled by Render)
- [ ] Use environment variables for secrets
- [ ] Regular security audits
- [ ] Backup database regularly

---

## Troubleshooting

### **"No admins found" on startup**

**Problem:** Cannot login to admin dashboard  
**Solution:** Create first admin account using `init_admin.py`

```bash
python init_admin.py
```

### **Teacher can still login after rejection**

**Problem:** Rejected teacher bypasses status check  
**Solution:** Check that login route has status validation:

```python
status = teacher.get('status', 'approved')
if status == 'rejected':
    return jsonify({"success": False, "message": "Rejected"})
```

### **Pending teachers not showing in dashboard**

**Problem:** Dashboard shows 0 pending teachers  
**Solution:** 
1. Check MongoDB - verify teachers have `status: "pending"`
2. Check `get_pending_teachers()` function
3. Restart app to reload database connection

### **Admin cannot approve/reject**

**Problem:** Approve/Reject buttons don't work  
**Solution:**
1. Check browser console (F12) for JavaScript errors
2. Verify admin is logged in (session exists)
3. Check MongoDB write permissions

---

## Future Enhancements

Possible additions:
- [ ] Email notifications to teachers on approval/rejection
- [ ] Bulk approve/reject multiple teachers
- [ ] Teacher profiles with additional verification fields
- [ ] Audit log of all admin actions
- [ ] Multi-level admin permissions (super admin vs. moderator)
- [ ] Teacher self-service password reset
- [ ] Export teacher data to CSV
- [ ] Analytics dashboard with charts

---

## Files Modified

**New Files:**
- `templates/admin_login.html` - Admin login page
- `templates/admin_dashboard.html` - Main admin interface
- `init_admin.py` - Script to create admin accounts
- `ADMIN_SYSTEM.md` - This documentation

**Modified Files:**
- `database.py` - Added admin collection and functions
- `app.py` - Added admin routes and updated teacher signup/login
- `requirements.txt` - (No changes, but consider adding bcrypt)

---

## Quick Reference

**Create Admin:**
```bash
python init_admin.py
```

**Admin Login URL:**
```
/admin/login
```

**Default Credentials (if using script defaults):**
```
Username: admin
Password: [your chosen password]
```

**Approve Teacher:**
1. Admin Dashboard → Pending Approvals
2. Click "✅ Approve"

**Reject Teacher:**
1. Admin Dashboard → Pending Approvals
2. Click "❌ Reject" → Enter reason

**Delete Teacher:**
1. Admin Dashboard → All Teachers
2. Click "🗑️ Delete"

---

## Support

For issues or questions:
1. Check this documentation
2. Review MongoDB collections for data integrity
3. Check Render logs for errors
4. Test in local environment first

**Remember:** Always test admin actions in a development environment before using in production!
