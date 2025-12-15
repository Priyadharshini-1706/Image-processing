# Quick Start Guide - How to Run the Application

## Step-by-Step Execution

### Step 1: Check Python Installation
```bash
python --version
```
Should show Python 3.8 or higher.

### Step 2: Create Virtual Environment (if not exists)
```bash
python -m venv venv
```

### Step 3: Activate Virtual Environment
**Windows:**
```bash
venv\Scripts\activate
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

### Step 4: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 5: Create .env File
Create a file named `.env` in the project root with at least these minimum settings:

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

**Note:** For testing without cloud storage/email, you can leave AWS and email fields empty. The app will still run but uploads and emails won't work.

### Step 6: Initialize Database
```bash
python init_db.py
```

This creates:
- Database tables
- Admin user: admin@example.com / admin123
- Test user: user@example.com / user123

### Step 7: Run the Application
```bash
python app.py
```

### Step 8: Open in Browser
Open your web browser and go to:
```
http://localhost:5000
```

### Step 9: Login
Use the default admin credentials:
- **Email:** admin@example.com
- **Password:** admin123

## What You'll See

1. **Login Page** - Enter credentials
2. **Dashboard** - Overview of images and requests
3. **Upload Page** - Upload images to cloud storage
4. **Images Page** - Browse all accessible images
5. **Access Requests** - Manage permission requests

## Troubleshooting

### Port Already in Use
If port 5000 is busy, edit `app.py` and change:
```python
app.run(debug=True, host='0.0.0.0', port=5000)
```
to a different port like `port=5001`

### Module Not Found
Make sure virtual environment is activated and dependencies are installed:
```bash
pip install -r requirements.txt
```

### Database Errors
Delete `image_access.db` and run `python init_db.py` again.

## Using the Quick Start Scripts

**Windows:**
```bash
run.bat
```

**Linux/Mac:**
```bash
chmod +x run.sh
./run.sh
```

These scripts automate steps 2-7 above.

