"""
Setup Verification Script
This script checks if all requirements are met to run the application
"""
import sys
import os

def check_python():
    """Check Python version"""
    print("=" * 60)
    print("SETUP VERIFICATION - Cloud-Based Image Access Control System")
    print("=" * 60)
    print()
    
    version = sys.version_info
    print(f"✓ Python Version: {version.major}.{version.minor}.{version.micro}")
    
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("  ⚠️  Warning: Python 3.8 or higher is recommended")
    else:
        print("  ✓ Python version is compatible")
    print()
    return True

def check_files():
    """Check if required files exist"""
    print("Checking required files...")
    required_files = [
        'app.py',
        'config.py',
        'models.py',
        'routes.py',
        'cloud_storage.py',
        'email_service.py',
        'utils.py',
        'init_db.py',
        'requirements.txt'
    ]
    
    missing = []
    for file in required_files:
        if os.path.exists(file):
            print(f"  ✓ {file}")
        else:
            print(f"  ✗ {file} - MISSING")
            missing.append(file)
    
    print()
    return len(missing) == 0

def check_env():
    """Check if .env file exists"""
    print("Checking configuration...")
    if os.path.exists('.env'):
        print("  ✓ .env file exists")
        return True
    else:
        print("  ⚠️  .env file not found")
        print("  → Creating minimal .env file...")
        env_content = """SECRET_KEY=dev-secret-key-change-in-production-12345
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
MAX_UPLOAD_SIZE=10485760
ALLOWED_EXTENSIONS=jpg,jpeg,png,gif,webp
"""
        try:
            with open('.env', 'w') as f:
                f.write(env_content)
            print("  ✓ .env file created")
            return True
        except Exception as e:
            print(f"  ✗ Failed to create .env: {e}")
            return False

def check_database():
    """Check if database exists"""
    if os.path.exists('image_access.db'):
        print("  ✓ Database file exists")
        return True
    else:
        print("  ⚠️  Database not initialized")
        print("  → Run 'python init_db.py' to create database")
        return False

def main():
    """Main verification function"""
    all_ok = True
    
    # Check Python
    if not check_python():
        all_ok = False
    
    # Check files
    if not check_files():
        print("⚠️  Some required files are missing!")
        all_ok = False
    
    # Check .env
    if not check_env():
        all_ok = False
    
    # Check database
    check_database()
    
    print()
    print("=" * 60)
    if all_ok:
        print("✓ Setup looks good!")
        print()
        print("Next steps:")
        print("  1. Install dependencies: pip install -r requirements.txt")
        print("  2. Initialize database: python init_db.py")
        print("  3. Run application: python app.py")
        print("  4. Open browser: http://localhost:5000")
    else:
        print("⚠️  Some issues found. Please fix them before running.")
    print("=" * 60)

if __name__ == '__main__':
    main()

