import streamlit as st
import openai
import os
from datetime import datetime
from dotenv import load_dotenv
from prompts import greeting_prompt, technical_question_prompt

# ============== CONFIGURATION ============== #

st.set_page_config(
    page_title="TalentScout Hiring Assistant",
    page_icon="🤖",
    layout="centered"
)

# Custom CSS for better styling
st.markdown("""
<style>
    /* Global text color improvements */
    body {
        color: #2c3e50;
        background-color: #f8f9fa;
    }
    .main-header {
        background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
        color: #ffffff;
        padding: 2.5rem 2rem;
        border-radius: 20px;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 8px 25px rgba(79, 172, 254, 0.3);
        border: 2px solid rgba(255, 255, 255, 0.2);
        position: relative;
        overflow: hidden;
    }
    .main-header::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><defs><pattern id="grain" width="100" height="100" patternUnits="userSpaceOnUse"><circle cx="25" cy="25" r="1" fill="rgba(255,255,255,0.1)"/><circle cx="75" cy="75" r="1" fill="rgba(255,255,255,0.1)"/><circle cx="50" cy="10" r="0.5" fill="rgba(255,255,255,0.1)"/><circle cx="90" cy="40" r="0.5" fill="rgba(255,255,255,0.1)"/></pattern></defs><rect width="100" height="100" fill="url(%23grain)"/></svg>');
        opacity: 0.1;
    }
    .main-header h1 {
        color: #ffffff;
        text-shadow: 0 2px 4px rgba(0, 0, 0, 0.3);
        font-size: 2.8rem;
        font-weight: 700;
        margin: 0 0 0.5rem 0;
        position: relative;
        z-index: 1;
    }
    .main-header p {
        color: #e8f4fd;
        font-size: 1.3rem;
        margin: 0;
        opacity: 0.95;
        position: relative;
        z-index: 1;
        font-weight: 400;
    }
    .welcome-section {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 15px;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
    }
    .welcome-section h2 {
        margin: 0 0 0.5rem 0;
        font-size: 1.8rem;
        font-weight: 600;
    }
    .welcome-section p {
        margin: 0;
        font-size: 1.1rem;
        opacity: 0.9;
    }
    .step-card {
        background: linear-gradient(135deg, #ffffff 0%, #f8f9fa 50%, #e8f4fd 100%);
        border: 2px solid #e3f2fd;
        border-radius: 15px;
        padding: 2rem;
        margin: 1.5rem 0;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08);
        transition: all 0.3s ease;
        color: #2c3e50;
        position: relative;
        overflow: hidden;
    }
    .step-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background: linear-gradient(45deg, rgba(79, 172, 254, 0.03) 0%, rgba(156, 39, 176, 0.03) 100%);
        pointer-events: none;
    }
    .step-card > * {
        position: relative;
        z-index: 1;
    }
    .step-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(0, 0, 0, 0.12);
        border-color: #e3f2fd;
    }
    .step-card h3 {
        color: #34495e;
        margin-top: 0;
        font-size: 1.4rem;
        font-weight: 600;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    .question-box {
        background: linear-gradient(135deg, #f8f9ff 0%, #e8f4fd 100%);
        border-left: 4px solid #2196f3;
        padding: 1.2rem;
        margin: 0.8rem 0;
        border-radius: 8px;
        color: #2c3e50;
        box-shadow: 0 2px 8px rgba(33, 150, 243, 0.1);
    }
    .question-box strong {
        color: #1565c0;
        font-weight: 600;
    }
    .tech-stack-badge {
        background: linear-gradient(135deg, #4caf50 0%, #45a049 100%);
        color: white;
        padding: 0.4rem 1rem;
        border-radius: 25px;
        font-size: 0.9rem;
        display: inline-block;
        margin: 0.3rem;
        font-weight: 500;
        box-shadow: 0 2px 4px rgba(76, 175, 80, 0.2);
    }
    .progress-bar {
        background: #e0e0e0;
        border-radius: 10px;
        height: 10px;
        margin: 1.5rem 0;
        box-shadow: inset 0 1px 3px rgba(0, 0, 0, 0.1);
    }
    .progress-fill {
        background: linear-gradient(90deg, #4caf50, #2196f3, #9c27b0);
        height: 100%;
        border-radius: 10px;
        transition: width 0.4s ease;
        box-shadow: 0 0 10px rgba(76, 175, 80, 0.3);
    }
    /* Enhanced message styling */
    .stSuccess {
        background: linear-gradient(135deg, #e8f5e8 0%, #f1f8e9 100%) !important;
        color: #2e7d32 !important;
        border: 1px solid #4caf50 !important;
        border-radius: 10px !important;
        box-shadow: 0 2px 8px rgba(76, 175, 80, 0.2) !important;
    }
    .stInfo {
        background: linear-gradient(135deg, #e3f2fd 0%, #f3e5f5 100%) !important;
        color: #1565c0 !important;
        border: 1px solid #2196f3 !important;
        border-radius: 10px !important;
        box-shadow: 0 2px 8px rgba(33, 150, 243, 0.2) !important;
    }
    .stWarning {
        background: linear-gradient(135deg, #fff3e0 0%, #fce4ec 100%) !important;
        color: #ef6c00 !important;
        border: 1px solid #ff9800 !important;
        border-radius: 10px !important;
        box-shadow: 0 2px 8px rgba(255, 152, 0, 0.2) !important;
    }
    /* Enhanced table styling */
    .stTable {
        border-radius: 10px;
        overflow: hidden;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
    }
    .stTable th {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        font-weight: 600;
        padding: 1rem;
        border: none;
    }
    .stTable td {
        color: #2c3e50;
        padding: 1rem;
        border-bottom: 1px solid #f0f2f5;
    }
    /* Enhanced button styling */
    .stButton button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 0.7rem 1.5rem;
        font-weight: 600;
        font-size: 1rem;
        transition: all 0.3s ease;
        box-shadow: 0 4px 12px rgba(102, 126, 234, 0.3);
    }
    .stButton button:hover {
        background: linear-gradient(135deg, #5a6fd8 0%, #6a4190 100%);
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
    }
    /* Enhanced input styling */
    .stTextInput input, .stTextArea textarea {
        border: 2px solid #e9ecef;
        border-radius: 8px;
        padding: 0.8rem;
        font-size: 1rem;
        color: #2c3e50;
        transition: all 0.3s ease;
        background: linear-gradient(135deg, #ffffff 0%, #fafbfc 100%);
        box-shadow: inset 0 1px 3px rgba(0, 0, 0, 0.05);
    }
    .stTextInput input:focus, .stTextArea textarea:focus {
        border-color: #2196f3;
        box-shadow: 0 0 0 3px rgba(33, 150, 243, 0.1);
        outline: none;
    }
    /* Completion page styling */
    .completion-card {
        background: linear-gradient(135deg, #4caf50 0%, #45a049 100%);
        color: white;
        padding: 2rem;
        border-radius: 15px;
        text-align: center;
        box-shadow: 0 8px 25px rgba(76, 175, 80, 0.3);
        margin: 2rem 0;
    }
    .completion-card h3 {
        margin: 0 0 0.5rem 0;
        font-size: 2rem;
        text-shadow: 0 2px 4px rgba(0, 0, 0, 0.3);
    }
    .completion-card p {
        margin: 0;
        opacity: 0.9;
        font-size: 1.1rem;
    }
    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(135deg, #f8f9fa 0%, #e8f4fd 100%) !important;
        border-right: 2px solid #e3f2fd !important;
    }
    [data-testid="stSidebar"] .stMarkdown h3 {
        color: #34495e !important;
        font-weight: 600 !important;
    }
    [data-testid="stSidebar"] .stAlert {
        background: rgba(255, 255, 255, 0.8) !important;
        backdrop-filter: blur(10px) !important;
        border: 1px solid rgba(255, 255, 255, 0.5) !important;
    }
</style>
""", unsafe_allow_html=True)

# Main header with improved design
st.markdown("""
<div class="main-header">
    <h1 style="margin: 0; font-size: 2.5rem;">🤖 TalentScout Hiring Assistant</h1>
    <p style="margin: 0.5rem 0 0 0; font-size: 1.2rem; opacity: 0.9;">
        AI-powered conversational screening for tech talent
    </p>
</div>
""", unsafe_allow_html=True)

# ============== LLM CONFIGURATION ============== #

def get_time_based_greeting():
    """
    Get a time-based greeting based on current system time.
    
    Returns:
        str: Time-appropriate greeting
    """
    current_hour = datetime.now().hour
    
    if 5 <= current_hour < 12:
        return "Good morning"
    elif 12 <= current_hour < 17:
        return "Good afternoon"
    elif 17 <= current_hour < 22:
        return "Good evening"
    else:
        return "Hello"

# Simple template-based question generation (no external LLM required)
USE_TEMPLATE_BASED = True

# Pre-defined question templates for different tech stacks
TECH_QUESTIONS = {
    "python": [
        "Explain the difference between lists and tuples in Python.",
        "How does Python's garbage collection work?",
        "What are Python decorators and how do you use them?",
        "Explain the concept of generators in Python.",
        "How do you handle exceptions in Python?",
        "What is the difference between __init__ and __new__ in Python?",
        "How does Python's memory management work?",
        "Explain Python's Global Interpreter Lock (GIL).",
        "What are Python's built-in data types?",
        "How do you implement multithreading in Python?"
    ],
    "machine learning": [
        "Explain the bias-variance tradeoff in machine learning.",
        "What is the difference between supervised and unsupervised learning?",
        "How do you handle overfitting in machine learning models?",
        "Explain the concept of cross-validation.",
        "What are some common evaluation metrics for classification problems?",
        "What is the difference between regression and classification?",
        "How do you handle imbalanced datasets?",
        "Explain the concept of feature engineering.",
        "What are ensemble learning methods?",
        "How do you select the right machine learning algorithm for a problem?"
    ],
    "tensorflow": [
        "How do you create a simple neural network in TensorFlow?",
        "Explain TensorFlow's eager execution vs graph mode.",
        "How do you save and load TensorFlow models?",
        "What is the purpose of TensorBoard?",
        "How do you handle data preprocessing in TensorFlow?",
        "What are TensorFlow's key components?",
        "How do you implement custom layers in TensorFlow?",
        "Explain TensorFlow's distributed training capabilities.",
        "What is the difference between Keras and TensorFlow?",
        "How do you optimize TensorFlow model performance?"
    ],
    "sql": [
        "Explain the difference between INNER JOIN and LEFT JOIN.",
        "How do you optimize a slow SQL query?",
        "What are database indexes and when should you use them?",
        "Explain the concept of database normalization.",
        "How do you handle NULL values in SQL queries?",
        "What is the difference between WHERE and HAVING clauses?",
        "How do you implement database transactions?",
        "Explain database ACID properties.",
        "What are stored procedures and when to use them?",
        "How do you handle database security?"
    ],
    "javascript": [
        "Explain the difference between var, let, and const in JavaScript.",
        "How does asynchronous programming work in JavaScript?",
        "What are JavaScript promises and how do you use them?",
        "Explain the concept of closures in JavaScript.",
        "How do you handle errors in JavaScript?",
        "What is the difference between == and === in JavaScript?",
        "How does JavaScript's event loop work?",
        "Explain JavaScript's prototype inheritance.",
        "What are JavaScript modules and how do you use them?",
        "How do you implement asynchronous patterns in JavaScript?"
    ],
    "react": [
        "Explain the component lifecycle in React.",
        "How do you manage state in React applications?",
        "What are React hooks and how do you use them?",
        "Explain the virtual DOM in React.",
        "How do you optimize React application performance?",
        "What is the difference between class and functional components?",
        "How do you handle forms in React?",
        "Explain React's context API.",
        "What are React's key principles?",
        "How do you implement routing in React?"
    ],
    "aws": [
        "Explain the difference between EC2 and Lambda.",
        "How do you secure AWS resources?",
        "What is AWS S3 and when would you use it?",
        "Explain AWS IAM roles and policies.",
        "How do you monitor AWS resources?",
        "What are AWS availability zones and regions?",
        "How do you implement auto-scaling in AWS?",
        "Explain AWS VPC and networking concepts.",
        "What are AWS Lambda functions and their use cases?",
        "How do you handle AWS cost optimization?"
    ],
    "docker": [
        "What is containerization and why is it useful?",
        "Explain the difference between Docker images and containers.",
        "How do you create a Dockerfile?",
        "What are Docker volumes and when should you use them?",
        "How do you orchestrate multiple containers?",
        "What is Docker Compose and when to use it?",
        "How do you secure Docker containers?",
        "Explain Docker networking concepts.",
        "What are Docker registries and how do they work?",
        "How do you optimize Docker image size?"
    ]
}

def generate_questions_from_templates(tech_stack):
    """
    Generate questions based on tech stack using pre-defined templates.
    
    Args:
        tech_stack (str): The candidate's declared technologies
        
    Returns:
        str: Formatted questions
    """
    tech_stack_lower = tech_stack.lower()
    found_questions = []
    
    # Check each technology in our templates
    for tech, questions in TECH_QUESTIONS.items():
        if tech in tech_stack_lower:
            found_questions.extend(questions[:3])  # Take 3 questions per tech
    
    # If no specific tech found, use general questions
    if not found_questions:
        found_questions = [
            "Can you walk me through your experience with the technologies you mentioned?",
            "What challenges have you faced when working with these tools?",
            "How do you stay updated with developments in your tech stack?",
            "Describe a project where you used these technologies.",
            "What are your thoughts on best practices in your area of expertise?"
        ]
    
    # Format the output
    output = f"Based on your tech stack: **{tech_stack}**\n\n"
    for i, question in enumerate(found_questions[:10], 1):  # Limit to 10 questions
        output += f"{i}. {question}\n"
    
    return output

# ============== SESSION STATE ============== #

if "step" not in st.session_state:
    st.session_state.step = 0

if "candidate" not in st.session_state:
    st.session_state.candidate = {
        "name": "",
        "email": "",
        "phone": "",
        "experience": "",
        "role": "",
        "location": "",
        "tech_stack": ""
    }

if "conversation_history" not in st.session_state:
    st.session_state.conversation_history = []

# Progress bar
total_steps = 9
current_step = st.session_state.step
progress_percentage = min(current_step / total_steps * 100, 100)

st.markdown(f"""
<div class="progress-bar">
    <div class="progress-fill" style="width: {progress_percentage}%"></div>
</div>
<p style="text-align: center; margin: 0; font-size: 0.9rem; color: #666;">
    Step {current_step} of {total_steps} - {int(progress_percentage)}% Complete
</p>
""", unsafe_allow_html=True)

# ============== EXIT HANDLING ============== #

def check_exit(user_input):
    """
    Check if user input contains conversation-ending keywords.
    
    Args:
        user_input (str): The user's input text
        
    Returns:
        bool: True if exit keyword detected, False otherwise
    """
    exit_words = ["exit", "quit", "bye", "thanks", "goodbye", "no thanks"]
    return user_input.lower().strip() in exit_words

def graceful_exit():
    """
    Display a graceful exit message thanking the candidate and explaining next steps.
    """
    st.markdown('<div class="step-card">', unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 2])
    with col1:
        st.markdown("""
        <div style="text-align: center; padding: 2rem; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; border-radius: 15px; box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);">
            <h2 style="margin: 0; font-size: 3rem;">👋</h2>
            <h3 style="margin: 0.5rem 0;">Goodbye!</h3>
            <p style="margin: 0; opacity: 0.9;">Thank you for your interest</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        ### Thank you for considering TalentScout!

        We appreciate your interest in our technology positions. Even though you've chosen to end the conversation now, we'd still like to keep you in mind for future opportunities.

        **What happens next?**
        - 📋 Your partial information will be saved for future reference
        - 📧 We'll keep your contact details on file for relevant openings
        - 🎯 If a suitable position becomes available, we'll reach out

        **If you change your mind:**
        - Simply refresh this page to restart the screening process
        - Or contact our recruitment team directly
        """)

        # Show collected information if any
        collected_info = []
        if st.session_state.candidate.get("name"):
            collected_info.append(f"👤 Name: {st.session_state.candidate['name']}")
        if st.session_state.candidate.get("email"):
            collected_info.append(f"📧 Email: {st.session_state.candidate['email']}")
        if st.session_state.candidate.get("phone"):
            collected_info.append(f"📱 Phone: {st.session_state.candidate['phone']}")

        if collected_info:
            st.markdown("**Information collected so far:**")
            for info in collected_info:
                st.markdown(f"- {info}")

    st.markdown("""
    ---
    <div style="text-align: center; padding: 1rem; background: #f8f9fa; border-radius: 10px; margin-top: 1rem;">
        <h4 style="color: #666; margin: 0;">Thank you!</h4>
        <p style="color: #888; margin: 0.5rem 0 0 0;">Feel free to return anytime. 👋</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

# ============== LLM FUNCTION ============== #

def ask_llm(prompt, user_message="", use_fallback=True):
    """
    Generate response using template-based questions or fallback.
    
    Args:
        prompt (str): System prompt for the LLM
        user_message (str): User message to include in the conversation
        use_fallback (bool): Whether to use fallback responses when API fails
        
    Returns:
        str: Response from the LLM or fallback message
    """
    try:
        if USE_TEMPLATE_BASED:
            # Use template-based generation
            if "technical questions" in prompt.lower() and st.session_state.candidate.get("tech_stack"):
                tech_stack = st.session_state.candidate["tech_stack"]
                return generate_questions_from_templates(tech_stack)
            elif "greeting" in prompt.lower():
                greeting = get_time_based_greeting()
                return f"{greeting}! I'm excited to help you prepare for your technical interview. Let's get started!"
            else:
                return "I'm here to help with your interview preparation."
        
        # Fallback if template-based is disabled
        return "Template-based question generation is currently disabled."
        
    except Exception as e:
        if use_fallback:
            return f"❌ Error: Unable to generate response. Using fallback content."
        else:
            return f"❌ Error: {str(e)}"

def get_fallback_response(prompt_type):
    """
    Provide fallback responses when API is unavailable.
    
    Args:
        prompt_type (str): Type of prompt to determine fallback response
        
    Returns:
        str: Pre-written fallback response
    """
    if "greeting" in prompt_type.lower():
        return """Welcome to TalentScout Hiring Assistant! 👋

I'm here to help with your initial candidate screening process. I'll ask you a few questions to gather your information and then generate some technical questions based on your tech stack.

This should only take about 5-10 minutes. Let's get started!"""
    
    elif "technical" in prompt_type.lower():
        return """Based on your tech stack, here are some relevant technical interview questions:

**Question 1:** Can you explain the difference between synchronous and asynchronous programming, and provide an example from your experience?

**Question 2:** How do you approach debugging a complex issue in your codebase? Walk me through your process.

**Question 3:** Describe a challenging technical problem you've solved recently and the steps you took to resolve it.

**Question 4:** How do you stay updated with the latest developments in your field?

**Question 5:** What are your thoughts on code quality and best practices in software development?"""
    
    else:
        return "Thank you for providing that information. Let's continue with the screening process."

def get_fallback_response(step):
    """
    Provide fallback responses when LLM is unavailable.
    
    Args:
        step (int): Current conversation step
        
    Returns:
        str: Fallback greeting message
    """
    fallback_messages = {
        0: "Welcome to TalentScout Hiring Assistant! I'm here to help with your initial screening. Please provide your information so we can assess your suitability for our technology roles.",
        8: """Thank you for providing your information! Based on your tech stack, here are some sample technical questions:

**General Technical Questions:**
1. Can you walk me through your experience with the technologies you mentioned?
2. What challenges have you faced when working with these tools, and how did you overcome them?
3. How do you stay updated with the latest developments in your tech stack?
4. Describe a project where you used these technologies - what was your role and what did you learn?
5. What are your thoughts on best practices and code quality in your area of expertise?"""
    }
    return fallback_messages.get(step, "How can I assist you further?")

# ============== CHAT FLOW ============== #

# STEP 0 – GREETING
if st.session_state.step == 0:
    """Initial greeting and introduction"""
    greeting = ask_llm(greeting_prompt(), use_fallback=True)
    st.success("👋 " + greeting)
    st.info("🤖 **What TalentScout does:** This chatbot collects your information and creates personalized technical interview questions based on your tech stack to help you prepare for job interviews.")
    
    # Add continue button to proceed
    if st.button("Continue", key="continue_greeting"):
        st.session_state.step += 1
        st.rerun()

# STEP 1 – NAME
elif st.session_state.step == 1:
    """Collect candidate's full name"""
    st.markdown("### 👤 Personal Information")
    name = st.text_input("What is your full name?", key="name_input")
    if name:
        if check_exit(name):
            graceful_exit()
            st.stop()
        st.session_state.candidate["name"] = name
        st.success(f"✅ Welcome, {name}!")
        st.session_state.step += 1
        st.rerun()

# STEP 2 – EMAIL
elif st.session_state.step == 2:
    """Collect candidate's email address"""
    st.markdown("### 📧 Contact Information")
    st.info(f"Great! Thanks, {st.session_state.candidate['name']}.")
    email = st.text_input("What is your email address?", key="email_input")
    if email:
        if check_exit(email):
            graceful_exit()
            st.stop()
        st.session_state.candidate["email"] = email
        st.success("✅ Email recorded!")
        st.session_state.step += 1
        st.rerun()

# STEP 3 – PHONE
elif st.session_state.step == 3:
    """Collect candidate's phone number"""
    st.markdown("### 📱 Contact Information")
    phone = st.text_input("What is your phone number?", key="phone_input")
    if phone:
        if check_exit(phone):
            graceful_exit()
            st.stop()
        st.session_state.candidate["phone"] = phone
        st.success("✅ Phone number recorded!")
        st.session_state.step += 1
        st.rerun()

# STEP 4 – EXPERIENCE
elif st.session_state.step == 4:
    """Collect years of professional experience"""
    st.markdown("### 💼 Professional Experience")
    exp = st.text_input("How many years of experience do you have?", key="exp_input")
    if exp:
        if check_exit(exp):
            graceful_exit()
            st.stop()
        st.session_state.candidate["experience"] = exp
        st.success(f"✅ {exp} years of experience recorded!")
        st.session_state.step += 1
        st.rerun()

# STEP 5 – ROLE
elif st.session_state.step == 5:
    """Collect desired position(s)"""
    st.markdown("### 🎯 Career Goals")
    role = st.text_input("What position(s) are you applying for?", key="role_input")
    if role:
        if check_exit(role):
            graceful_exit()
            st.stop()
        st.session_state.candidate["role"] = role
        st.success(f"✅ Position: {role}")
        st.session_state.step += 1
        st.rerun()

# STEP 6 – LOCATION
elif st.session_state.step == 6:
    """Collect current location"""
    st.markdown("### 📍 Location")
    location = st.text_input("What is your current location?", key="location_input")
    if location:
        if check_exit(location):
            graceful_exit()
            st.stop()
        st.session_state.candidate["location"] = location
        st.success(f"✅ Location: {location}")
        st.session_state.step += 1
        st.rerun()

# STEP 7 – TECH STACK
elif st.session_state.step == 7:
    """Collect technical skills and tech stack"""
    st.markdown("### 🧑‍💻 Technical Skills")
    tech = st.text_area(
        "Please list your tech stack (languages, frameworks, tools):",
        help="Example: Python, Django, PostgreSQL, AWS, Docker",
        key="tech_input"
    )
    if tech:
        if check_exit(tech):
            graceful_exit()
            st.stop()
        st.session_state.candidate["tech_stack"] = tech
        st.success("✅ Tech stack recorded!")
        st.session_state.step += 1
        st.rerun()

# STEP 8 – GENERATE TECHNICAL QUESTIONS
elif st.session_state.step == 8:
    """Generate personalized technical interview questions"""
    st.markdown("### 🔧 Technical Interview Questions")
    
    # Display tech stack as badges
    tech_stack = st.session_state.candidate['tech_stack']
    st.markdown(f"**Your Tech Stack:** {tech_stack}")
    
    prompt = technical_question_prompt(
        st.session_state.candidate["role"],
        st.session_state.candidate["experience"],
        st.session_state.candidate["tech_stack"]
    )

    questions = ask_llm(prompt, use_fallback=True)
    
    if questions.startswith("❌"):
        # Fallback if API fails
        st.warning(questions)
        questions = get_fallback_response(8)
    
    # Parse and display questions beautifully
    question_lines = questions.split('\n')
    question_count = 0
    
    for line in question_lines:
        if line.strip() and (line[0].isdigit() and line[1] in ['.', ')']):
            question_count += 1
            question_text = line.split('.', 1)[1].strip() if '.' in line else line.split(')', 1)[1].strip()
            st.markdown(f"""
<div class="question-box">
    <strong>Question {question_count}:</strong> {question_text}
</div>
""", unsafe_allow_html=True)
    
    if question_count > 0:
        st.success("Thank you!")
    
    st.session_state.step += 1


# STEP 9 – END CONVERSATION
elif st.session_state.step == 9:
    """Display final message and closing"""

    col1, col2 = st.columns([1, 2])
    with col1:
        st.markdown("""
        <div class="completion-card">
            <h2 style="margin: 0; font-size: 3rem;">🎉</h2>
            <h3 style="margin: 0.5rem 0;">Complete!</h3>
            <p style="margin: 0; opacity: 0.9;">Screening Finished</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        ### Thank you for completing the TalentScout initial screening!

        **What happens next?**
        - 📋 Our recruitment team will review your profile within 48 hours
        - 📞 We will contact you via email or phone regarding next steps
        - 🎯 Selected candidates will be invited for technical interviews

        **Your Information Summary:**
        """)

        # Display summary with better formatting
        summary_data = {
            "👤 Name": st.session_state.candidate["name"],
            "📧 Email": st.session_state.candidate["email"][:3] + "***@***",  # Partial masking
            "💼 Experience": st.session_state.candidate["experience"] + " years",
            "🎯 Position": st.session_state.candidate["role"],
            "📍 Location": st.session_state.candidate["location"],
            "🧑‍💻 Tech Stack": st.session_state.candidate["tech_stack"]
        }

        # Create a nice table
        st.table(summary_data)

    st.markdown("""
    ---
    <div style="text-align: center; padding: 1rem; background: #f8f9fa; border-radius: 10px; margin-top: 1rem;">
        <h4 style="color: #666; margin: 0;">Thank you!</h4>
        <p style="color: #888; margin: 0.5rem 0 0 0;">Have a great day! 👋</p>
    </div>
    """, unsafe_allow_html=True)


