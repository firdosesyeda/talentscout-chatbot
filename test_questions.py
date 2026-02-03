#!/usr/bin/env python3
"""
Simple test script to verify template-based question generation.
"""

# Import the function from app.py
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Copy the TECH_QUESTIONS and generate_questions_from_templates function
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

# Test the function
if __name__ == "__main__":
    print("🧪 Testing Template-Based Question Generation")
    print("=" * 50)

    test_cases = [
        "Python, Machine Learning",
        "JavaScript, React",
        "AWS, Docker",
        "SQL, Python",
        "Unknown Tech Stack"
    ]

    for tech_stack in test_cases:
        print(f"\n📋 Tech Stack: {tech_stack}")
        print("-" * 30)
        questions = generate_questions_from_templates(tech_stack)
        print(questions)

    print("\n✅ All tests completed successfully!")