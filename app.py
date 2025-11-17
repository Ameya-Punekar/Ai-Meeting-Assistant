import streamlit as st
import os
import sys
from pathlib import Path
import tempfile
from dotenv import load_dotenv
from google import genai
from pydub import AudioSegment
from pydub.utils import make_chunks

# Add the current directory to the Python path to enable imports
current_dir = Path(__file__).parent
sys.path.insert(0, str(current_dir))

from src.meeting_minutes.crews.meeting_minutes_crew.meeting_minutes_crew import MeetingDocumentationCrew
from src.meeting_minutes.crews.gmailcrew.gmailcrew import EmailDraftingCrew
from src.meeting_minutes.crews.gmailcrew.tools.gmail_utility import establish_gmail_api_connection, dispatch_email_via_gmail_api, construct_email_message_object

# Load environment variables
load_dotenv()

# Configure page
st.set_page_config(
    page_title="Meeting Minutes AI",
    page_icon="📝",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better aesthetics
st.markdown("""
    <style>
    .main {
        padding: 2rem;
    }
    .stButton>button {
        width: 100%;
        border-radius: 10px;
        height: 3em;
        font-weight: bold;
    }
    .upload-section {
        padding: 2rem;
        border-radius: 10px;
        border: 2px dashed #4CAF50;
        text-align: center;
        margin: 1rem 0;
    }
    .success-box {
        padding: 1rem;
        border-radius: 10px;
        background-color: #d4edda;
        border: 1px solid #c3e6cb;
        color: #155724;
        margin: 1rem 0;
    }
    .info-box {
        padding: 1rem;
        border-radius: 10px;
        background-color: #d1ecf1;
        border: 1px solid #bee5eb;
        color: #0c5460;
        margin: 1rem 0;
    }
    .warning-box {
        padding: 1rem;
        border-radius: 10px;
        background-color: #fff3cd;
        border: 1px solid #ffeaa7;
        color: #856404;
        margin: 1rem 0;
    }
    h1 {
        color: #2c3e50;
        text-align: center;
        padding-bottom: 1rem;
    }
    h2 {
        color: #34495e;
        border-bottom: 2px solid #3498db;
        padding-bottom: 0.5rem;
    }
    h3 {
        color: #7f8c8d;
    }
    .stProgress > div > div > div > div {
        background-color: #4CAF50;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'transcription' not in st.session_state:
    st.session_state.transcription = ""
if 'meeting_documentation' not in st.session_state:
    st.session_state.meeting_documentation = ""
if 'email_draft' not in st.session_state:
    st.session_state.email_draft = ""
if 'processing_complete' not in st.session_state:
    st.session_state.processing_complete = False
if 'audio_processed' not in st.session_state:
    st.session_state.audio_processed = False


def transcribe_audio(audio_file_path):
    """Transcribe audio file using Gemini AI"""
    gemini_api_client = genai.Client()
    
    # Load the audio file
    loaded_audio_segment = AudioSegment.from_file(audio_file_path)
    
    # Define chunk length in milliseconds (e.g., 1 minute = 60,000 ms)
    audio_chunk_duration_milliseconds = 60000
    audio_chunks_list = make_chunks(loaded_audio_segment, audio_chunk_duration_milliseconds)

    # Transcribe each chunk
    complete_transcription_text = ""
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    temp_files_to_cleanup = []
    
    for chunk_index, audio_chunk in enumerate(audio_chunks_list):
        progress = (chunk_index + 1) / len(audio_chunks_list)
        progress_bar.progress(progress)
        status_text.text(f"Transcribing chunk {chunk_index + 1} of {len(audio_chunks_list)}...")
        
        # Create temp file with delete=False to manage cleanup manually
        temp_chunk = tempfile.NamedTemporaryFile(suffix=".wav", delete=False)
        temp_chunk_path = temp_chunk.name
        temp_chunk.close()  # Close the file handle immediately
        
        try:
            # Export audio chunk to temp file
            audio_chunk.export(temp_chunk_path, format="wav")
            temp_files_to_cleanup.append(temp_chunk_path)
            
            # Upload chunk to Gemini
            uploaded_audio_file = gemini_api_client.files.upload(file=temp_chunk_path)
            
            # Generate transcript for this chunk
            transcription_generation_prompt = 'Generate a detailed transcript of the speech in this audio file.'
            gemini_transcription_response = gemini_api_client.models.generate_content(
                model='gemini-2.5-flash-lite',
                contents=[transcription_generation_prompt, uploaded_audio_file]
            )
            
            complete_transcription_text += gemini_transcription_response.text + " "
        except Exception as e:
            st.error(f"Error processing chunk {chunk_index + 1}: {str(e)}")
    
    # Clean up temp files after all processing is complete
    for temp_file in temp_files_to_cleanup:
        try:
            if os.path.exists(temp_file):
                os.unlink(temp_file)
        except Exception as e:
            # If file is still locked, just ignore - Windows will clean up temp files eventually
            pass
    
    progress_bar.progress(1.0)
    status_text.text("Transcription complete! ✅")
    
    return complete_transcription_text


def generate_meeting_documentation(transcription):
    """Generate meeting documentation using CrewAI"""
    meeting_documentation_crew_instance = MeetingDocumentationCrew()
    
    transcription_data_inputs = {
        "transcript": transcription
    }
    
    with st.spinner("AI agents are analyzing the meeting and generating documentation..."):
        generated_documentation_output = meeting_documentation_crew_instance.crew().kickoff(inputs=transcription_data_inputs)
    
    return str(generated_documentation_output)


def create_email_draft(meeting_documentation):
    """Create a formatted email draft with proper HTML conversion"""
    import re
    
    # Convert markdown-style content to HTML
    content = str(meeting_documentation)
    
    # Convert headers
    content = re.sub(r'^# (.*?)$', r'<h1>\1</h1>', content, flags=re.MULTILINE)
    content = re.sub(r'^## (.*?)$', r'<h2>\1</h2>', content, flags=re.MULTILINE)
    content = re.sub(r'^### (.*?)$', r'<h3>\1</h3>', content, flags=re.MULTILINE)
    
    # Convert bold
    content = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', content)
    
    # Convert italic
    content = re.sub(r'\*(.*?)\*', r'<em>\1</em>', content)
    
    # Convert bullet points
    content = re.sub(r'^\* (.*?)$', r'<li>\1</li>', content, flags=re.MULTILINE)
    
    # Wrap consecutive <li> items in <ul>
    content = re.sub(r'(<li>.*?</li>\n?)+', r'<ul>\g<0></ul>', content, flags=re.DOTALL)
    
    # Convert horizontal rules
    content = re.sub(r'^---$', r'<hr>', content, flags=re.MULTILINE)
    
    # Convert line breaks to <br> and paragraphs
    content = re.sub(r'\n\n', '</p><p>', content)
    content = f'<p>{content}</p>'
    
    # Clean up extra paragraph tags around headers and lists
    content = re.sub(r'<p>(<h[1-3]>)', r'\1', content)
    content = re.sub(r'(</h[1-3]>)</p>', r'\1', content)
    content = re.sub(r'<p>(<ul>)', r'\1', content)
    content = re.sub(r'(</ul>)</p>', r'\1', content)
    content = re.sub(r'<p>(<hr>)</p>', r'\1', content)
    
    email_draft = f"""
<html>
<head>
    <style>
        body {{ 
            font-family: Arial, sans-serif; 
            line-height: 1.6; 
            color: #333; 
            max-width: 800px;
            margin: 0 auto;
        }}
        .header {{ 
            background-color: #4CAF50; 
            color: white; 
            padding: 20px; 
            text-align: center; 
            border-radius: 5px 5px 0 0;
        }}
        .content {{ 
            padding: 20px; 
            background-color: #ffffff;
        }}
        .content h1 {{
            color: #2c3e50;
            border-bottom: 2px solid #4CAF50;
            padding-bottom: 10px;
        }}
        .content h2 {{
            color: #34495e;
            margin-top: 20px;
        }}
        .content h3 {{
            color: #7f8c8d;
        }}
        .content ul {{
            margin: 10px 0;
            padding-left: 25px;
        }}
        .content li {{
            margin: 5px 0;
        }}
        .content hr {{
            border: none;
            border-top: 1px solid #ddd;
            margin: 20px 0;
        }}
        .footer {{ 
            background-color: #f1f1f1; 
            padding: 10px; 
            text-align: center; 
            font-size: 12px;
            color: #7f8c8d;
            border-radius: 0 0 5px 5px;
        }}
    </style>
</head>
<body>
    <div class="header">
        <h1>📝 Meeting Minutes</h1>
    </div>
    <div class="content">
        {content}
    </div>
    <div class="footer">
        <p>This email was automatically generated by Meeting Minutes AI</p>
        <p>Powered by CrewAI 🤖 | Gemini AI 🧠</p>
    </div>
</body>
</html>
"""
    return email_draft


def send_email(recipient_email, email_body):
    """Send email using Gmail API"""
    try:
        gmail_api_service = establish_gmail_api_connection()
        
        email_sender_address = os.getenv("GMAIL_SENDER_EMAIL", "your-email@gmail.com")
        email_subject_line = "Meeting Minutes"
        
        constructed_email_message = construct_email_message_object(
            email_sender_address, 
            recipient_email, 
            email_subject_line, 
            email_body
        )
        
        dispatch_operation_result = dispatch_email_via_gmail_api(
            gmail_api_service, 
            "me", 
            constructed_email_message
        )
        
        if dispatch_operation_result:
            return True, "Email sent successfully! ✅"
        else:
            return False, "Failed to send email - No result returned"
    except Exception as e:
        return False, f"An error occurred: {str(e)}"


# Main App UI
st.title("📝 Meeting Minutes AI")
st.markdown("### Automated Meeting Transcription, Analysis & Email Distribution")

# Sidebar
with st.sidebar:
    st.image("https://img.icons8.com/color/96/000000/meeting.png", width=100)
    st.markdown("## 🔧 Configuration")
    sender_email = os.getenv("GMAIL_SENDER_EMAIL", "your-email@gmail.com")
    st.info(f"**Sender Email:** {sender_email}")
    
    st.markdown("---")
    st.markdown("## 📊 Process Flow")
    st.markdown("""
    1. 🎤 Upload audio file
    2. 📝 AI transcribes audio
    3. 🤖 Agents analyze meeting
    4. ✉️ Review & send email
    """)
    
    st.markdown("---")
    st.markdown("## 💡 Tips")
    st.markdown("""
    - Supported formats: WAV, MP3, M4A, FLAC
    - Max file size: 200MB
    - Clear audio = better results
    """)

# Main content area
tab1, tab2, tab3, tab4 = st.tabs(["📤 Upload", "📄 Documentation", "✉️ Email Draft", "📧 Send Email"])

with tab1:
    st.markdown("## Upload Your Meeting Recording")
    
    uploaded_file = st.file_uploader(
        "Choose an audio file",
        type=['wav', 'mp3', 'm4a', 'flac'],
        help="Upload your meeting audio file for transcription and analysis"
    )
    
    if uploaded_file is not None:
        col1, col2 = st.columns(2)
        
        with col1:
            st.success(f"✅ File uploaded: **{uploaded_file.name}**")
            st.info(f"📦 File size: **{uploaded_file.size / (1024*1024):.2f} MB**")
        
        with col2:
            st.audio(uploaded_file, format=f'audio/{uploaded_file.name.split(".")[-1]}')
        
        st.markdown("---")
        
        if st.button("🚀 Start Processing", type="primary", use_container_width=True):
            # Save uploaded file temporarily
            with tempfile.NamedTemporaryFile(delete=False, suffix=f".{uploaded_file.name.split('.')[-1]}") as tmp_file:
                tmp_file.write(uploaded_file.getvalue())
                tmp_file_path = tmp_file.name
            
            try:
                # Step 1: Transcription
                st.markdown("### 🎤 Step 1: Audio Transcription")
                with st.expander("Transcription Progress", expanded=True):
                    transcription = transcribe_audio(tmp_file_path)
                    st.session_state.transcription = transcription
                    st.success("Transcription completed successfully!")
                
                # Step 2: Generate Documentation
                st.markdown("### 📊 Step 2: Meeting Analysis & Documentation")
                documentation = generate_meeting_documentation(transcription)
                st.session_state.meeting_documentation = documentation
                st.success("Meeting documentation generated successfully!")
                
                # Step 3: Create Email Draft
                st.markdown("### ✉️ Step 3: Email Draft Creation")
                email_draft = create_email_draft(documentation)
                st.session_state.email_draft = email_draft
                st.success("Email draft created successfully!")
                
                st.session_state.processing_complete = True
                st.session_state.audio_processed = True
                
                st.balloons()
                st.success("🎉 All processing complete! Navigate to the other tabs to review and send.")
                
            except Exception as e:
                st.error(f"❌ An error occurred: {str(e)}")
            
            finally:
                # Clean up temp file with better error handling
                try:
                    if os.path.exists(tmp_file_path):
                        os.unlink(tmp_file_path)
                except Exception as cleanup_error:
                    # If file is locked, Windows will clean it up later
                    pass
    else:
        st.markdown("""
        <div class="upload-section">
            <h3>👆 Click above to upload your meeting audio file</h3>
            <p>Supported formats: WAV, MP3, M4A, FLAC</p>
        </div>
        """, unsafe_allow_html=True)

with tab2:
    st.markdown("## 📄 Meeting Documentation")
    
    if st.session_state.audio_processed:
        if st.session_state.transcription:
            with st.expander("🎤 View Transcription", expanded=False):
                st.text_area(
                    "Audio Transcription",
                    st.session_state.transcription,
                    height=200,
                    disabled=True
                )
        
        if st.session_state.meeting_documentation:
            st.markdown("### 📋 Generated Documentation")
            st.markdown(st.session_state.meeting_documentation)
            
            # Download button
            st.download_button(
                label="📥 Download Documentation",
                data=st.session_state.meeting_documentation,
                file_name="meeting_minutes.md",
                mime="text/markdown"
            )
        else:
            st.info("Documentation will appear here after processing.")
    else:
        st.warning("⚠️ Please upload and process an audio file first in the 'Upload' tab.")

with tab3:
    st.markdown("## ✉️ Email Draft")
    
    if st.session_state.audio_processed and st.session_state.email_draft:
        st.markdown("### 📝 Review and Edit Your Email")
        
        # Editable email draft
        edited_email = st.text_area(
            "Email Content (HTML)",
            st.session_state.email_draft,
            height=400,
            help="You can edit the email content before sending"
        )
        
        # Update session state if edited
        if edited_email != st.session_state.email_draft:
            st.session_state.email_draft = edited_email
        
        st.markdown("---")
        
        # Email preview
        with st.expander("👁️ Preview Email", expanded=False):
            st.markdown(edited_email, unsafe_allow_html=True)
        
    else:
        st.warning("⚠️ Please upload and process an audio file first in the 'Upload' tab.")

with tab4:
    st.markdown("## 📧 Send Email")
    
    if st.session_state.audio_processed and st.session_state.email_draft:
        st.markdown("### 📮 Email Configuration")
        
        col1, col2 = st.columns(2)
        
        with col1:
            sender_email = os.getenv("GMAIL_SENDER_EMAIL", "your-email@gmail.com")
            st.info(f"**From:** {sender_email}")
        
        with col2:
            recipient_email = st.text_input(
                "Recipient Email Address",
                placeholder="Enter recipient's email",
                help="Enter the email address of the recipient"
            )
        
        st.markdown("---")
        
        if recipient_email:
            # Email validation
            import re
            email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
            
            if re.match(email_pattern, recipient_email):
                st.success(f"✅ Email will be sent to: **{recipient_email}**")
                
                col1, col2, col3 = st.columns([1, 2, 1])
                
                with col2:
                    if st.button("📨 Send Email Now", type="primary", use_container_width=True):
                        with st.spinner("Sending email..."):
                            success, message = send_email(recipient_email, st.session_state.email_draft)
                        
                        if success:
                            st.success(message)
                            st.balloons()
                        else:
                            st.error(message)
            else:
                st.error("❌ Please enter a valid email address")
        else:
            st.warning("⚠️ Please enter a recipient email address")
    else:
        st.warning("⚠️ Please upload and process an audio file first in the 'Upload' tab.")

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #7f8c8d; padding: 20px;'>
    <p>Powered by CrewAI 🤖 | Gemini AI 🧠 | Streamlit 🎈</p>
    <p>Meeting Minutes AI - Automating Your Meeting Documentation Workflow</p>
</div>
""", unsafe_allow_html=True)
