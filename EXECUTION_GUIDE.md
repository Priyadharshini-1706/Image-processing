# 🚀 Execution Guide - Step by Step

## ⚠️ First: Install Python (if not installed)

1. Go to: https://www.python.org/downloads/
2. Download Python 3.8 or higher
3. **IMPORTANT:** During installation, check ✅ "Add Python to PATH"
4. Complete installation and restart your terminal

## 📋 Quick Execution (3 Steps)

### Step 1: Create .env File
Create a file named `.env` in the project folder with this content:

```env
SECRET_KEY=dev-secret-key-12345
DATABASE_URL=sqlite:///image_access.db
AWS_ACCESS_KEY_ID=
AWS_SECRET_ACCESS_KEY=
AWS_REGION=us-east-1
S3_BUCKET_NAME=
MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USE_TLS=True
MAIL_USERNAME=
MAIL_PASSWORD=
MAIL_DEFAULT_SENDER=
```

### Step 2: Run the Application
**Option A - Using the script (Easiest):**
```bash
run.bat
```

**Option B - Manual:**
```bash
# 1. Create virtual environment
python -m venv venv

# 2. Activate it
venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Initialize database
python init_db.py

# 5. Run the app
python app.py
```

### Step 3: Open Browser
Go to: **http://localhost:5000**

Login with:
- Email: `admin@example.com`
- Password: `admin123`

## 📺 What You'll See

### Terminal Output:
```
========================================
Cloud-Based Image Access Control System
========================================

Activating virtual environment...
Dependencies already installed.

Database initialized!

Starting application...

Application will be available at: http://localhost:5000

Default Admin Credentials:
  Email: admin@example.com
  Password: admin123

Press Ctrl+C to stop the server

 * Serving Flask app 'app'
 * Debug mode: on
WARNING: This is a development server...
 * Running on http://0.0.0.0:5000
Press CTRL+C to quit
 * Restarting with stat
 * Debugger is active!
```

### Browser Output - Login Page:
```
┌─────────────────────────────────────┐
│  🔒 Login                           │
│  Access your image management       │
│                                     │
│  📧 Email Address                   │
│  [admin@example.com        ]        │
│                                     │
│  🔑 Password                        │
│  [••••••••              ]           │
│                                     │
│  [  🔓 Login  ]                     │
│                                     │
│  Default credentials:               │
│  Admin: admin@example.com / admin123│
│  User: user@example.com / user123   │
└─────────────────────────────────────┘
```

### Browser Output - Dashboard (After Login):
```
┌─────────────────────────────────────────────┐
│ 🏠 Dashboard                                 │
│ Welcome back, admin!                         │
│                                              │
│ ┌──────┐ ┌──────┐ ┌──────┐ ┌──────┐        │
│ │  0   │ │  0   │ │  0   │ │  0   │        │
│ │Upload│ │Access│ │Pending│ │Admin │        │
│ └──────┘ └──────┘ └──────┘ └──────┘        │
│                                              │
│ 📤 Recently Uploaded                         │
│ [Upload New]                                 │
│                                              │
│ No images uploaded yet                       │
│ [Upload Your First Image]                    │
│                                              │
│ 🖼️ Accessible Images                         │
│ [View All]                                   │
│                                              │
│ No accessible images                         │
└─────────────────────────────────────────────┘
```

## 🎯 Expected Behavior

1. **Server starts** → Terminal shows "Running on http://0.0.0.0:5000"
2. **Browser opens** → You see login page
3. **After login** → Dashboard appears with statistics
4. **Navigation works** → Click menu items to navigate
5. **Upload works** → (If cloud storage configured) Upload images
6. **Access requests** → Users can request image access

## 🛑 To Stop the Server

Press **Ctrl + C** in the terminal window

## ❌ Common Issues & Solutions

### Issue: "Python was not found"
**Solution:** Install Python and check "Add Python to PATH"

### Issue: "Module not found"
**Solution:** 
```bash
venv\Scripts\activate
pip install -r requirements.txt
```

### Issue: "Port 5000 already in use"
**Solution:** Close other apps or change port in `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)
```

### Issue: Can't see the website
**Solution:** 
- Make sure server is running (check terminal)
- Try: http://127.0.0.1:5000
- Check firewall settings

## ✅ Success Indicators

You'll know it's working when:
- ✅ Terminal shows "Running on http://0.0.0.0:5000"
- ✅ Browser shows login page at localhost:5000
- ✅ You can login with admin credentials
- ✅ Dashboard loads after login
- ✅ Navigation menu appears at top

## 📝 Next Steps After Running

1. **Upload an image** (requires AWS S3 setup)
2. **Create access requests** (login as test user)
3. **Approve/reject requests** (as admin)
4. **Configure email** (for notifications)
5. **Customize** (change passwords, add users)

For detailed setup, see `SETUP.md` or `HOW_TO_RUN.md`

