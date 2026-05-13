# Quick Start Guide - Email Sending Feature

## 🚀 Quick Start (30 seconds)

### Run the App
```bash
cd c:/Users/padala.navika/Desktop/ResponseAi
streamlit run office_ai_agent/app.py
```

### Send an Email (5 steps)

1. **Paste Email Content**
   - Go to "Analyze Email" tab
   - Paste the manager's email with student data

2. **Analyze**
   - Click "📧 Analyze Email"
   - See extracted student data
   - Excel is auto-generated

3. **Generate Reply**
   - Click "🤖 Generate Professional Reply"
   - Review the AI-generated response

4. **Enter Recipient**
   - Type recipient email address
   - Email subject is pre-filled

5. **Send**
   - Click "📧 Send Email Now"
   - Email sends directly with Excel attachment
   - See success confirmation!

---

## 📊 What Gets Sent

```
Email From: padala.navika@mphasis.com
Email To: [Your entered email]
Subject: Student Data Report
Body: AI-generated professional response
Attachment: student_data.xlsx (with all extracted data)
```

---

## ✅ Success Indicators

When email is sent successfully, you'll see:

✅ Green success message  
🎉 Balloons animation  
📋 Delivery confirmation showing:
   - Recipient email
   - Subject
   - Attachment name
   - Status: "Successfully delivered"

---

## ❌ If Email Fails

Check:
1. ✓ Email address is valid (has @)
2. ✓ .env file has correct credentials
3. ✓ Internet connection is working
4. ✓ Recipient email is correct

See **EMAIL_SETUP_GUIDE.md** for detailed troubleshooting

---

## 🧪 Test Configuration

Run to verify email setup:
```bash
python office_ai_agent/test_email_config.py
```

---

## 📝 Sample Email to Test

```
Subject: Convert Student Data into Excel Sheet

Hi,

Please prepare an Excel report for the following student data.

Student Data:

1. ID: S101
   Name: Rahul Sharma
   Class: 10A
   Subject: Mathematics
   Marks: 88
   Grade: A

2. ID: S102
   Name: Ananya Patil
   Class: 10A
   Subject: Science
   Marks: 91
   Grade: A+

3. ID: S103
   Name: Ibrahim Khan
   Class: 10B
   Subject: English
   Marks: 76
   Grade: B+

4. ID: S104
   Name: Sneha Iyer
   Class: 10B
   Subject: History
   Marks: 84
   Grade: A

5. ID: S105
   Name: Vikram Joshi
   Class: 10C
   Subject: Mathematics
   Marks: 69
   Grade: B

Thanks!
```

---

## 🔧 Troubleshooting Checklist

| Issue | Solution |
|-------|----------|
| Email not sending | Check .env credentials |
| Authentication error | Verify EMAIL_PASSWORD is app-specific password |
| No email received | Check spam folder, verify recipient |
| Connection error | Check internet, verify SMTP_SERVER |
| File not attached | Ensure Excel was generated first |

---

## 📚 Documentation

- **README.md** - Full project documentation
- **EMAIL_SETUP_GUIDE.md** - Email configuration & troubleshooting
- **IMPLEMENTATION_SUMMARY.md** - Technical details of implementation

---

## Key Files

```
office_ai_agent/
├── app.py                          # Main application
├── .env                            # Email credentials
├── test_email_config.py            # Configuration tester
└── requirements.txt                # Dependencies
```

---

**Status:** ✅ Ready to Use  
**Version:** 1.0  
**Last Updated:** May 11, 2026
