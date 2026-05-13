# Agentic AI Office Assistant

A powerful Streamlit-based application that analyzes emails, extracts structured data, generates professional replies, and sends emails with Excel attachments.

## Features

✅ **Email Analysis** - Parse emails to extract structured student data  
✅ **Excel Generation** - Automatically generate Excel reports with formatting  
✅ **AI Reply Generation** - Generate professional email responses  
✅ **Reply Editing** - Edit and improve replies with AI suggestions  
✅ **Email Sending** - Send emails with Excel attachments (SMTP/Gmail support)  
✅ **Session State Management** - Maintain workflow state across interactions  

## Project Structure

```
office_ai_agent/
├── app.py                 # Main Streamlit application
├── agents/               # AI agents for different tasks
│   ├── analyzer_agent.py
│   ├── planner_agent.py
│   ├── excel_agent.py
│   ├── validation_agent.py
│   └── communication_agent.py
├── workflows/            # Workflow orchestration
│   └── workflow.py
├── outputs/             # Generated files
├── templates/           # Email templates
├── utils/              # Utility functions
│   ├── email_utils.py
│   └── excel_utils.py
├── requirements.txt     # Python dependencies
└── .env                # Environment variables
```

## Installation

### 1. Clone or Navigate to the Project

```bash
cd c:/Users/padala.navika/Desktop/ResponseAi/office_ai_agent
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

Or install manually:

```bash
pip install streamlit pandas openpyxl python-dotenv
```

## Configuration

### 1. Setup Environment Variables (.env)

Update the `.env` file with your SMTP/Gmail credentials:

```env
OPENAI_API_KEY=your_openai_api_key_here
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
EMAIL_USER=your_email@gmail.com
EMAIL_PASSWORD=your_app_password
```

### 2. For Gmail Users

1. Enable 2-factor authentication
2. Generate an [App Password](https://myaccount.google.com/apppasswords)
3. Use the app password in the `EMAIL_PASSWORD` field

## Running the Application

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

## Usage Workflow

### Step 1: Analyze Email
- Paste your email content in the text area
- Click "📧 Analyze Email" button
- The system extracts structured data (e.g., student information)
- An Excel file is generated automatically

### Step 2: Generate Reply
- Click "🤖 Generate Professional Reply" button
- A professional response is auto-generated based on the email

### Step 3: Edit & Improve
- Edit the reply text directly in the text area
- Use AI improvement options:
  - Make it more formal
  - Make it shorter
  - Add apology tone
  - Make it friendlier
- Download the Excel report if needed

### Step 4: Send Email
- Enter recipient email address
- Confirm email subject
- Review the email content
- Click "✅ Yes, Send" to send the email with Excel attachment

## Features in Detail

### Email Analysis
- Extracts structured data using regex patterns
- Supports student data format with ID, Name, Class, Subject, Marks, Grade
- Calculates average marks automatically
- Generates Excel file in memory for download

### AI Reply Generation
- Generates professional email responses
- Customizable tone options (formal, short, apologetic, friendly)
- Editable text area for manual adjustments

### Email Sending
- SMTP/Gmail integration
- Supports Excel file attachments
- Confirmation dialog before sending
- Error handling and validation

## Requirements

- Python 3.10+
- Streamlit
- Pandas
- OpenPyXL
- python-dotenv

## Troubleshooting

### Email Sending Issues
- **Error**: "Email credentials not configured"
  - Solution: Update .env file with correct SMTP credentials

- **Error**: "Connection refused"
  - Solution: Ensure SMTP_SERVER and SMTP_PORT are correct
  - For Gmail: Use `smtp.gmail.com` and port `587`

### Excel Generation Issues
- **Error**: "No module named openpyxl"
  - Solution: Run `pip install openpyxl`

### Streamlit Issues
- **Error**: "ModuleNotFoundError"
  - Solution: Run `pip install -r requirements.txt`

## Future Enhancements

- 🤖 OpenAI API integration for advanced text generation
- 📊 Multi-sheet Excel templates
- 🔐 Enhanced security and authentication
- 📧 Outlook integration
- 📝 PDF email extraction
- 🎯 OCR for image-based emails
- 📈 Advanced reporting and analytics

## License

MIT License

## Support

For issues or questions, please create an issue in the repository.
