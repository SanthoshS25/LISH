import streamlit as st
import re
from streamlit_webrtc import webrtc_streamer, WebRtcMode, ClientSettings
import requests
import json

def analyze_job_description(job_description):
    # Function to extract key information from a job description
    
    def extract_job_title(description):
        # Assuming job title is in the first line
        job_title = description.split('\n')[0]
        return job_title.strip()
    
    def extract_skills(description):
        # This is a simple example of extracting skills using regular expressions
        skills_pattern = re.compile(r'\bPython\b|\bJava\b|\bSQL\b|\bMachine Learning\b|\bData Analysis\b', re.IGNORECASE)
        skills = skills_pattern.findall(description)
        return list(set([skill.lower() for skill in skills]))
    
    def extract_experience(description):
        # Example pattern to extract years of experience
        experience_pattern = re.compile(r'(\d+)\+?\s*years? of experience', re.IGNORECASE)
        experience_match = experience_pattern.search(description)
        return experience_match.group(1) if experience_match else "Not specified"
    
    job_title = extract_job_title(job_description)
    skills = extract_skills(job_description)
    experience = extract_experience(job_description)
    
    return {
        'job_title': job_title,
        'skills': skills,
        'experience': experience
    }

def generate_questions(job_info):
    questions = []
    
    # Question about the job title
    questions.append(f"What interests you about the position of {job_info['job_title']}?")
    
    # Questions about the skills
    for skill in job_info['skills']:
        questions.append(f"Can you describe your experience with {skill}?")
    
    # Question about the experience
    if job_info['experience'] != "Not specified":
        questions.append(f"How does your experience of {job_info['experience']} years align with the requirements of this job?")
    
    return questions

# Function to evaluate the response using Gemini Pro (assumed API call)
def evaluate_response(response):
    api_url = "https://aistudio.google.com/app/apikey"  # Replace with actual Gemini Pro API endpoint
    api_key = "AIzaSyDFqzTLp-rwHaoU7wW5IBQXWd0VZnYcHZc"  # Replace with your actual API key
    payload = {"response": response}
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}"  # Assuming Bearer token is used
    }
    response = requests.post(api_url, data=json.dumps(payload), headers=headers)
    return response.json()

# Streamlit application
st.title("Job Description Analyzer")

# Input job description
job_description = st.text_area("Paste the job description here:")

if job_description:
    # Analyze the job description
    job_info = analyze_job_description(job_description)
    
    # Generate questions
    questions = generate_questions(job_info)
    
    # Display the results
    st.header("Extracted Information")
    st.write(f"**Job Title:** {job_info['job_title']}")
    st.write(f"**Skills Required:** {', '.join(job_info['skills'])}")
    st.write(f"**Experience Required:** {job_info['experience']} years")
    
    st.header("Generated Questions")
    for i, question in enumerate(questions, 1):
        st.write(f"{i}. {question}")
        
        # Voice input
        st.write("Please answer the question using voice input:")
        webrtc_streamer(key=f"question-{i}", mode=WebRtcMode.SENDONLY, client_settings=ClientSettings(
            rtc_configuration={"iceServers": [{"urls": ["stun:stun.l.google.com:19302"]}]},
            media_stream_constraints={"audio": True, "video": False},
        ))
        
        if st.button(f"Submit Answer for Question {i}"):
            # Collect voice input (pseudo code, replace with actual voice-to-text processing)
            voice_response = "Sample voice response"  # Replace with actual voice input processing
            
            # Evaluate response using Gemini Pro
            evaluation = evaluate_response(voice_response)
            
            st.write(f"Evaluation for Question {i}: {evaluation}")
