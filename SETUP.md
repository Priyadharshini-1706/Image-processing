# Setup Guide - Cloud-Based Image Access Control System

This guide will help you set up and run the Cloud-Based Image Access Control System.

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- AWS S3 account (or S3-compatible storage service)
- Email account for notifications (Gmail, SendGrid, etc.)

## Step 1: Clone and Navigate to Project

```bash
cd "Image processing"
```

## Step 2: Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

## Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

## Step 4: Configure Environment Variables

Create a `.env` file in the project root with the following content:

```env
# Flask Configuration
SECRET_KEY=your-secret-key-here-change-in-production
DATABASE_URL=sqlite:///image_access.db

# AWS S3 Configuration
AWS_ACCESS_KEY_ID=your-aws-access-key-id
AWS_SECRET_ACCESS_KEY=your-aws-secret-access-key
AWS_REGION=us-east-1
S3_BUCKET_NAME=your-bucket-name

# For S3-compatible services (e.g., DigitalOcean Spaces, MinIO), also set:
# S3_ENDPOINT_URL=https://nyc3.digitaloceanspaces.com

# Email Configuration
# For Gmail, you need to:
# 1. Enable 2-factor authentication
# 2. Generate an app-specific password
# 3. Use the app password in MAIL_PASSWORD
MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USE_TLS=True
MAIL_USERNAME=your-email@gmail.com
MAIL_PASSWORD=your-app-password
MAIL_DEFAULT_SENDER=your-email@gmail.com

# Upload Configuration
MAX_UPLOAD_SIZE=10485760
ALLOWED_EXTENSIONS=jpg,jpeg,png,gif,webp
```

### AWS S3 Setup

1. Create an AWS account (if you don't have one)
2. Create an S3 bucket
3. Create an IAM user with S3 access permissions
4. Generate access keys for the IAM user
5. Add the credentials to your `.env` file

### Email Setup (Gmail Example)

1. Go to your Google Account settings
2. Enable 2-Step Verification
3. Go to App Passwords
4. Generate a new app password for "Mail"
5. Use this app password in `MAIL_PASSWORD`

For other email providers, adjust `MAIL_SERVER` and `MAIL_PORT` accordingly:
- **Outlook/Hotmail**: `smtp-mail.outlook.com`, port `587`
- **SendGrid**: `smtp.sendgrid.net`, port `587`
- **Custom SMTP**: Use your provider's settings

## Step 5: Initialize Database

```bash
python init_db.py
```

This will:
- Create the database tables
- Create a default admin user:
  - Email: `admin@example.com`
  - Password: `admin123`
- Create a test user:
  - Email: `user@example.com`
  - Password: `user123`

⚠️ **Important**: Change these default passwords in production!

## Step 6: Run the Application

```bash
python app.py
```

The application will start on `http://localhost:5000`

## Step 7: Access the Application

1. Open your browser and navigate to `http://localhost:5000`
2. Login with the admin credentials:
   - Email: `admin@example.com`
   - Password: `admin123`

## Features Overview

### For Administrators:
- Upload images to cloud storage
- View all images
- Manage access requests
- Approve/reject access requests
- Delete images
- Receive email notifications for access requests

### For Regular Users:
- Upload images
- View accessible images (public + granted access)
- Request access to private images
- View access request status
- Receive email notifications when access is approved/rejected

## Troubleshooting

### Database Issues
If you encounter database errors, delete the `image_access.db` file and run `python init_db.py` again.

### Cloud Storage Issues
- Verify your AWS credentials are correct
- Ensure your S3 bucket exists and is accessible
- Check bucket permissions
- For S3-compatible services, ensure `S3_ENDPOINT_URL` is set correctly

### Email Issues
- Verify email credentials are correct
- For Gmail, ensure you're using an app password, not your regular password
- Check firewall settings for SMTP ports
- Verify `MAIL_SERVER` and `MAIL_PORT` are correct for your provider

### Upload Issues
- Check file size (default max: 10MB)
- Verify file type is allowed (jpg, jpeg, png, gif, webp)
- Ensure cloud storage is properly configured

## Production Deployment

Before deploying to production:

1. **Change SECRET_KEY**: Generate a strong random secret key
2. **Change default passwords**: Update admin and test user passwords
3. **Use PostgreSQL**: Replace SQLite with PostgreSQL for better performance
4. **Set up proper logging**: Configure logging for production
5. **Use environment variables**: Don't commit `.env` file
6. **Enable HTTPS**: Use SSL/TLS certificates
7. **Configure CORS**: If using API endpoints
8. **Set up monitoring**: Add error tracking and monitoring
9. **Backup database**: Set up regular database backups
10. **Review security**: Audit code for security vulnerabilities

## Support

For issues or questions, please refer to the main README.md file or create an issue in the repository.

