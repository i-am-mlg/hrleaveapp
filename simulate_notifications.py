#!/usr/bin/env python
import os
os.chdir(os.path.dirname(__file__))

from main import app, db
from models import User, Leave
from utils import send_email, send_admin_emails

with app.app_context():
    # Pick the user with the known Gmail address
    user = User.query.filter(User.email=='ousmanjarju28@gmail.com').first()
    if not user:
        print('User with email ousmanjarju28@gmail.com not found')
    else:
        print(f"Simulating notifications for user: {user.username} (id={user.id})\nEmail: {user.email}")

        # Build admin notification (mimic apply_leave)
        subject = 'SIMULATION: New Leave Request Pending Approval'
        body = (
            f'A new (simulated) leave request has been submitted.\n\n'
            f'Employee: {user.name} ({user.employee_id})\n'
            f'Designation: {getattr(user, "designation", "Employee")}\n'
            f'Leave Type: Annual Leave\n'
            f'Date Range: 2025-11-24 to 2025-11-25\n'
            f'Duration: 2 day(s)\n\n'
            f'Review: {"SIMULATION"}\n'
        )
        html_body = f"<p>This is a <b>simulation</b> leave request for {user.name}.</p>"

        print('\nSending admin notification(s)...')
        admin_sent = send_admin_emails(subject, body, html_body=html_body)
        print(f'Admin emails sent? {admin_sent}')

        print('\nSending applicant notification...')
        user_subject = 'SIMULATION: Leave Application Received'
        user_body = (
            'This is a simulated confirmation that your leave application has been received and is pending approval.\n\n'
            'You can ignore this message (simulation).'
        )
        user_sent = send_email(user.email, user_subject, user_body)
        print(f'Applicant email sent? {user_sent}')
