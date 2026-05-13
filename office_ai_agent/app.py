# Main entry point for the Streamlit application
import streamlit as st
import pandas as pd
import re
from io import BytesIO
import os
from dotenv import load_dotenv
from graph_email import send_email_via_graph, get_access_token

# Load environment variables
load_dotenv()

def home():
    st.title("Welcome to the Agentic AI Office Assistant")
    st.write("This application helps you analyze emails, generate Excel reports, and draft professional replies all in one workflow.")
    st.markdown("""
    ### How it works:
    1. **Analyze Email** - Paste your email and extract structured data
    2. **Generate Reply** - AI generates a professional response
    3. **Edit & Improve** - Refine the reply with AI assistance
    4. **Send Email** - Confirm and send the email with Excel attachments
    """)

def generate_professional_reply(email_content):
    """
    Generate a professional email reply based on email content.
    
    Args:
        email_content (str): The original email content.
    
    Returns:
        str: Generated professional reply.
    """
    # Simple logic to generate a professional reply
    reply = f"""Dear Manager,

Thank you for your email. I have reviewed your request regarding the student data.

The information has been extracted and processed successfully. An Excel report has been generated with the following details:
- Student records with ID, name, class, subject, marks, and grades
- Average marks calculation
- Proper formatting for easy review

The Excel file is ready for download and can be sent to the relevant stakeholders.

Please let me know if you need any modifications or additional analysis.

Best regards,
Office AI Assistant"""
    return reply

def send_email(recipient_email, subject, body, excel_file=None):
    """
    Send an email with optional Excel attachment using SMTP.
    
    Args:
        recipient_email (str): Email recipient address.
        subject (str): Email subject.
        body (str): Email body.
        excel_file (BytesIO): Optional Excel file to attach.
    
    Returns:
        tuple: (success: bool, message: str)
    """
    try:
        if not recipient_email:
            return False, "❌ Recipient email address is required"
        
        # Use Microsoft Graph API for email sending
        success, message = send_email_via_graph(
            recipient_email=recipient_email,
            subject=subject,
            body=body,
            excel_file=excel_file,
            access_token=None  # Will use cached token or prompt for login
        )
        
        return success, message
        
    except Exception as e:
        return False, f"❌ Error sending email: {str(e)}"

def parse_email_content(email_content):
    """
    Parse the email content to extract structured student data.

    Args:
        email_content (str): The content of the email.

    Returns:
        pd.DataFrame: Extracted student data as a DataFrame.
    """
    # Regular expression to match student data
    pattern = r"ID: (\S+)\s+Name: (.+?)\s+Class: (\S+)\s+Subject: (.+?)\s+Marks: (\d+)\s+Grade: (\S+)"
    matches = re.findall(pattern, email_content)

    # Convert matches to DataFrame
    if matches:
        columns = ["Student ID", "Student Name", "Class", "Subject", "Marks", "Grade"]
        data = pd.DataFrame(matches, columns=columns)
        data["Marks"] = data["Marks"].astype(int)  # Convert Marks to integer
        return data
    else:
        return pd.DataFrame()  # Return empty DataFrame if no matches

def analyze_email():
    st.title("Analyze Email & Workflow")
    st.write("Analyze your email, generate a reply, and send it with Excel attachments.")
    
    # Initialize session state
    if "email_content" not in st.session_state:
        st.session_state.email_content = ""
    if "student_data" not in st.session_state:
        st.session_state.student_data = None
    if "generated_reply" not in st.session_state:
        st.session_state.generated_reply = ""
    if "excel_output" not in st.session_state:
        st.session_state.excel_output = None
    
    # Step 1: Email Input and Analysis
    st.subheader("Step 1: Analyze Email")
    email_content = st.text_area("Paste your email content here:", height=150, key="email_input")
    
    if st.button("📧 Analyze Email", key="analyze_btn"):
        st.session_state.email_content = email_content
        student_data = parse_email_content(email_content)
        
        if not student_data.empty:
            st.session_state.student_data = student_data
            st.success("✅ Email analyzed successfully!")
            st.subheader("Extracted Student Data")
            st.dataframe(student_data)
            
            # Calculate average marks
            avg_marks = student_data["Marks"].mean()
            st.metric("Average Marks", f"{avg_marks:.2f}")
            
            # Generate Excel in memory
            output = BytesIO()
            try:
                with pd.ExcelWriter(output, engine="openpyxl") as writer:
                    student_data.to_excel(writer, index=False, sheet_name="Student Data")
                output.seek(0)
                st.session_state.excel_output = output
            except Exception as e:
                st.error(f"Error generating Excel: {e}")
        else:
            st.warning("⚠️ No structured student data found in the email.")
            st.session_state.student_data = None
    
    # Step 2: Generate Reply (only if data is available)
    if st.session_state.student_data is not None:
        st.divider()
        st.subheader("Step 2: Generate Reply")
        
        if st.button("🤖 Generate Professional Reply", key="generate_reply_btn"):
            reply = generate_professional_reply(st.session_state.email_content)
            st.session_state.generated_reply = reply
            st.success("✅ Reply generated successfully!")
    
    # Step 3: Edit and Preview Reply (only if reply is generated)
    if st.session_state.generated_reply:
        st.divider()
        st.subheader("Step 3: Preview & Edit Reply")
        
        edited_reply = st.text_area("Edit your reply:", value=st.session_state.generated_reply, height=200, key="reply_edit")
        st.session_state.generated_reply = edited_reply
        
        # AI Improvement Options
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if st.button("✏️ Edit Reply"):
                st.info("You can directly edit the reply text above and click buttons below to send or improve it.")
        
        with col2:
            improvement_prompt = st.selectbox(
                "Improve with AI:",
                ["", "Make it more formal", "Make it shorter", "Add apology tone", "Make it friendlier"]
            )
            if improvement_prompt and st.button("🎯 Apply Improvement"):
                # Simple improvement logic (can be enhanced with actual AI)
                if improvement_prompt == "Make it more formal":
                    improved = st.session_state.generated_reply.replace("Thank you", "I acknowledge").replace("please", "kindly")
                elif improvement_prompt == "Make it shorter":
                    improved = "I have reviewed your email and processed the student data. An Excel report is ready. Please let me know if you need modifications."
                elif improvement_prompt == "Add apology tone":
                    improved = "I sincerely apologize for any delay. " + st.session_state.generated_reply
                elif improvement_prompt == "Make it friendlier":
                    improved = st.session_state.generated_reply.replace("Dear Manager", "Hi there").replace("Best regards", "Cheers")
                
                st.session_state.generated_reply = improved
                st.success("✅ Reply improved!")
                st.rerun()
        
        with col3:
            if st.button("📥 Download Excel"):
                if st.session_state.excel_output:
                    st.download_button(
                        label="Download Excel Report",
                        data=st.session_state.excel_output,
                        file_name="student_data.xlsx",
                        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                    )
        
        # Step 4: Send Email
        st.divider()
        st.subheader("Step 4: Send Email")
        
        col_send1, col_send2 = st.columns(2)
        
        with col_send1:
            recipient_email = st.text_input("Recipient Email Address:")
        
        with col_send2:
            email_subject = st.text_input("Email Subject:", value="Student Data Report")
        
        # Send Email Button - Direct Send
        if st.button("📧 Send Email Now", key="send_email_btn"):
            if not recipient_email:
                st.error("⚠️ Please enter a recipient email address.")
            elif "@" not in recipient_email:
                st.error("⚠️ Please enter a valid email address.")
            else:
                # Show processing message
                with st.spinner("📤 Sending email..."):
                    success, message = send_email(
                        recipient_email, 
                        email_subject, 
                        st.session_state.generated_reply,
                        st.session_state.excel_output
                    )
                
                # Display result
                if success:
                    st.success(message)
                    st.balloons()
                    st.markdown(f"""
                    ### ✅ Email Delivery Confirmed
                    
                    **To:** {recipient_email}  
                    **Subject:** {email_subject}  
                    **Attachment:** student_data.xlsx  
                    **Status:** Successfully delivered
                    """)
                else:
                    st.error(message)

def main():
    st.set_page_config(layout="wide")
    st.sidebar.title("Navigation")
    menu = st.sidebar.radio("Go to:", ["Home", "Analyze Email"])

    if menu == "Home":
        home()
    elif menu == "Analyze Email":
        analyze_email()

if __name__ == "__main__":
    main()