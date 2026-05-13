#!/usr/bin/env python3
"""Test multiple Office 365 SMTP ports"""
import smtplib
from dotenv import load_dotenv
import os
import socket

load_dotenv()

email_user = os.getenv("EMAIL_USER", "").strip()
email_password = os.getenv("EMAIL_PASSWORD", "").strip()

print("Testing Office 365 SMTP Ports...")
print("=" * 60)
print(f"Email: {email_user}")
print(f"Password: {email_password[:5]}***")
print("=" * 60)

# List of ports to try
ports_to_try = [
    ("smtp.office365.com", 587, "TLS on 587 (Standard)"),
    ("smtp.office365.com", 25, "SMTP on port 25"),
    ("smtp-mail.outlook.com", 587, "Outlook TLS on 587"),
    ("smtp-mail.outlook.com", 25, "Outlook SMTP on 25"),
]

for server_addr, port, description in ports_to_try:
    print(f"\nTrying: {description}")
    print(f"Server: {server_addr}:{port}")
    
    try:
        # Test basic connection
        print("  1. Testing socket connection...", end="")
        sock = socket.create_connection((server_addr, port), timeout=5)
        sock.close()
        print(" ✅")
        
        # Test SMTP connection
        print("  2. Connecting SMTP...", end="")
        server = smtplib.SMTP(server_addr, port, timeout=10)
        print(" ✅")
        
        print("  3. Starting TLS...", end="")
        server.starttls()
        print(" ✅")
        
        print("  4. Logging in...", end="")
        server.login(email_user, email_password)
        print(" ✅")
        
        server.quit()
        print(f"\n✅ SUCCESS with {description}!")
        print(f"Use this in .env:")
        print(f"  SMTP_SERVER={server_addr}")
        print(f"  SMTP_PORT={port}")
        break
        
    except TimeoutError:
        print(" ❌ Timeout")
    except socket.timeout:
        print(" ❌ Socket timeout (firewall blocked)")
    except smtplib.SMTPAuthenticationError:
        print(f" ❌ Auth failed (check password)")
    except Exception as e:
        print(f" ❌ {type(e).__name__}")

print("\n" + "=" * 60)
print("If all failed: Check with your IT/admin about SMTP access")
