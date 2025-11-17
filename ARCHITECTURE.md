# 🏗️ Architecture Overview - Meeting Minutes AI

## System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         USER INTERFACE                          │
│                      (Streamlit Web App)                        │
│                                                                 │
│  ┌──────────┐  ┌────────────────┐  ┌──────────┐  ┌──────────┐│
│  │  Upload  │  │ Documentation  │  │  Email   │  │   Send   ││
│  │   Tab    │  │      Tab       │  │ Draft Tab│  │Email Tab ││
│  └──────────┘  └────────────────┘  └──────────┘  └──────────┘│
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                    PROCESSING PIPELINE                          │
└─────────────────────────────────────────────────────────────────┘
                              │
        ┌─────────────────────┼─────────────────────┐
        ▼                     ▼                     ▼
┌──────────────────┐  ┌──────────────────┐  ┌──────────────────┐
│   STEP 1: 🎤     │  │   STEP 2: 📊     │  │   STEP 3: ✉️    │
│  Transcription   │  │  AI Analysis     │  │  Email Draft     │
│                  │  │                  │  │                  │
│  Gemini AI       │  │  CrewAI Agents   │  │  HTML Formatter  │
│  - Audio Chunks  │  │  - Summarization │  │  - Professional  │
│  - Speech-to-Text│  │  - Action Items  │  │    Template      │
│  - Full Transcript│ │  - Sentiment     │  │  - Editable      │
└──────────────────┘  └──────────────────┘  └──────────────────┘
                              │
                              ▼
                    ┌──────────────────┐
                    │   STEP 4: 📧     │
                    │  Email Delivery  │
                    │                  │
                    │  Gmail API       │
                    │  - Authentication│
                    │  - Send Email    │
                    │  - Confirmation  │
                    └──────────────────┘
```

## Component Details

### 1. User Interface Layer (Streamlit)
- **Upload Tab**: Audio file upload and processing trigger
- **Documentation Tab**: View transcription and generated meeting minutes
- **Email Draft Tab**: Review and edit HTML email content
- **Send Email Tab**: Configure recipient and send email

### 2. Transcription Service (Gemini AI)
```
Audio File → Audio Chunks → Gemini API → Text Chunks → Complete Transcript
```
- Splits large audio files into manageable chunks
- Uses Gemini 2.5 Flash Lite model for transcription
- Combines chunks into full transcript

### 3. AI Analysis Crew (CrewAI)

#### Meeting Documentation Crew
```
Agent 1: Transcript Analyst
├── Input: Raw transcript
├── Output: Structured analysis
└── Tools: FileWriterTool

Agent 2: Documentation Composer
├── Input: Structured analysis
├── Output: Professional report
└── Tasks: Summarization, formatting
```

**Outputs Generated:**
- `meeting_minutes/summary.txt` - Meeting summary
- `meeting_minutes/action_items.txt` - Action items
- `meeting_minutes/sentiment.txt` - Sentiment analysis

#### Email Drafting Crew
```
Agent: Email Composer
├── Input: Meeting documentation
├── Output: Formatted HTML email
└── Tools: GmailEmailDispatchTool
```

### 4. Email Delivery System (Gmail API)
```
Email Content → Gmail API Service → Authentication → Send Email → Confirmation
```
- Sender: punekarameya17@gmail.com (configured)
- Recipient: User-specified
- Format: Professional HTML template

## Data Flow

```
1. User uploads audio.wav
        ↓
2. Audio split into chunks (60s each)
        ↓
3. Each chunk → Gemini AI → Text
        ↓
4. Combined transcript → Meeting Documentation Crew
        ↓
5. Crew generates:
   - Summary
   - Action Items
   - Sentiment Analysis
        ↓
6. Documentation → HTML Email Template
        ↓
7. User reviews & edits email
        ↓
8. User specifies recipient
        ↓
9. Gmail API sends email
        ↓
10. Success confirmation
```

## Technology Stack

| Layer | Technology | Purpose |
|-------|------------|---------|
| Frontend | Streamlit | Web UI framework |
| AI Orchestration | CrewAI | Multi-agent coordination |
| Transcription | Google Gemini AI | Speech-to-text |
| Email Service | Gmail API | Email delivery |
| Audio Processing | pydub | Audio manipulation |
| Task Management | CrewAI Tasks | Workflow orchestration |

## Security & Authentication

### Gmail API
- OAuth 2.0 authentication
- Credentials stored in `credentials.json`
- Token cached in `token.json`
- Sender email: punekarameya17@gmail.com

### API Keys
- Gemini API key in `.env` file
- Environment variables for sensitive data
- No hardcoded credentials

## Scalability Considerations

### Current Implementation
- Single-user desktop application
- Sequential processing
- Local file storage

### Potential Improvements
1. **Async Processing**: Use background tasks for long operations
2. **Cloud Storage**: Store audio files and outputs in cloud
3. **Multi-user Support**: Add user authentication and isolation
4. **Queue System**: Process multiple meetings concurrently
5. **Database Integration**: Store meeting history and analytics
6. **API Layer**: RESTful API for programmatic access

## File Structure

```
meeting_minutes/
├── app.py                          # Main Streamlit application
├── .streamlit/
│   ├── config.toml                 # Streamlit configuration
│   └── secrets.toml.example        # Secrets template
├── src/meeting_minutes/
│   ├── main.py                     # CLI workflow (original)
│   └── crews/
│       ├── meeting_minutes_crew/   # Documentation generation
│       │   ├── meeting_minutes_crew.py
│       │   └── config/
│       │       ├── agents.yaml
│       │       └── tasks.yaml
│       └── gmailcrew/              # Email dispatch
│           ├── gmailcrew.py
│           ├── config/
│           │   ├── agents.yaml
│           │   └── tasks.yaml
│           └── tools/
│               ├── gmail_tool.py
│               ├── gmail_utility.py
│               ├── credentials.json
│               └── token.json
├── meeting_minutes/                # Output directory
│   ├── summary.txt
│   ├── action_items.txt
│   └── sentiment.txt
└── requirements.txt
```

## Workflow Comparison

### Original CLI Workflow
```bash
crewai run
```
- Processes hardcoded `EarningsCall.wav`
- Automatically sends email to hardcoded recipient
- No user interaction during process
- No email preview or editing

### New Streamlit Workflow
```bash
streamlit run app.py
```
- Upload any audio file via UI
- Real-time progress tracking
- Preview and edit email before sending
- Choose email recipient
- Download documentation
- Better error handling and user feedback

## Future Enhancements

1. **Multiple Email Recipients**: Send to multiple people
2. **Email Templates**: Choose from different email styles
3. **Calendar Integration**: Schedule meeting follow-ups
4. **Meeting History**: View past meeting analyses
5. **Export Options**: PDF, DOCX, JSON exports
6. **Audio Recording**: Record meetings directly in the app
7. **Speaker Identification**: Identify and label different speakers
8. **Language Support**: Multi-language transcription and translation
9. **Analytics Dashboard**: Meeting insights and trends
10. **Integrations**: Slack, Teams, Notion, etc.
