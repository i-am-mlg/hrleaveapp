#!/usr/bin/env python
import os
import sys
os.chdir(os.path.dirname(__file__))

from main import app, db
from models import User

with app.app_context():
    # List all users
    users = User.query.all()
    print("\n" + "="*70)
    print("ALL USERS IN DATABASE:")
    print("="*70)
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
