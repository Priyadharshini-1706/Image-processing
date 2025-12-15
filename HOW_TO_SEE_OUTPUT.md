# 🚀 How to See the Output - Step by Step Guide

## Method 1: Using the Batch File (Easiest) ⭐

1. **Open File Explorer** and navigate to:
   ```
   d:\Image processing
   ```

2. **Double-click** the file: `START_HERE.bat`

3. **A black window will open** showing:
   ```
   ============================================================
     Cloud-Based Image Access Control System
     Starting Server...
   ============================================================
   
   [1/3] Activating virtual environment...
   [OK] Virtual environment activated
   
   [2/3] Checking database...
   [OK] Database ready
   
   [3/3] Starting Flask server...
   
   ============================================================
     Server will be available at:
     http://localhost:5000
   
     Login Credentials:
     Email: admin@example.com
     Password: admin123
   
     Press Ctrl+C to stop the server
   ============================================================
   
    * Serving Flask app 'app'
    * Debug mode: on
    * Running on http://127.0.0.1:5000
   Press CTRL+C to quit
   ```

4. **Keep this window open!** (Don't close it)

5. **Open your web browser** (Chrome, Edge, Firefox, etc.)

6. **Type in the address bar:**
   ```
   http://localhost:5000
   ```
   OR
   ```
   http://127.0.0.1:5000
   ```

7. **Press Enter** - You should see the **Login Page**!

---

## Method 2: Manual Command Prompt

1. **Open Command Prompt:**
   - Press `Windows Key + R`
   - Type: `cmd`
   - Press Enter

2. **Navigate to project folder:**
   ```bash
   cd "d:\Image processing"
   ```

3. **Activate virtual environment:**
   ```bash
   venv\Scripts\activate
   ```
   You should see `(venv)` at the start of the prompt.

4. **Start the server:**
   ```bash
   py app.py
   ```

5. **Wait for this message:**
   ```
   =============================================================
   Flask Application Starting...
   Server will be available at: http://localhost:5000
   Press Ctrl+C to stop the server
   =============================================================
   
    * Running on http://127.0.0.1:5000
   ```

6. **Open your browser** → http://localhost:5000

7. **Keep the Command Prompt window open!**

---

## What You'll See in the Browser

### Step 1: Login Page
```
┌─────────────────────────────────────────┐
│  🔒 Login                               │
│  Access your image management dashboard │
│                                         │
│  📧 Email Address                       │
│  [admin@example.com        ]            │
│                                         │
│  🔑 Password                            │
│  [••••••••              ]               │
│                                         │
│  [  🔓 Login  ]                         │
│                                         │
│  Default credentials:                  │
│  Admin: admin@example.com / admin123   │
└─────────────────────────────────────────┘
```

### Step 2: After Login - Dashboard
- Statistics cards showing:
  - Uploaded Images: 0
  - Accessible Images: 0
  - Pending Requests: 0
- Navigation menu at top
- Sections for uploaded images and accessible images

### Step 3: Available Pages
- **Dashboard** - Overview and statistics
- **Images** - Browse all accessible images
- **Upload** - Upload new images
- **Requests** - Manage access requests

---

## Login Credentials

**Admin Account:**
- Email: `admin@example.com`
- Password: `admin123`

**Test User Account:**
- Email: `user@example.com`
- Password: `user123`

---

## ⚠️ Important Notes

1. **Keep the server window open** - Closing it stops the server
2. **The server must be running** - No server = website won't work
3. **One server at a time** - Don't start multiple servers

---

## 🐛 Troubleshooting

### "Site can't be reached"
- Make sure the server is running (check the terminal window)
- Make sure you typed: `http://localhost:5000` correctly
- Try: `http://127.0.0.1:5000` instead

### "Port already in use"
- Close any other running servers
- Or change the port in `app.py` (line 50): `port=5001`

### Server won't start
- Make sure virtual environment is activated: `venv\Scripts\activate`
- Check for error messages in the terminal
- Make sure you're in the correct folder: `d:\Image processing`

### Browser shows error
- Check the terminal window for error messages
- Make sure the server is still running
- Try refreshing the page (F5)

---

## ✅ Success Indicators

You'll know it's working when:
- ✅ Terminal shows: `Running on http://127.0.0.1:5000`
- ✅ Browser shows login page at http://localhost:5000
- ✅ You can login with admin credentials
- ✅ Dashboard loads after login
- ✅ Navigation menu appears at top

---

## 🛑 To Stop the Server

In the terminal/command window where the server is running:
- Press **Ctrl + C**
- The server will stop
- You can close the window

---

## 📝 Quick Summary

1. **Start server** → Double-click `START_HERE.bat` OR run `py app.py`
2. **Wait for** → `Running on http://127.0.0.1:5000`
3. **Open browser** → http://localhost:5000
4. **Login** → admin@example.com / admin123
5. **Explore** → Dashboard, Images, Upload, Requests

**That's it! You should now see the application running! 🎉**

