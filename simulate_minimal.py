#!/usr/bin/env python
import os
os.chdir(os.path.dirname(__file__))

from utils import send_email, send_admin_emails
from dotenv import load_dotenv

# Load .env so os.getenv in utils picks up SMTP configuration
load_dotenv()

# Known recipient (from DB inspection)
applicant_email = 'ousmanjarju28@gmail.com'

print('Starting minimal simulation (no Flask app import)')

subject_admin = 'MINIMAL SIM: New Leave Request Pending Approval'
body_admin = 'This is a minimal simulation admin notification.\nPlease ignore.'

print('\nCalling send_admin_emails...')
admin_sent = send_admin_emails(subject_admin, body_admin)
print(f'send_admin_emails returned: {admin_sent}')

print('\nCalling send_email to applicant...')
subject_user = 'MINIMAL SIM: Leave Application Received'
body_user = 'This is a minimal simulation applicant confirmation.\nPlease ignore.'
user_sent = send_email(applicant_email, subject_user, body_user)
print(f'send_email returned: {user_sent}')
