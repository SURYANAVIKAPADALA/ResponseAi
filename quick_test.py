#!/usr/bin/env python3
"""Quick email test for Office 365"""
import smtplib
from dotenv import load_dotenv
import os

load_dotenv()

print("Testing Office 365 SMTP Connection...")
print("-" * 50)

smtp_server = os.getenv("SMTP_SERVER", "smtp.office365.com").strip()
smtp_port = int(os.getenv("SMTP_PORT", "587"))
email_user = os.getenv("EMAIL_USER", "").strip()
email_password = os.getenv("EMAIL_PASSWORD", "").strip()

print(f"Server: {smtp_server}")
print(f"Port: {smtp_port}")
print(f"User: {email_user}")
print("-" * 50)

try:
    print("1. Connecting to SMTP server...")
    server = smtplib.SMTP(smtp_server, smtp_port, timeout=10)
    print("   ✅ Connected!")
    
    print("2. Starting TLS...")
    server.starttls()
    print("   ✅ TLS started!")
    
    print("3. Logging in...")
    server.login(email_user, email_password)
    print("   ✅ Authenticated!")
    
    server.quit()
    print("\n✅ SUCCESS! All checks passed!")
    print("Email is ready to send!")
    
except TimeoutError:
    print("   ❌ Connection timeout!")
    print("   This might be a firewall or network issue")
except smtplib.SMTPAuthenticationError:
    print("   ❌ Authentication failed!")
    print("   Check your email and password")
except Exception as e:
    print(f"   ❌ Error: {e}")
