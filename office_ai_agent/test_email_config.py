#!/usr/bin/env python3
"""
Email Configuration Test Script
Tests if the email credentials are correctly configured and the SMTP connection works.
"""

import os
import smtplib
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def test_email_config():
    """Test email configuration and SMTP connection."""
    
    print("=" * 60)
    print("EMAIL CONFIGURATION TEST")
    print("=" * 60)
    
    # Load credentials
    sender_email = os.getenv("EMAIL_USER", "").strip()
    sender_password = os.getenv("EMAIL_PASSWORD", "").strip()
    smtp_server = os.getenv("SMTP_SERVER", "smtp.office365.com").strip()
    smtp_port = int(os.getenv("SMTP_PORT", "587"))
    
    # Check if credentials exist
    print("\n1️⃣ CHECKING CREDENTIALS...")
    print(f"   EMAIL_USER: {'✅ Configured' if sender_email else '❌ Missing'}")
    print(f"   EMAIL_PASSWORD: {'✅ Configured' if sender_password else '❌ Missing'}")
    print(f"   SMTP_SERVER: {smtp_server}")
    print(f"   SMTP_PORT: {smtp_port}")
    
    if not sender_email or not sender_password:
        print("\n❌ ERROR: Email credentials are not configured!")
        print("   Please update .env file with EMAIL_USER and EMAIL_PASSWORD")
        return False
    
    # Test SMTP connection
    print("\n2️⃣ TESTING SMTP CONNECTION...")
    try:
        server = smtplib.SMTP(smtp_server, smtp_port, timeout=10)
        print("   ✅ SMTP server connected")
        
        server.starttls()
        print("   ✅ TLS encryption enabled")
        
        server.login(sender_email, sender_password)
        print("   ✅ Authentication successful")
        
        server.quit()
        print("   ✅ Connection closed gracefully")
        
        print("\n✅ ALL TESTS PASSED - Email is configured correctly!")
        print(f"   Ready to send emails from: {sender_email}")
        return True
        
    except smtplib.SMTPAuthenticationError:
        print("   ❌ AUTHENTICATION FAILED")
        print("   Please check EMAIL_USER and EMAIL_PASSWORD in .env")
        return False
    except smtplib.SMTPException as e:
        print(f"   ❌ SMTP ERROR: {str(e)}")
        return False
    except Exception as e:
        print(f"   ❌ CONNECTION ERROR: {str(e)}")
        return False

if __name__ == "__main__":
    success = test_email_config()
    exit(0 if success else 1)
