#!/usr/bin/env python
import os
import sys
os.chdir(os.path.dirname(__file__))

from main import app, db
from models import User

with app.app_context():
    users = User.query.all()
    print("\n" + "="*80)
    print("USERS IN DATABASE")
    print("="*80)
    
    if not users:
        print("No users found in database!")
    else:
        for user in users:
            email = getattr(user, 'email', None) or 'NOT SET'
            print(f"\nUser ID: {user.id}")
            print(f"  Username: {user.username}")
            print(f"  Email: {email}")
            print(f"  Is Admin: {user.is_admin}")
            print(f"  Is HR: {user.is_hr}")
    
    print("\n" + "="*80)
