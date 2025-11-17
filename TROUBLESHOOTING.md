# 🔧 Troubleshooting Guide

## Common Issues and Solutions

### 1. Installation Issues

#### Problem: `pip install -r requirements.txt` fails
**Symptoms:**
- Error messages during installation
- Missing dependencies
- Version conflicts

**Solutions:**
```bash
# Update pip first
python -m pip install --upgrade pip

# Try installing in a virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt

# If specific package fails, install it separately
pip install streamlit
pip install crewai
pip install crewai-tools
```

---

### 2. Streamlit Launch Issues

#### Problem: `streamlit: command not found`
**Solution:**
```bash
# Make sure streamlit is installed
pip install streamlit

# Try using python -m
python -m streamlit run app.py

# Check if it's in your PATH
where streamlit  # Windows
```

#### Problem: Port 8501 already in use
**Solution:**
```bash
# Use a different port
streamlit run app.py --server.port 8502

# Find and kill the process using port 8501
netstat -ano | findstr :8501
taskkill /PID <process_id> /F
```

---

### 3. Audio Upload Issues

#### Problem: File upload fails or app crashes
**Symptoms:**
- Upload button doesn't work
- "File too large" error
- App freezes during upload

**Solutions:**

**File Size:**
```toml
# Edit .streamlit/config.toml
[server]
maxUploadSize = 200  # Increase if needed (in MB)
```

**Supported Formats:**
- Ensure file is: WAV, MP3, M4A, or FLAC
- Convert unsupported formats using:
```bash
# Using ffmpeg
ffmpeg -i input.mp4 -vn -ar 44100 -ac 2 -b:a 192k output.mp3
```

**Memory Issues:**
- Close other applications
- Try smaller audio files first
- Restart the Streamlit app

---

### 4. Transcription Errors

#### Problem: Gemini API errors
**Symptoms:**
```
Error: API key not valid
Error: Quota exceeded
Error: Model not found
```

**Solutions:**

**Invalid API Key:**
```bash
# Check .env file
GEMINI_API_KEY=your_actual_api_key_here

# Verify key at https://aistudio.google.com/app/apikey
# Make sure to restart Streamlit after changing .env
```

**Quota Exceeded:**
- Wait for quota reset
- Check usage at Google AI Studio
- Consider upgrading API plan

**Model Issues:**
```python
# In app.py, verify model name
model='gemini-2.5-flash-lite'  # Current
# Or try: 'gemini-1.5-flash'
```

#### Problem: Poor transcription quality
**Solutions:**
- Use higher quality audio files
- Reduce background noise
- Speak clearly and at moderate pace
- Try shorter audio segments first

---

### 5. CrewAI Processing Errors

#### Problem: Agents fail to execute
**Symptoms:**
```
Error: Failed to generate documentation
Error: Crew execution failed
```

**Solutions:**

**Check Agent Configuration:**
```bash
# Verify YAML files
src/meeting_minutes/crews/meeting_minutes_crew/config/agents.yaml
src/meeting_minutes/crews/meeting_minutes_crew/config/tasks.yaml
```

**Environment Variables:**
```bash
# Ensure all required API keys are set
GEMINI_API_KEY=your_key
# Add any LLM provider keys if needed
OPENAI_API_KEY=your_key  # If using OpenAI
```

**Dependencies:**
```bash
# Reinstall CrewAI
pip install --upgrade crewai crewai-tools
```

---

### 6. Gmail API Issues

#### Problem: Email sending fails
**Symptoms:**
```
Error: Failed to send email
Error: Invalid credentials
Error: Token expired
```

**Solutions:**

**Missing Credentials:**
```bash
# Ensure credentials.json exists
src/meeting_minutes/crews/gmailcrew/tools/credentials.json

# If missing, download from Google Cloud Console:
# 1. Go to https://console.cloud.google.com
# 2. Enable Gmail API
# 3. Create OAuth 2.0 credentials
# 4. Download and save as credentials.json
```

**Token Issues:**
```bash
# Delete old token
del src\meeting_minutes\crews\gmailcrew\tools\token.json

# Re-authenticate (will open browser)
# Run the app and try sending an email again
```

**API Not Enabled:**
1. Go to Google Cloud Console
2. Navigate to "APIs & Services" > "Library"
3. Search for "Gmail API"
4. Click "Enable"

**Scope Issues:**
```python
# If you get permission errors, you may need to:
# 1. Delete token.json
# 2. Update scopes in gmail_utility.py
# 3. Re-authenticate
```

---

### 7. Email Validation Issues

#### Problem: "Invalid email address" error
**Solutions:**
- Ensure email format: `user@domain.com`
- No spaces in email address
- Valid domain extension (.com, .org, etc.)
- Check for typos

---

### 8. UI Display Issues

#### Problem: Layout looks broken
**Solutions:**
```bash
# Clear Streamlit cache
streamlit cache clear

# Use different browser (Chrome recommended)

# Check browser console for errors (F12)

# Update Streamlit
pip install --upgrade streamlit
```

#### Problem: CSS not loading
**Solutions:**
- Hard refresh browser: Ctrl+F5 (Windows)
- Clear browser cache
- Check browser console for errors

---

### 9. Performance Issues

#### Problem: App is slow or unresponsive
**Solutions:**

**During Transcription:**
- Normal for large files (1 minute per minute of audio)
- Check internet connection
- Monitor Task Manager for resource usage

**General Slowness:**
```bash
# Restart the app
Ctrl+C  # Stop server
streamlit run app.py  # Restart

# Clear cache
streamlit cache clear

# Check system resources
# Close unnecessary applications
```

**Memory Issues:**
```python
# Process smaller audio files
# Split large files using pydub or ffmpeg
```

---

### 10. Session State Issues

#### Problem: Data lost between tabs or refreshes
**Symptoms:**
- Documentation disappears
- Email draft is empty
- Need to re-upload file

**Solutions:**
- Don't refresh the browser during processing
- Wait for processing to complete before switching tabs
- If data is lost, re-process the audio file

**Persistent Issue:**
```python
# This is expected behavior - session state clears on refresh
# To persist data, consider adding database storage
```

---

### 11. Import Errors

#### Problem: Module not found errors
**Symptoms:**
```
ModuleNotFoundError: No module named 'pydub'
ModuleNotFoundError: No module named 'google.genai'
```

**Solutions:**
```bash
# Install missing packages
pip install pydub
pip install google-generativeai

# Reinstall all requirements
pip install -r requirements.txt --force-reinstall

# Check Python version (requires 3.10-3.13)
python --version
```

---

### 12. Audio Processing Errors

#### Problem: pydub errors
**Symptoms:**
```
Error: FileNotFoundError: [WinError 2] The system cannot find the file specified
```

**Solution:**
```bash
# Install ffmpeg (required by pydub)
# Windows: Download from https://ffmpeg.org/download.html
# Or use Chocolatey:
choco install ffmpeg

# Add ffmpeg to PATH
# Restart command prompt after installation
```

---

## Debug Mode

### Enable Detailed Logging

```python
# In app.py, add at the top:
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Check Streamlit Logs

```bash
# Run with verbose output
streamlit run app.py --logger.level=debug
```

### Check Python Errors

```bash
# Run Python directly to see full errors
python app.py  # Won't work but will show import errors
```

---

## Environment Check

Run this diagnostic script:

```python
# save as check_environment.py
import sys
print(f"Python version: {sys.version}")

try:
    import streamlit
    print(f"✅ Streamlit: {streamlit.__version__}")
except:
    print("❌ Streamlit not installed")

try:
    import crewai
    print(f"✅ CrewAI installed")
except:
    print("❌ CrewAI not installed")

try:
    from google import genai
    print(f"✅ Google GenAI installed")
except:
    print("❌ Google GenAI not installed")

try:
    from pydub import AudioSegment
    print(f"✅ pydub installed")
except:
    print("❌ pydub not installed")

try:
    from dotenv import load_dotenv
    load_dotenv()
    import os
    if os.getenv("GEMINI_API_KEY"):
        print("✅ GEMINI_API_KEY found in .env")
    else:
        print("❌ GEMINI_API_KEY not found in .env")
except:
    print("❌ dotenv not installed or .env issue")
```

Run it:
```bash
python check_environment.py
```

---

## Getting Help

### 1. Check Logs
- Streamlit shows errors in the browser
- Check terminal/console for detailed errors
- Enable debug mode for more info

### 2. Search Documentation
- [Streamlit Docs](https://docs.streamlit.io/)
- [CrewAI Docs](https://docs.crewai.com/)
- [Google AI Studio](https://ai.google.dev/)

### 3. Common Error Messages

| Error | Likely Cause | Solution |
|-------|--------------|----------|
| `ModuleNotFoundError` | Missing package | `pip install <package>` |
| `API key not valid` | Wrong/missing API key | Check .env file |
| `Token expired` | Gmail token needs refresh | Delete token.json |
| `File too large` | Exceeds upload limit | Increase in config.toml |
| `Connection error` | Network issue | Check internet |
| `Port already in use` | Another instance running | Kill process or use different port |

---

## Reporting Issues

When reporting issues, include:

1. **Error message** (full traceback)
2. **Python version**: `python --version`
3. **Streamlit version**: `streamlit --version`
4. **Operating System**: Windows/Mac/Linux
5. **Steps to reproduce**
6. **Expected vs actual behavior**
7. **Relevant logs** from terminal

---

## Reset Everything

If all else fails:

```bash
# 1. Stop the app
Ctrl+C

# 2. Delete cache
streamlit cache clear

# 3. Delete token
del src\meeting_minutes\crews\gmailcrew\tools\token.json

# 4. Reinstall dependencies
pip uninstall -r requirements.txt -y
pip install -r requirements.txt

# 5. Restart
streamlit run app.py
```

---

## Performance Optimization

### For Large Audio Files

```python
# Increase chunk size in app.py
audio_chunk_duration_milliseconds = 120000  # 2 minutes instead of 1
```

### For Slow Transcription

```python
# Use faster model (less accurate)
model='gemini-1.5-flash'  # instead of gemini-2.5-flash-lite
```

### For Memory Issues

```bash
# Process files in smaller chunks
# Or split audio file before uploading
```

---

## Still Having Issues?

1. Review `ARCHITECTURE.md` for system understanding
2. Check `QUICKSTART.md` for setup steps
3. Verify all prerequisites are met
4. Test with the smallest possible audio file first
5. Check if issue is reproducible

Remember: Most issues are due to:
- Missing dependencies
- Invalid API keys
- Incorrect file paths
- Network/firewall issues

Always start with the basics! 🔧
