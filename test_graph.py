#!/usr/bin/env python3
"""
Test Microsoft Graph API Connection
"""

import sys
sys.path.insert(0, 'office_ai_agent')

from graph_email import test_graph_api

if __name__ == "__main__":
    print("\n" + "=" * 60)
    print("Microsoft Graph API Test")
    print("=" * 60 + "\n")
    
    success = test_graph_api()
    
    if success:
        print("\n✅ SUCCESS!")
        print("Your app is ready to send emails via Microsoft Graph API")
        print("\nNext: Run 'streamlit run office_ai_agent/app.py'")
    else:
        print("\n❌ Authentication failed")
        print("Make sure you have a Microsoft 365 account")
    
    print("\n" + "=" * 60)
