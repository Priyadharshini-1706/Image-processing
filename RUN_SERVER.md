# How to Run the Server

## The server is not starting automatically. Follow these steps:

### Method 1: Run from Command Prompt (Recommended)

1. **Open Command Prompt** (not PowerShell)
2. Navigate to the project folder:
   ```
   cd "d:\Image processing"
   ```
3. Activate virtual environment:
   ```
   venv\Scripts\activate
   ```
4. Run the application:
   ```
   py app.py
   ```

### Method 2: Use the Batch File

1. **Double-click** `start_server.bat` in the project folder
2. A window will open showing the server output
3. Keep this window open while using the application

### Method 3: Run from PowerShell

1. Open PowerShell in the project folder
2. Run:
   ```powershell
   cd "d:\Image processing"
   .\venv\Scripts\Activate.ps1
   py app.py
   ```

## Expected Output

When the server starts successfully, you should see:

```
============================================================
Flask Application Starting...
Server will be available at: http://localhost:5000
Press Ctrl+C to stop the server
============================================================

 * Serving Flask app 'app'
 * Debug mode: on
WARNING: This is a development server...
 * Running on http://127.0.0.1:5000
Press CTRL+C to quit
 * Restarting with stat
 * Debugger is active!
```

## Troubleshooting

### If port 5000 is already in use:

Edit `app.py` and change the port:
```python
app.run(debug=True, host='127.0.0.1', port=5001)
```

Then access at: http://localhost:5001

### If you see import errors:

Make sure virtual environment is activated:
```
venv\Scripts\activate
```

### If firewall blocks the connection:

1. Windows Firewall may be blocking Python
2. Allow Python through firewall when prompted
3. Or run: `py app.py` and allow access when prompted

## After Server Starts

1. **Open your browser**
2. Go to: **http://localhost:5000**
3. You should see the **Login page**
4. Login with:
   - Email: `admin@example.com`
   - Password: `admin123`

## Important Notes

- **Keep the terminal window open** while using the application
- The server stops when you close the terminal or press Ctrl+C
- To stop the server: Press **Ctrl+C** in the terminal

