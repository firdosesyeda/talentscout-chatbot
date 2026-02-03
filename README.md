# TalentScout Hiring Assistant 🤖

## Project Overview

TalentScout Hiring Assistant is a **conversational chatbot** designed to automate initial candidate screening for technology roles. Built with Streamlit, this application gathers essential candidate information through natural conversation and generates personalized technical interview questions based on the candidate's declared tech stack using pre-defined question templates.

### Key Features
- ✅ **Interactive Chatbot Interface**: Clean, intuitive Streamlit UI for seamless candidate interaction
- ✅ **Progressive Information Collection**: Gathering name, email, phone, experience, role, location, and tech stack
- ✅ **Template-Based Technical Question Generation**: Dynamically creates 3-5 technical questions tailored to candidate's skills from curated question banks
- ✅ **Conversation Flow Management**: Context-aware interactions with exit keyword handling
- ✅ **Offline Operation**: No external API required - works completely offline
- ✅ **Data Privacy Compliance**: Anonymized data handling and secure credential management
- ✅ **Responsive Design**: Mobile-friendly interface with emoji-enhanced UX

---

## Technical Stack

| Component | Technology |
|-----------|-----------|
| **Frontend** | Streamlit |
| **Backend** | Python 3.11+ |
| **Question Generation** | Template-based (no external APIs) |
| **Data Handling** | In-memory session state |
| **Deployment** | Local (Streamlit Cloud ready) |

---

## Project Structure

```
TalentScout_Hiring_Assistant/
├── app.py                    # Main Streamlit application
├── prompts.py               # LLM prompt templates (legacy)
├── requirements.txt         # Python dependencies
├── README.md                # Documentation (this file)
└── .env (optional)         # Environment variables (not required)
```

---

## Installation Instructions

### Prerequisites
- Python 3.11 or higher
- pip (Python package manager)
- **No API keys required!** (Works completely offline)

### Step 1: Clone/Download the Repository
```bash
# Clone from GitHub (if available)
git clone <repository-url>
cd TalentScout_Hiring_Assistant

# OR download the zip file and extract it
```

### Step 2: Create a Virtual Environment (Recommended)
```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# macOS/Linux
python3 -m venv .venv
source .venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Run the Application
```bash
streamlit run app.py
```

The application will open in your default browser at `http://localhost:8508`. **No API keys or internet connection required!**

The application will start at `http://localhost:8501`

---

## Usage Guide

### User Workflow

1. **Launch the App**: Open the provided URL in your web browser
2. **Greeting**: The AI introduces itself and explains the screening process
3. **Information Collection** (7 steps):
   - Full Name
   - Email Address
   - Phone Number
   - Years of Experience
   - Desired Position(s)
   - Current Location
   - Tech Stack (list of technologies/frameworks/tools)
4. **Technical Questions**: AI generates 3-5 personalized technical questions
5. **Completion**: Candidate receives confirmation and next steps information

### Exit Options
You can exit at any time by typing:
- `exit`
- `quit`
- `bye`
- `goodbye`
- `no thanks`

---

## Prompt Engineering Details

### 1. Greeting Prompt
**Purpose**: Set a welcoming tone and explain the process

**Key Elements**:
- Professional yet friendly greeting
- Clear explanation of what to expect
- Time estimate (5-10 minutes)
- Encouragement for honest responses

**Design Rationale**: A warm greeting reduces candidate anxiety and sets positive expectations.

### 2. Technical Question Prompt
**Purpose**: Generate relevant, challenging technical questions

**Key Elements**:
- Context about candidate's tech stack
- Specific requirements (3-5 questions, progressive difficulty)
- Format specifications
- Technology-specific guidelines
- Exclusions (salary, personal questions)

**Design Rationale**: 
- Detailed context ensures LLM understands the candidate's background
- Structured requirements ensure consistent output format
- Guidelines prevent off-topic questions and maintain professionalism

### 3. Optimization Techniques Used
- **Role-based prompting**: "You are a senior technical interviewer..."
- **Constraint specification**: Clear do's and don'ts
- **Output formatting**: Explicit format instructions
- **Context injection**: Specific tech stack details provided

---

## Features & Capabilities

### 1. Information Gathering Flow
```
User Input → Check for Exit Keywords → Store in Session State → Progress to Next Step
```

### 2. Error Handling
- **API Errors**: Caught and displayed as user-friendly messages
- **Authentication Errors**: Clear feedback about API key issues
- **Fallback Responses**: Predefined messages if LLM is unavailable

### 3. Context Management
- **Session State**: Maintains conversation context using Streamlit's session state
- **Conversation History**: Ready for future enhancement with message logging
- **Data Persistence**: Candidate information retained throughout session

### 4. Data Privacy
- **No Persistent Storage**: Data exists only in session memory
- **Email Masking**: Display shows partial masking (e.g., a***@***)
- **No Logging**: Sensitive information not logged
- **GDPR Compliant**: Ready for secure data handling implementation

---

## Challenges & Solutions

### Challenge 1: Inconsistent LLM Responses
**Problem**: GPT-3.5 sometimes generated generic or irrelevant questions

**Solution**: 
- Enhanced prompt specificity with role definition
- Added explicit format requirements
- Included technology-specific guidelines
- Implemented fallback messages

### Challenge 2: User Drop-off
**Problem**: Multi-step form could cause candidates to abandon

**Solution**:
- Added progress indication with step numbers
- Used emoji to make interface more engaging
- Added helpful hints and examples
- Implemented graceful exit handling

### Challenge 3: API Dependency
**Problem**: Application would fail entirely if OpenAI API was unavailable

**Solution**:
- Implemented comprehensive error handling
- Created fallback messages for each step
- Added user-friendly error messages
- Ready for local LLM integration

### Challenge 4: Security of API Keys
**Problem**: API key initially hardcoded in source code

**Solution**:
- Removed hardcoded key
- Implemented environment variable support
- Added Streamlit secrets support
- Clear documentation on secure setup

---

## Code Quality

### Code Organization
- **Modular Design**: Separate files for app logic (`app.py`) and prompts (`prompts.py`)
- **Functions**: Each major operation wrapped in dedicated function
- **Comments**: Inline comments explaining complex logic
- **Docstrings**: All functions have clear docstring documentation

### Best Practices Implemented
- ✅ PEP 8 style compliance
- ✅ Type hints in function signatures
- ✅ Error handling with try-except blocks
- ✅ Secure credential management
- ✅ Session state for state management
- ✅ Function-based architecture for reusability

### Example Function Documentation
```python
def ask_llm(prompt, user_message=""):
    """
    Query the OpenAI API with a given prompt.
    
    Args:
        prompt (str): System prompt for the LLM
        user_message (str): User message to include in the conversation
        
    Returns:
        str: Response from the LLM or error message
    """
```

---

## Deployment Options

### Local Deployment
```bash
streamlit run app.py
```

### Streamlit Cloud Deployment (Free & Recommended for Demo)
1. Push code to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Create new app and select repository
4. Add `OPENAI_API_KEY` in app settings → Secrets

### AWS EC2 Deployment
```bash
# SSH into instance
ssh -i key.pem ec2-user@instance-ip

# Install Python and dependencies
sudo apt-get update
sudo apt-get install python3-pip
pip3 install -r requirements.txt

# Run with systemd service
sudo systemctl start talentscout
```

---

## Future Enhancements (Bonus Features)

### Advanced Features
1. **Sentiment Analysis**: Gauge candidate emotions during conversation
2. **Multilingual Support**: Support interviews in multiple languages
3. **Data Persistence**: Store candidate info in PostgreSQL/MongoDB
4. **Admin Dashboard**: View candidate profiles and screening results
5. **Email Integration**: Auto-send confirmation emails
6. **Resume Parsing**: Extract info directly from uploaded resume
7. **Local LLM Integration**: Use Llama or Mistral for offline operation

### Performance Optimizations
- Response caching for repeated questions
- Async API calls for faster processing
- WebSocket support for real-time updates
- Database connection pooling

---

## Troubleshooting

| Issue | Solution |
|-------|----------|
| `ModuleNotFoundError: No module named 'streamlit'` | Run `pip install -r requirements.txt` |
| `AuthenticationError: Invalid API key` | Check your API key and set environment variable correctly |
| `Connection timeout` | Check internet connection and OpenAI service status |
| `Empty response from LLM` | Check API quota and account balance |
| `Streamlit command not found` | Ensure virtual environment is activated |

---

## API Reference

### OpenAI API Configuration
- **Model**: `gpt-3.5-turbo` (fast and cost-effective)
- **Temperature**: 0.7 (balanced creativity and consistency)
- **Max Tokens**: 500 (sufficient for technical questions)

### Cost Estimation
- Approximately $0.01-0.05 per candidate screening
- Varies based on response length and API pricing changes

---

## Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| streamlit | >=1.28.0 | Web UI framework |
| openai | >=0.27.0 | OpenAI API client |

---

## Version History

| Version | Date | Changes |
|---------|------|---------|
| 1.0.0 | Feb 2026 | Initial release with core features |
| 1.1.0 | Feb 2026 | Enhanced error handling, improved prompts, better documentation |

---

## Git Repository

To use version control with this project:

```bash
# Initialize git repository
git init

# Add files
git add .

# Create initial commit
git commit -m "Initial commit: TalentScout Hiring Assistant v1.0"

# Add remote (if using GitHub)
git remote add origin https://github.com/yourusername/TalentScout_Hiring_Assistant.git

# Push to GitHub
git push -u origin main
```

---

## License

This project is provided for educational and recruitment purposes.

---

## Support

For issues or questions:
1. Check the Troubleshooting section above
2. Review OpenAI API documentation: https://platform.openai.com/docs
3. Streamlit docs: https://docs.streamlit.io/
4. Prompt engineering guide: https://www.promptingguide.ai/

---

## Acknowledgments

- OpenAI for providing GPT-3.5 API
- Streamlit for the excellent web framework
- Python community for supporting libraries

---

## Contact & Feedback

For feedback or feature requests, please create an issue in the GitHub repository or contact the development team.

**Made with ❤️ for TalentScout**
