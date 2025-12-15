# How to Execute and See the Output

## Prerequisites: Install Python First

If Python is not installed on your system:

### Windows:
1. Download Python from: https://www.python.org/downloads/
2. During installation, **check "Add Python to PATH"**
3. Verify installation by opening a new terminal and running:
   ```bash
   python --version
   ```

## Execution Steps

### Method 1: Using the Quick Start Script (Easiest)

**Windows:**
1. Open Command Prompt or PowerShell in the project folder
2. Run:
   ```bash
   run.bat
   ```
   This script will:
   - Create virtual environment
   - Install dependencies
   - Initialize database
   - Start the server

**Linux/Mac:**
```bash
chmod +x run.sh
./run.sh
```

### Method 2: Manual Execution (Step by Step)

#### Step 1: Open Terminal/Command Prompt
Navigate to the project folder:
```bash
cd "d:\Image processing"
```

#### Step 2: Create Virtual Environment
```bash
python -m venv venv
```

#### Step 3: Activate Virtual Environment

**Windows (Command Prompt):**
```bash
venv\Scripts\activate
```

**Windows (PowerShell):**
```bash
venv\Scripts\Activate.ps1
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

You should see `(venv)` at the beginning of your command prompt.

#### Step 4: Install Dependencies
```bash
pip install -r requirements.txt
```

**Expected Output:**
```
Collecting Flask==3.0.0
  Downloading Flask-3.0.0-py3-none-any.whl
...
Successfully installed Flask-3.0.0 ...
```

#### Step 5: Create .env File

Create a file named `.env` in the project root with this content:

```env
SECRET_KEY=dev-secret-key-change-in-production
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

**Note:** For initial testing, you can leave AWS and email fields empty. The app will run but uploads won't work without cloud storage configured.

#### Step 6: Initialize Database
```bash
python init_db.py
```

**Expected Output:**
```
✓ Default admin user created:
  Email: admin@example.com
  Password: admin123
  ⚠️  Please change this password in production!
✓ Test user created:
  Email: user@example.com
  Password: user123

✓ Database initialized successfully!
```

#### Step 7: Run the Application
```bash
python app.py
```

**Expected Output:**
```
 * Serving Flask app 'app'
 * Debug mode: on
WARNING: This is a development server. Do not use it in a production deployment.
 * Running on http://0.0.0.0:5000
Press CTRL+C to quit
 * Restarting with stat
 * Debugger is active!
 * Debugger PIN: xxx-xxx-xxx
```

## Viewing the Output

### In Browser:
1. Open your web browser (Chrome, Firefox, Edge, etc.)
2. Go to: **http://localhost:5000**
3. You should see the **Login Page**

### Login Credentials:
- **Email:** `admin@example.com`
- **Password:** `admin123`

### What You'll See:

1. **Login Page** - Enter credentials and click "Login"
2. **Dashboard** - Shows:
   - Statistics (uploaded images, accessible images, pending requests)
   - Recently uploaded images
   - Accessible images
   - Pending access requests (for admins)

3. **Navigation Menu** - Top navigation with:
   - Dashboard
   - Images
   - Upload
   - Requests
   - User info and Logout

4. **Upload Page** - Drag and drop or select images to upload
5. **Images Page** - Browse all accessible images
6. **Access Requests** - View and manage permission requests

## Console Output While Running

When the app is running, you'll see:
- Request logs for each page visit
- Error messages (if any)
- Debug information (in debug mode)

Example console output:
```
127.0.0.1 - - [01/Jan/2025 10:00:00] "GET / HTTP/1.1" 302 -
127.0.0.1 - - [01/Jan/2025 10:00:01] "GET /login HTTP/1.1" 200 -
127.0.0.1 - - [01/Jan/2025 10:00:05] "POST /login HTTP/1.1" 302 -
127.0.0.1 - - [01/Jan/2025 10:00:05] "GET /dashboard HTTP/1.1" 200 -
```

## Stopping the Server

Press **Ctrl+C** in the terminal to stop the server.

## Troubleshooting

### "Python was not found"
- Install Python from python.org
- Make sure to check "Add Python to PATH" during installation
- Restart your terminal after installation

### "Module not found" errors
- Make sure virtual environment is activated (you see `(venv)` in prompt)
- Run: `pip install -r requirements.txt`

### "Port 5000 already in use"
- Close other applications using port 5000
- Or edit `app.py` and change `port=5000` to `port=5001`

### Database errors
- Delete `image_access.db` file
- Run `python init_db.py` again

### Can't access http://localhost:5000
- Make sure the server is running (check terminal output)
- Try `http://127.0.0.1:5000` instead
- Check firewall settings

## Quick Test Without Cloud Storage

To test the application without configuring AWS S3:

1. The app will start and you can login
2. You can navigate all pages
3. Image uploads will fail (expected without cloud storage)
4. All other features work normally

To enable full functionality, configure AWS S3 credentials in `.env` file.

## Next Steps

1. **Configure Cloud Storage** - Add AWS S3 credentials to `.env` for image uploads
2. **Configure Email** - Add email settings to `.env` for notifications
3. **Change Default Passwords** - Update admin and user passwords
4. **Upload Images** - Test the image upload functionality
5. **Test Access Requests** - Create a test user and request access to images

For detailed configuration, see `SETUP.md`.

