"""
Microsoft Graph API Email Sender
Uses OAuth2 and Microsoft Graph instead of SMTP
Modern, secure, and works in organizations with SMTP blocked
"""

import msal
import requests
import json
import base64
from io import BytesIO
from pathlib import Path

# Microsoft Graph Configuration
TENANT_ID = "common"  # or your specific tenant ID
CLIENT_ID = "04b07795-8ddb-461a-bbee-02f9e1bf7b46"  # Microsoft Graph CLI app ID (public)
SCOPES = ["Mail.Send"]

def get_access_token():
    """
    Get access token using device flow (no UI needed, user just logs in on browser)
    
    Returns:
        str: Access token for Microsoft Graph API
    """
    app = msal.PublicClientApplication(
        client_id=CLIENT_ID,
        authority=f"https://login.microsoftonline.com/{TENANT_ID}",
    )
    
    print("🔐 Initiating Microsoft Graph Authentication...")
    print("-" * 60)
    
    # Try to get token from cache first
    accounts = app.get_accounts()
    if accounts:
        print("✅ Using cached account")
        token_response = app.acquire_token_silent(SCOPES, account=accounts[0])
    else:
        # Use device flow for first login
        print("📱 Starting device flow authentication...")
        print("⚠️ You will need to:")
        print("  1. Copy the device code shown below")
        print("  2. Open https://microsoft.com/devicelogin in your browser")
        print("  3. Paste the code and authenticate with your Office 365 account")
        print("-" * 60)
        
        flow = app.initiate_device_flow(scopes=SCOPES)
        
        if "user_code" not in flow:
            print("❌ Failed to initiate device flow")
            return None
        
        print("\n📋 DEVICE CODE (copy this):")
        print(f"   {flow['user_code']}")
        print(f"\n🌐 Open: https://microsoft.com/devicelogin")
        print("-" * 60)
        
        token_response = app.acquire_token_by_device_flow(flow)
    
    if "access_token" in token_response:
        print("✅ Authentication successful!")
        return token_response["access_token"]
    else:
        print(f"❌ Authentication failed: {token_response.get('error_description', 'Unknown error')}")
        return None

def send_email_via_graph(recipient_email, subject, body, excel_file=None, access_token=None):
    """
    Send email using Microsoft Graph API
    
    Args:
        recipient_email (str): Email recipient
        subject (str): Email subject
        body (str): Email body
        excel_file (BytesIO): Optional Excel attachment
        access_token (str): Microsoft Graph access token
    
    Returns:
        tuple: (success: bool, message: str)
    """
    
    if not access_token:
        access_token = get_access_token()
        if not access_token:
            return False, "❌ Failed to get access token"
    
    # Prepare email message
    message = {
        "subject": subject,
        "body": {
            "contentType": "text",
            "content": body
        },
        "toRecipients": [
            {
                "emailAddress": {
                    "address": recipient_email
                }
            }
        ]
    }
    
    # Add attachment if provided
    if excel_file:
        excel_file.seek(0)
        excel_data = excel_file.read()
        excel_base64 = base64.b64encode(excel_data).decode('utf-8')
        
        message["attachments"] = [
            {
                "@odata.type": "#microsoft.graph.fileAttachment",
                "name": "student_data.xlsx",
                "contentBytes": excel_base64
            }
        ]
    
    # Send email via Microsoft Graph API
    headers = {
        'Authorization': f'Bearer {access_token}',
        'Content-Type': 'application/json'
    }
    
    url = "https://graph.microsoft.com/v1.0/me/sendMail"
    
    try:
        print("📧 Sending email via Microsoft Graph...")
        response = requests.post(url, json={"message": message}, headers=headers)
        
        if response.status_code == 202:
            print("✅ Email queued successfully!")
            return True, f"✅ Email sent successfully to {recipient_email}!"
        else:
            error_msg = response.json().get('error', {}).get('message', 'Unknown error')
            print(f"❌ Failed: {error_msg}")
            return False, f"❌ Failed to send email: {error_msg}"
            
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False, f"❌ Error sending email: {str(e)}"

def test_graph_api():
    """Test Microsoft Graph API connection"""
    print("=" * 60)
    print("Testing Microsoft Graph API Email")
    print("=" * 60)
    
    token = get_access_token()
    
    if token:
        print("\n✅ Successfully authenticated with Microsoft Graph!")
        print("You can now send emails using Graph API")
        return True
    else:
        print("\n❌ Failed to authenticate")
        return False

if __name__ == "__main__":
    test_graph_api()
