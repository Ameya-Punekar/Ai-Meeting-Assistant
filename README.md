# 📝 Meeting Minutes AI

> **Automate your meeting documentation with AI-powered transcription, analysis, and email distribution.**

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)](https://streamlit.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Transform your meeting recordings into professional documentation and automatically distribute them via email—all through an intuitive web interface.

> **Built upon:** This project extends the [Master CrewAI Course Meeting Minutes](https://github.com/tylerprogramming/master-crewai-course/tree/main/meeting_minutes) project with a Streamlit web interface, enhanced features, and comprehensive documentation.

![Meeting Minutes AI Banner](BANNER.txt)

---

## ✨ Features

- 🎤 **Audio Transcription** - Upload meeting recordings and get accurate transcripts using Google Gemini AI
- 🤖 **AI-Powered Analysis** - Multi-agent system extracts key points, action items, and sentiment
- 📄 **Professional Documentation** - Auto-generated meeting minutes with proper formatting
- ✉️ **Email Integration** - Send beautiful HTML emails via Gmail API
- 🎨 **Beautiful UI** - Modern, intuitive web interface built with Streamlit
- ✏️ **Editable Drafts** - Review and edit email content before sending
- 📧 **Flexible Recipients** - Send to any email address
- 💾 **Export Options** - Download documentation as Markdown

---

## 🎬 Demo

```
1. Upload audio file (WAV, MP3, M4A, FLAC)
2. AI transcribes and analyzes meeting
3. Review generated documentation
4. Edit email draft if needed
5. Send to recipients with one click
```

See [DEMO_SCRIPT.md](DEMO_SCRIPT.md) for a complete walkthrough.

---

## 🚀 Quick Start

### Prerequisites

- Python 3.10 to 3.13
- Google Account (for Gemini AI and Gmail API)
- 10 minutes for setup

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/Ameya-Punekar/Ai-Meeting-Assistant.git
   cd Ai-Meeting-Assistant
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up API keys and credentials**
   
   Follow the [Complete Setup Guide](SETUP_GUIDE.md) for detailed instructions on:
   - Getting your Gemini API key
   - Setting up Gmail API credentials
   - Configuring environment variables

4. **Run the application**
   ```bash
   streamlit run app.py
   ```

The app will open in your browser at `http://localhost:8501`

---

## 📚 Documentation

| Document | Description |
|----------|-------------|
| **[SETUP_GUIDE.md](SETUP_GUIDE.md)** | Complete setup instructions (start here!) |
| **[QUICKSTART.md](QUICKSTART.md)** | Quick reference for daily use |
| **[DOCUMENTATION_INDEX.md](DOCUMENTATION_INDEX.md)** | Find any documentation quickly |
| **[ARCHITECTURE.md](ARCHITECTURE.md)** | Technical architecture overview |
| **[TROUBLESHOOTING.md](TROUBLESHOOTING.md)** | Common issues and solutions |

---

## 🏗️ Architecture

```
┌─────────────────────────────────────┐
│      Streamlit Web Interface       │
│   (Upload → Process → Review → Send) │
└───────────┬─────────────────────────┘
            │
    ┌───────┴───────┐
    │               │
    ▼               ▼
┌──────────┐   ┌──────────┐
│ Gemini AI│   │ CrewAI   │
│          │   │ Agents   │
│Transcribe│   │ Analyze  │
└──────────┘   └────┬─────┘
                    │
                    ▼
               ┌──────────┐
               │Gmail API │
               │   Send   │
               └──────────┘
```

The system uses:
- **Gemini AI** for speech-to-text transcription
- **CrewAI** for multi-agent meeting analysis
- **Gmail API** for professional email delivery
- **Streamlit** for the web interface

---

## 🎯 Use Cases

- 📊 **Business Meetings** - Quarterly reviews, strategy sessions
- 🎓 **Academic Seminars** - Lectures, group discussions
- 💼 **Client Calls** - Requirements gathering, consultations
- 👥 **Team Standups** - Daily syncs, retrospectives
- 🎤 **Interviews** - Research interviews, podcasts

---

## 🛠️ Technology Stack

| Component | Technology | Purpose |
|-----------|-----------|---------|
| **Frontend** | Streamlit | Web UI framework |
| **AI/ML** | Google Gemini AI | Audio transcription |
| **Orchestration** | CrewAI | Multi-agent coordination |
| **Email** | Gmail API | Email delivery |
| **Audio** | pydub | Audio processing |
| **Language** | Python 3.10+ | Core implementation |

---

## 🔒 Security & Privacy

- ✅ All API keys stored in environment variables
- ✅ Gmail OAuth 2.0 for secure authentication
- ✅ Credentials never committed to repository
- ✅ Audio files processed locally
- ✅ No data stored on external servers (except API calls)

**Important:** Never commit these files:
- `.env` (API keys)
- `credentials.json` (Gmail OAuth)
- `token.json` (Gmail access token)

These are already in `.gitignore`.

---

## 📊 Performance

- **Transcription Speed:** ~1 minute processing per 1 minute of audio
- **Analysis Time:** 2-3 minutes for document generation
- **Total Time:** ~35 minutes for a 30-minute meeting
- **Supported File Size:** Up to 200MB
- **Supported Formats:** WAV, MP3, M4A, FLAC

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

This project was built upon and inspired by the excellent [Master CrewAI Course](https://github.com/tylerprogramming/master-crewai-course/tree/main/meeting_minutes) by [@tylerprogramming](https://github.com/tylerprogramming). The original project provided the foundation for the CrewAI implementation, which has been extended with:
- Streamlit web interface
- Enhanced email formatting
- Improved error handling
- Comprehensive documentation

### Technologies & Services

- **[CrewAI](https://www.crewai.com/)** - Multi-agent AI framework
- **[Google Gemini](https://ai.google.dev/)** - Transcription service
- **[Streamlit](https://streamlit.io/)** - Web framework
- **Icons by** [Icons8](https://icons8.com/)

---

## 📧 Contact

Questions? Issues? Suggestions?

- 📁 **Issues:** [GitHub Issues](https://github.com/Ameya-Punekar/Ai-Meeting-Assistant/issues)
- 📖 **Documentation:** [Documentation Index](DOCUMENTATION_INDEX.md)
- 💬 **Discussions:** [GitHub Discussions](https://github.com/Ameya-Punekar/Ai-Meeting-Assistant/discussions)

---

## ⭐ Show Your Support

If you find this project helpful, please consider giving it a ⭐!

---

**Made with ❤️ and AI**
