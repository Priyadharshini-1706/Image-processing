# Cloud-Based Image Access Control System

A comprehensive web application for managing and controlling access to images stored in cloud storage with email notifications.

## Features

- 🔐 User authentication and authorization
- ☁️ Cloud storage integration (AWS S3 compatible)
- 📧 Email notifications for access requests and approvals
- 🖼️ Image upload and management
- 👥 Role-based access control (Admin, User)
- 🔒 Granular permission system
- 📱 Modern responsive web UI

## Tech Stack

- **Backend**: Python Flask
- **Database**: SQLite (easily upgradeable to PostgreSQL)
- **Cloud Storage**: AWS S3 (or S3-compatible services)
- **Email**: SMTP (Gmail, SendGrid, etc.)
- **Frontend**: HTML5, CSS3, JavaScript

## Quick Start

### Windows:
```bash
run.bat
```

### Linux/Mac:
```bash
chmod +x run.sh
./run.sh
```

## Installation (Manual)

1. Navigate to the project directory:
```bash
cd "Image processing"
```

2. Create a virtual environment:
```bash
python -m venv venv
venv\Scripts\activate  # On Windows
# or
source venv/bin/activate  # On Linux/Mac
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Configure environment variables:
Create a `.env` file in the project root. See `SETUP.md` for detailed configuration instructions.

5. Initialize the database:
```bash
python init_db.py
```

6. Run the application:
```bash
python app.py
```

7. Open your browser and navigate to:
```
http://localhost:5000
```

For detailed setup instructions, see [SETUP.md](SETUP.md).

## Default Accounts

After running `init_db.py`, the following accounts are created:

**Admin Account:**
- **Email**: admin@example.com
- **Password**: admin123

**Test User Account:**
- **Email**: user@example.com
- **Password**: user123

⚠️ **Change these passwords immediately in production!**

## Configuration

### Cloud Storage Setup

1. Create an AWS S3 bucket (or use S3-compatible service)
2. Configure IAM user with S3 access
3. Add credentials to `.env` file

### Email Setup

For Gmail:
1. Enable 2-factor authentication
2. Generate an app-specific password
3. Use the app password in `MAIL_PASSWORD`

For other providers, adjust `MAIL_SERVER` and `MAIL_PORT` accordingly.

## Project Structure

```
.
├── app.py                 # Main Flask application
├── config.py              # Configuration management
├── models.py              # Database models
├── routes.py              # API routes
├── cloud_storage.py       # Cloud storage integration
├── email_service.py       # Email notification service
├── utils.py               # Utility functions
├── init_db.py             # Database initialization
├── templates/             # HTML templates
│   ├── base.html
│   ├── login.html
│   ├── dashboard.html
│   ├── upload.html
│   ├── images.html
│   └── access_requests.html
├── static/                # Static files
│   ├── css/
│   ├── js/
│   └── images/
└── uploads/               # Local uploads (temporary)
```

## Usage

1. **Login**: Use admin credentials to access the system
2. **Upload Images**: Upload images that will be stored in cloud storage
3. **Manage Access**: Grant or revoke access to users
4. **View Images**: Access granted images through the web interface
5. **Request Access**: Users can request access to images

## License

MIT License

