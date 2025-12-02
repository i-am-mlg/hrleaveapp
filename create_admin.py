#!/usr/bin/env python
import os
import sys
os.chdir(os.path.dirname(__file__))

# Set up Flask app context
from main import app, db
from models import User

with app.app_context():
    # Check if admin exists
    admin = User.query.filter_by(username='admin').first()
    
    if admin:
        print("Admin user already exists!")
        print(f"  ID: {admin.id}")
        print(f"  Email: {admin.email or 'NOT SET'}")
        if not admin.email:
            print("\n⚠️ Admin has NO EMAIL set!")
            print("Updating admin email to: ousmanjarju28@gmail.com")
            admin.email = 'ousmanjarju28@gmail.com'
            db.session.commit()
            print("✅ Admin email updated!")
    else:
        # Create admin user
        admin = User(
            username='admin',
            password='admin123',
            name='Administrator',
            employee_id='ADM001',
            is_admin=True,
            is_hr=True,
            is_active=True,
            email='ousmanjarju28@gmail.com'
        )
        db.session.add(admin)
        db.session.commit()
        print("✅ Admin user created successfully!")
        print(f"  Username: admin")
        print(f"  Password: admin123")
        print(f"  Email: ousmanjarju28@gmail.com")
    
    # List all users
    print("\n" + "="*70)
    print("ALL USERS IN DATABASE:")
    print("="*70)
    users = User.query.all()
    if users:
        print(f"{'ID':<5} {'Username':<15} {'Email':<30} {'Admin':<10}")
        print("-"*70)
        for user in users:
            email_display = user.email if user.email else 'NOT SET'
            admin_display = 'YES' if user.is_admin else 'NO'
            print(f"{user.id:<5} {user.username:<15} {email_display:<30} {admin_display:<10}")
    else:
        print("No users found!")
    
    print("="*70)
