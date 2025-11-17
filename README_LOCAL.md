# 📝 Meeting Minutes AI

An intelligent meeting documentation system powered by [crewAI](https://crewai.com), Gemini AI, and Streamlit. This project automatically transcribes meeting audio, generates comprehensive documentation, and sends professional email summaries through an intuitive web interface.

> **Note:** This project is based on the [Master CrewAI Course Meeting Minutes project](https://github.com/tylerprogramming/master-crewai-course/tree/main/meeting_minutes), enhanced with a modern web interface and additional features.

## Installation

Ensure you have Python >=3.10 <3.14 installed on your system. This project uses [UV](https://docs.astral.sh/uv/) for dependency management and package handling, offering a seamless setup and execution experience.

First, if you haven't already, install uv:

```bash
pip install uv
```

Next, navigate to your project directory and install the dependencies:

(Optional) Lock the dependencies and install them by using the CLI command:
```bash
crewai install
```

### Customizing

**Add your API keys into the `.env` file**

Required environment variables:
- `GEMINI_API_KEY` - For Gemini AI transcription and analysis
- Gmail API credentials (already configured in `credentials.json`)

### Customizing

- Modify `src/meeting_minutes/crews/meeting_minutes_crew/config/agents.yaml` to define your agents
- Modify `src/meeting_minutes/crews/meeting_minutes_crew/config/tasks.yaml` to define your tasks
- Modify `src/meeting_minutes/crews/meeting_minutes_crew/meeting_minutes_crew.py` to add your own logic
- The sender email is configured as `punekarameya17@gmail.com` in the Gmail tools

## Running the Project

### Option 1: Streamlit Web Interface (Recommended) 🎨

Run the interactive web interface for an enhanced user experience:

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

**Features:**
- 📤 Upload meeting audio files (WAV, MP3, M4A, FLAC)
- 🎤 Real-time transcription progress tracking
- 📄 View and download meeting documentation
- ✉️ Review and edit email drafts
- 📧 Send emails to custom recipients
- 🎨 Beautiful, intuitive UI with progress indicators

### Option 2: Command Line Interface

To run the original workflow via command line:

```bash
crewai run
```

This will process the `EarningsCall.wav` file located in the `src/meeting_minutes/` directory and automatically send the results via email.

## Understanding Your Crew

The Meeting Minutes AI system consists of two specialized crews:

### 1. Meeting Documentation Crew
- **Transcript Analyst**: Analyzes meeting transcripts and extracts key information
- **Documentation Composer**: Creates comprehensive, professional meeting reports
- **Output**: Generates summary, action items, and sentiment analysis

### 2. Email Drafting Crew  
- **Email Composer**: Formats meeting documentation into professional HTML emails
- **Gmail Integration**: Automatically dispatches emails via Gmail API
- **Output**: Sends formatted meeting minutes to specified recipients

The system workflow:
1. 🎤 **Transcription**: Gemini AI converts audio to text
2. 📊 **Analysis**: AI agents extract insights and generate documentation
3. ✉️ **Email Creation**: Professional HTML email is generated
4. 📧 **Delivery**: Email sent via Gmail API to chosen recipients

## 📚 Documentation

**→ [📖 Documentation Index](DOCUMENTATION_INDEX.md)** - Find the right guide for your needs

### Quick Links
- **[🚀 Quick Start Guide](QUICKSTART.md)** - Get up and running in 5 minutes
- **[🏗️ Architecture Overview](ARCHITECTURE.md)** - Understand the system design
- **[🎨 UI Mockups](UI_MOCKUPS.md)** - Visual guide to the interface
- **[🔧 Troubleshooting](TROUBLESHOOTING.md)** - Common issues and solutions
- **[💡 Implementation Summary](STREAMLIT_IMPLEMENTATION.md)** - What was built and why
- **[📊 Project Summary](PROJECT_SUMMARY.md)** - Complete overview for stakeholders
- **[🎬 Demo Script](DEMO_SCRIPT.md)** - Present the app to others

## 🎯 Features

### Web Interface
- ✅ Drag-and-drop audio file upload
- ✅ Real-time transcription progress tracking
- ✅ Audio preview player
- ✅ Interactive meeting documentation viewer
- ✅ Editable email drafts
- ✅ Custom recipient email selection
- ✅ One-click email sending
- ✅ Download documentation as Markdown
- ✅ Professional UI with color-coded status messages

### AI Capabilities
- ✅ Automatic audio transcription using Gemini AI
- ✅ Intelligent meeting summarization
- ✅ Action items extraction
- ✅ Sentiment analysis
- ✅ Professional email formatting
- ✅ Multi-agent AI orchestration

## 🙏 Acknowledgments

This project was built upon the excellent [Master CrewAI Course](https://github.com/tylerprogramming/master-crewai-course/tree/main/meeting_minutes) by [@tylerprogramming](https://github.com/tylerprogramming). The original project provided the foundation for the CrewAI implementation, which has been extended with a Streamlit web interface, enhanced email formatting, and comprehensive documentation.

## Support

For support, questions, or feedback:

- Visit the [CrewAI documentation](https://docs.crewai.com)
- Check the [Troubleshooting Guide](TROUBLESHOOTING.md)
- Review the [GitHub repository](https://github.com/joaomdmoura/crewai)
- [Join CrewAI Discord](https://discord.com/invite/X4JWnZnxPb)

Let's create wonders together with the power of AI! 🚀
