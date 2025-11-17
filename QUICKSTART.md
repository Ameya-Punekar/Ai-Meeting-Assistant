# 🚀 Quick Start Guide - Meeting Minutes AI

## Prerequisites
- Python >=3.10 <3.14
- Gmail API credentials configured
- Gemini API key

## Setup Steps

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure Environment Variables
Create a `.env` file in the root directory:
```env
GEMINI_API_KEY=your_gemini_api_key_here
```

### 3. Launch the Streamlit App
```bash
streamlit run app.py
```

The app will open automatically in your browser at `http://localhost:8501`

## How to Use

### Step 1: Upload Audio 📤
1. Navigate to the **Upload** tab
2. Click the file uploader
3. Select your meeting audio file (WAV, MP3, M4A, FLAC)
4. Click **Start Processing**

### Step 2: View Documentation 📄
1. Go to the **Documentation** tab
2. Review the AI-generated meeting minutes
3. Expand to see the full transcription
4. Download the documentation as a Markdown file

### Step 3: Review Email Draft ✉️
1. Navigate to the **Email Draft** tab
2. Review the HTML-formatted email
3. Edit the content if needed
4. Preview the final email

### Step 4: Send Email 📧
1. Go to the **Send Email** tab
2. Enter the recipient's email address
3. Review the sender email (punekarameya17@gmail.com)
4. Click **Send Email Now**

## Features

✅ **Real-time Progress Tracking** - Watch the AI process your meeting in real-time

✅ **Editable Email Drafts** - Customize the email before sending

✅ **Custom Recipients** - Send to any email address

✅ **Professional Formatting** - Beautiful HTML email templates

✅ **Download Documentation** - Save meeting minutes locally

✅ **Audio Preview** - Listen to uploaded audio before processing

## Troubleshooting

### Gmail Authentication Issues
- Ensure `credentials.json` is in `src/meeting_minutes/crews/gmailcrew/tools/`
- Check that `token.json` has been generated
- Verify Gmail API is enabled in Google Cloud Console

### Audio Processing Errors
- Check audio file format (supported: WAV, MP3, M4A, FLAC)
- Ensure file size is under 200MB
- Verify Gemini API key is valid

### Email Sending Failures
- Confirm Gmail API credentials are valid
- Check internet connection
- Verify recipient email address format

## Tips for Best Results

🎯 **Audio Quality**: Use clear, high-quality audio recordings for better transcription

🎯 **File Size**: Larger files take longer to process; consider splitting very long meetings

🎯 **Email Customization**: Always review and edit the email draft before sending

🎯 **Testing**: Test with a short audio clip first to verify setup

## Need Help?

- Check the main README.md for detailed documentation
- Review the CrewAI documentation: https://docs.crewai.com
- Verify all environment variables are set correctly
