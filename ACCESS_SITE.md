# ✅ Server is Running! How to Access It

## 🎉 Good News
The server **IS running** on port 5000!

## 🌐 How to Access the Website

### Step 1: Open Your Web Browser
Open any web browser:
- Google Chrome
- Microsoft Edge
- Firefox
- Opera

### Step 2: Enter the URL
Type or paste this in the address bar:

```
http://localhost:5000
```

**OR**

```
http://127.0.0.1:5000
```

### Step 3: Press Enter
You should see the **Login Page**

## 🔑 Login Credentials

**Admin Account:**
- **Email:** `admin@example.com`
- **Password:** `admin123`

**Test User Account:**
- **Email:** `user@example.com`
- **Password:** `user123`

## ❌ If "Site Can't Be Reached" Error

### Solution 1: Check the Server is Running
1. Look for a terminal/command prompt window
2. It should show: `Running on http://127.0.0.1:5000`
3. If the window is closed, the server stopped

### Solution 2: Restart the Server
1. Open Command Prompt in the project folder
2. Run:
   ```
   cd "d:\Image processing"
   venv\Scripts\activate
   py app.py
   ```
3. Wait for: `Running on http://127.0.0.1:5000`
4. Then try the browser again

### Solution 3: Check Firewall
1. Windows may be blocking Python
2. When you run `py app.py`, Windows may ask to allow access
3. Click "Allow access" if prompted

### Solution 4: Try Different URL
Try these URLs one by one:
- http://localhost:5000
- http://127.0.0.1:5000
- http://0.0.0.0:5000

### Solution 5: Check Port
If port 5000 is busy, the server might be on a different port.
Check the terminal output for the actual port number.

### Solution 6: Clear Browser Cache
1. Press `Ctrl + Shift + Delete`
2. Clear cached images and files
3. Try again

## 🔍 Verify Server is Running

Open Command Prompt and run:
```
netstat -ano | findstr ":5000"
```

If you see output like:
```
TCP    0.0.0.0:5000           0.0.0.0:0              LISTENING
```

The server is running! ✅

## 📝 Quick Test

1. **Keep the server terminal open**
2. **Open browser** → http://localhost:5000
3. **You should see:** Login page with email and password fields
4. **Login** with admin credentials
5. **You should see:** Dashboard with statistics

## 🛑 To Stop the Server

In the terminal window where the server is running:
- Press **Ctrl + C**
- The server will stop

## 💡 Tips

- **Keep the terminal window open** while using the website
- The server must be running for the website to work
- If you close the terminal, the server stops
- Restart the server to use the website again

