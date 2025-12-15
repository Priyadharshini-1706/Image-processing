"""Test script to run the app and show output"""
import sys
import os

print("=" * 60)
print("Starting Flask Application...")
print("=" * 60)
print()

try:
    from app import create_app
    
    app = create_app()
    
    with app.app_context():
        from models import db
        db.create_all()
        print("[OK] Database tables created/verified")
    
    print()
    print("=" * 60)
    print("Server starting on http://localhost:5000")
    print("Press Ctrl+C to stop")
    print("=" * 60)
    print()
    
    app.run(debug=True, host='0.0.0.0', port=5000, use_reloader=False)
    
except Exception as e:
    print(f"[ERROR] Failed to start application: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

