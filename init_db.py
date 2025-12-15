"""
Initialize database with default admin user
"""
from app import create_app
from models import db, User

def init_database():
    """Initialize database and create default admin user"""
    app = create_app()
    
    with app.app_context():
        # Create all tables
        db.create_all()
        
        # Check if admin user exists
        admin = User.query.filter_by(email='admin@example.com').first()
        
        if not admin:
            # Create default admin user
            admin = User(
                email='admin@example.com',
                username='admin',
                role='admin',
                is_active=True
            )
            admin.set_password('admin123')
            
            db.session.add(admin)
            db.session.commit()
            print("[OK] Default admin user created:")
            print("  Email: admin@example.com")
            print("  Password: admin123")
            print("  WARNING: Please change this password in production!")
        else:
            print("[OK] Admin user already exists")
        
        # Create a test user
        test_user = User.query.filter_by(email='user@example.com').first()
        if not test_user:
            test_user = User(
                email='user@example.com',
                username='testuser',
                role='user',
                is_active=True
            )
            test_user.set_password('user123')
            db.session.add(test_user)
            db.session.commit()
            print("[OK] Test user created:")
            print("  Email: user@example.com")
            print("  Password: user123")
        
        print("\n[OK] Database initialized successfully!")

if __name__ == '__main__':
    init_database()

