# 🚀 Complete Setup Guide - Meeting Minutes AI

This guide will walk you through **every step** needed to set up the Meeting Minutes AI application from scratch. Follow these instructions carefully.

---

## 📋 Table of Contents

1. [Prerequisites](#prerequisites)
2. [Step 1: Clone the Repository](#step-1-clone-the-repository)
3. [Step 2: Install Python Dependencies](#step-2-install-python-dependencies)
4. [Step 3: Get Gemini API Key](#step-3-get-gemini-api-key)
5. [Step 4: Set Up Gmail API](#step-4-set-up-gmail-api)
6. [Step 5: Configure Environment Variables](#step-5-configure-environment-variables)
7. [Step 6: Test the Setup](#step-6-test-the-setup)
8. [Step 7: Run the Application](#step-7-run-the-application)
9. [Troubleshooting](#troubleshooting)

---

## Prerequisites

Before you begin, ensure you have:

- ✅ **Python 3.10 to 3.13** installed ([Download Python](https://www.python.org/downloads/))
- ✅ **Git** installed ([Download Git](https://git-scm.com/downloads))
- ✅ **Google Account** (for Gemini AI and Gmail API)
- ✅ **Internet connection**
- ✅ **Text editor** (VS Code, Notepad++, etc.)

**Check your Python version:**
```bash
python --version
```

---

## Step 1: Clone the Repository

### 1.1 Open Terminal/Command Prompt

**Windows:** Press `Win + R`, type `cmd`, press Enter  
**Mac/Linux:** Open Terminal from Applications

### 1.2 Navigate to Your Projects Folder

```bash
cd C:\Users\YourName\Documents
# Or on Mac/Linux:
# cd ~/Documents
```

### 1.3 Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/meeting-minutes-ai.git
cd meeting-minutes-ai
```

---

## Step 2: Install Python Dependencies

### 2.1 Create a Virtual Environment (Recommended)

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` in your terminal prompt.

### 2.2 Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- Streamlit (web interface)
- CrewAI (AI agents)
- Google Generative AI (Gemini)
- pydub (audio processing)
- And 200+ other dependencies

**⏱️ This may take 5-10 minutes depending on your internet speed.**

---

## Step 3: Get Gemini API Key

### 3.1 Go to Google AI Studio

1. Open your browser
2. Go to: **https://aistudio.google.com/app/apikey**
3. Sign in with your Google account

### 3.2 Create API Key

1. Click **"Create API Key"**
2. Select **"Create API key in new project"**
3. Click **"Create"**
4. **Copy the API key** (you'll need this in Step 5)

**⚠️ IMPORTANT:** Save this key somewhere safe. You won't be able to see it again!

### 3.3 Verify the API Key Format

Your API key should look something like:
```
AIzaSyB1234567890abcdefghijklmnopqrstuvwxyz
```

---

## Step 4: Set Up Gmail API

This is the most detailed part. Follow carefully!

### 4.1 Create a Google Cloud Project

1. Go to: **https://console.cloud.google.com/**
2. Sign in with your Google account
3. Click **"Select a project"** at the top
4. Click **"New Project"**
5. Enter project name: `meeting-minutes-ai`
6. Click **"Create"**
7. Wait for the project to be created (notification will appear)

### 4.2 Enable Gmail API

1. In the search bar at the top, type: **"Gmail API"**
2. Click on **"Gmail API"** from the results
3. Click the **"Enable"** button
4. Wait for it to enable (takes a few seconds)

### 4.3 Configure OAuth Consent Screen

1. In the left sidebar, click **"OAuth consent screen"**
2. Select **"External"**
3. Click **"Create"**

**Fill in the form:**

| Field | What to Enter |
|-------|---------------|
| **App name** | Meeting Minutes AI |
| **User support email** | Your email address |
| **Developer contact** | Your email address |

4. Click **"Save and Continue"**
5. On "Scopes" page, click **"Add or Remove Scopes"**
6. Search for: **`gmail.send`**
7. Check the box next to `https://www.googleapis.com/auth/gmail.send`
8. Click **"Update"**
9. Click **"Save and Continue"**
10. On "Test users" page, click **"Add Users"**
11. Add **your email address** (the one that will send emails)
12. Click **"Save and Continue"**
13. Review and click **"Back to Dashboard"**

### 4.4 Create OAuth Credentials

1. In the left sidebar, click **"Credentials"**
2. Click **"+ Create Credentials"** at the top
3. Select **"OAuth client ID"**
4. For Application type, select **"Desktop app"**
5. Name it: `meeting-minutes-desktop`
6. Click **"Create"**
7. A popup will show your credentials
8. Click **"Download JSON"**
9. Save the file (it will be named something like `client_secret_123456.json`)

### 4.5 Rename and Move Credentials File

1. Rename the downloaded file to: **`credentials.json`**
2. Move it to this location in your project:
   ```
   meeting-minutes-ai/
   └── src/
       └── meeting_minutes/
           └── crews/
               └── gmailcrew/
                   └── tools/
                       └── credentials.json  ← Put it here
   ```

**⚠️ CRITICAL:** The `credentials.json` file must be in the exact location shown above!

---

## Step 5: Configure Environment Variables

### 5.1 Create .env File

1. In the project root folder, find the file named **`.env.example`**
2. Make a copy of it and name it **`.env`**

**Windows (using Command Prompt):**
```bash
copy .env.example .env
```

**Mac/Linux:**
```bash
cp .env.example .env
```

### 5.2 Edit the .env File

Open **`.env`** in a text editor and fill in your information:

```env
# ==========================================
# Meeting Minutes AI - Environment Variables
# ==========================================

# Gemini AI API Key (Required)
GEMINI_API_KEY=AIzaSyB1234567890abcdefghijklmnopqrstuvwxyz

# Gmail Configuration (Required)
GMAIL_SENDER_EMAIL=your-email@gmail.com

# Default recipient (Optional - can be changed in UI)
GMAIL_RECIPIENT_EMAIL=recipient@gmail.com
```

**Replace:**
- `AIzaSyB1234567890abcdefghijklmnopqrstuvwxyz` → Your actual Gemini API key
- `your-email@gmail.com` → The email address that will send the emails
- `recipient@gmail.com` → Default recipient (you can change this in the UI)

### 5.3 Save the File

**Important:** Make sure there are no quotes around the values and no extra spaces!

---

## Step 6: Test the Setup

### 6.1 Run the Setup Check Script

```bash
python check_setup.py
```

This will verify:
- ✅ Python version is correct
- ✅ All packages are installed
- ✅ .env file exists
- ✅ credentials.json exists
- ✅ Directory structure is correct

**Expected output:**
```
======================================================================
Meeting Minutes AI - Startup Check
======================================================================

✓ Checking Python version...
  ✅ Python 3.10.X (OK)

✓ Checking required packages...
  ✅ streamlit
  ✅ python-dotenv
  ✅ google-generativeai
  ✅ pydub
  ✅ crewai

✓ Checking environment configuration...
  ✅ .env file found
  ✅ GEMINI_API_KEY configured

✓ Checking Gmail API credentials...
  ✅ credentials.json found
  ⚠️  token.json not found (will be created on first Gmail use)

✓ Checking directory structure...
  ✅ src/meeting_minutes/crews/meeting_minutes_crew
  ✅ src/meeting_minutes/crews/gmailcrew
  ✅ .streamlit

======================================================================
✅ All checks passed! You can now run:
  streamlit run app.py
======================================================================
```

### 6.2 If You See Errors

**Missing packages:**
```bash
pip install -r requirements.txt
```

**Missing .env file:**
```bash
copy .env.example .env  # Windows
# or
cp .env.example .env    # Mac/Linux
```

**Missing credentials.json:**
- Go back to [Step 4.5](#45-rename-and-move-credentials-file)

---

## Step 7: Run the Application

### 7.1 Start the Streamlit App

**Option 1: Use the batch file (Windows):**
```bash
run_app.bat
```

**Option 2: Use the command:**
```bash
streamlit run app.py
```

### 7.2 The App Opens in Your Browser

After a few seconds, your default browser will open to:
```
http://localhost:8501
```

You should see the **Meeting Minutes AI** interface!

### 7.3 First-Time Gmail Authorization

**The first time you send an email**, a browser window will open asking you to:

1. **Sign in** to your Google account
2. **Grant permissions** for the app to send emails
3. Click **"Continue"** on any warnings (since it's your own app)
4. **Authorize** the application

A **`token.json`** file will be created automatically. You won't need to do this again!

---

## 🎉 You're Done!

You can now:

1. **Upload audio files** (WAV, MP3, M4A, FLAC)
2. **Process meetings** with AI
3. **Review documentation**
4. **Send professional emails**

---

## Troubleshooting

### Issue: "No module named 'dotenv'"

**Solution:**
```bash
pip install python-dotenv
```

### Issue: "credentials.json not found"

**Solution:**
1. Check the file is in the correct location: `src/meeting_minutes/crews/gmailcrew/tools/credentials.json`
2. Make sure it's named exactly `credentials.json` (not `credentials.json.txt`)

### Issue: "Invalid API key" (Gemini)

**Solution:**
1. Go to https://aistudio.google.com/app/apikey
2. Verify your API key is correct
3. Check there are no extra spaces in your `.env` file
4. Make sure the format is: `GEMINI_API_KEY=your_key_here` (no quotes)

### Issue: Gmail authorization fails

**Solution:**
1. Make sure you added your email as a "Test user" in Step 4.3
2. Try deleting `token.json` and authorizing again
3. Check the Gmail API is enabled in Google Cloud Console

### Issue: "Port 8501 is already in use"

**Solution:**
```bash
# Kill the existing process
# Windows:
netstat -ano | findstr :8501
taskkill /PID <PID_NUMBER> /F

# Mac/Linux:
lsof -ti:8501 | xargs kill
```

### Issue: Audio processing is very slow

**Solution:**
- This is normal! Large audio files take time
- A 30-minute meeting takes about 35 minutes to process
- Use shorter audio clips for testing

### Issue: Email not being sent

**Solution:**
1. Check your internet connection
2. Verify Gmail API is enabled
3. Make sure the sender email in `.env` matches the Google account you authorized
4. Check the Streamlit console for error messages

---

## 🔒 Security Reminders

**Never commit these files to GitHub:**
- ❌ `.env` (contains API keys)
- ❌ `credentials.json` (Gmail OAuth credentials)
- ❌ `token.json` (Gmail access token)

These are already in `.gitignore`, but double-check!

---

## 📚 Next Steps

- Read **[QUICKSTART.md](QUICKSTART.md)** for usage instructions
- Check **[DOCUMENTATION_INDEX.md](DOCUMENTATION_INDEX.md)** for all guides
- See **[DEMO_SCRIPT.md](DEMO_SCRIPT.md)** to learn how to demo the app

---

## 💡 Tips

1. **Test with short audio files first** (2-3 minutes) to verify everything works
2. **Keep your API keys safe** - never share them publicly
3. **Use the check_setup.py script** whenever something seems wrong
4. **Check the Streamlit console** (terminal window) for detailed error messages

---

## ✅ Quick Checklist

Before running the app, verify:

- [ ] Python 3.10-3.13 installed
- [ ] All dependencies installed (`pip install -r requirements.txt`)
- [ ] Gemini API key obtained and added to `.env`
- [ ] Google Cloud project created
- [ ] Gmail API enabled
- [ ] OAuth consent screen configured
- [ ] `credentials.json` downloaded and placed in correct location
- [ ] `.env` file created and filled out
- [ ] `check_setup.py` runs without errors

---

**Need more help?** Check [TROUBLESHOOTING.md](TROUBLESHOOTING.md) for detailed solutions!
