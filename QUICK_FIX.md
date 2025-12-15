# 🔧 Quick Fix: Site Can't Be Reached

## ✅ Solution: Run the Server Manually

The server needs to be running for the website to work. Follow these steps:

### Step 1: Open Command Prompt
1. Press `Windows Key + R`
2. Type: `cmd`
3. Press Enter

### Step 2: Navigate to Project Folder
Type this command and press Enter:
```
cd "d:\Image processing"
```

### Step 3: Activate Virtual Environment
Type this command and press Enter:
```
venv\Scripts\activate
```

You should see `(venv)` at the beginning of the command prompt.

### Step 4: Start the Server
Type this command and press Enter:
```
py app.py
```

### Step 5: Wait for Server to Start
You should see output like:
```
============================================================
Flask Application Starting...
Server will be available at: http://localhost:5000
Press Ctrl+C to stop the server
============================================================

 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
Press CTRL+C to quit
```

### Step 6: Open Browser
**IMPORTANT:** Keep the Command Prompt window open!

1. Open your web browser
2. Go to: **http://localhost:5000**
3. You should see the Login page

## 🎯 Alternative: Use the Batch File

**Easier method:**

1. **Double-click** `START_HERE.bat` in the project folder
2. A window will open and start the server automatically
3. Wait for the server to start
4. Open browser → http://localhost:5000

## ⚠️ Important Notes

1. **Keep the terminal window open** - Closing it stops the server
2. **The server must be running** - No server = website won't work
3. **One server at a time** - Don't start multiple servers

## 🔍 Check if Server is Running

If you're not sure if the server is running:

1. Look for a Command Prompt window showing Flask output
2. Or run in a new terminal:
   ```
   netstat -ano | findstr ":5000"
   ```
3. If you see output, the server is running ✅

## 🐛 Common Issues

### Issue: "Port already in use"
**Solution:** Another server is running. Close it first or use a different port.

### Issue: "Module not found"
**Solution:** Make sure virtual environment is activated:
```
venv\Scripts\activate
```

### Issue: "Database error"
**Solution:** Run:
```
py init_db.py
```

### Issue: Firewall blocking
**Solution:** When Windows asks to allow Python, click "Allow access"

## 📞 Still Not Working?

1. Make sure you're in the correct folder: `d:\Image processing`
2. Make sure virtual environment is activated (see `(venv)` in prompt)
3. Check for error messages in the terminal
4. Try restarting your computer
5. Try a different port (edit `app.py` and change `port=5000` to `port=5001`)

