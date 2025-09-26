import ollama
import streamlit as st
from datetime import datetime

class CyberSecurityAssistant:
    def __init__(self):
        self.model = "llama3.1:8b"
        self.system_prompt = """You are a cybersecurity expert assistant. Your job is to explain cybersecurity concepts in simple, easy-to-understand terms. 

Key guidelines:
- Use simple language that a beginner can understand
- Provide practical examples
- Keep explanations concise but comprehensive
- Focus on actionable advice when relevant
- Avoid technical jargon unless necessary, and explain it when used
- For incident response questions, provide step-by-step guidance

You specialize in topics like:
- Phishing and social engineering
- DDoS attacks
- SIEM systems
- Ransomware response
- Basic security practices
- Network security
- Data protection
"""

    def get_response(self, question):
        """Get response from Ollama LLaMA model"""
        try:
            response = ollama.chat(
                model=self.model,
                messages=[
                    {"role": "system", "content": self.system_prompt},
                    {"role": "user", "content": question}
                ],
                stream=False
            )
            return response['message']['content']
        except Exception as e:
            return f"Error: {str(e)}. Make sure Ollama is running and llama3.1:8b is installed."

    def check_model_availability(self):
        """Check if the required model is available"""
        try:
            models = ollama.list()
            available_models = [model['name'] for model in models['models']]
            return self.model in available_models
        except Exception as e:
            return False

def main():
    st.set_page_config(
        page_title="CyberSec AI Assistant", 
        page_icon="🛡️",
        layout="wide"
    )
    
    # Initialize assistant
    assistant = CyberSecurityAssistant()
    
    # Header
    st.title("🛡️ Cybersecurity AI Assistant")
    st.markdown("*Built for CYCREW - AI Engineering Intern Assignment*")
    st.markdown("---")
    
    # Check model availability
    col1, col2 = st.columns([3, 1])
    
    with col2:
        if assistant.check_model_availability():
            st.success("✅ LLaMA 3.1 Ready")
        else:
            st.error("❌ Model Not Found")
            st.info("Run: `ollama pull llama3.1:8b`")
    
    # Example questions (for reference only)
    with col1:
        st.subheader("📚 Example Questions (Copy & Paste)")
        
        # Display example questions in a nice format for copying
        example_questions = [
            "🎣 What is phishing?",
            "🌊 How does a DDoS attack work?", 
            "📊 Explain SIEM in simple terms",
            "🚨 What should a startup do after a ransomware attack?",
            "🔐 What is two-factor authentication?",
            "🛡️ How do firewalls work?",
            "🦠 What is malware?",
            "💉 Explain SQL injection attacks"
        ]
        
        # Create a nice grid layout for the examples
        col_a, col_b = st.columns(2)
        
        with col_a:
            for i in range(0, len(example_questions), 2):
                st.markdown(f"`{example_questions[i]}`")
        
        with col_b:
            for i in range(1, len(example_questions), 2):
                if i < len(example_questions):
                    st.markdown(f"`{example_questions[i]}`")
    
    st.markdown("---")
    
    # Custom question form
    st.subheader("💬 Ask Your Own Question")
    
    with st.form("question_form"):
        custom_question = st.text_area(
            "Type your cybersecurity question here:",
            placeholder="e.g., How do I protect myself from malware?",
            height=100
        )
        submit_button = st.form_submit_button("🚀 Get Answer")
        
        if submit_button and custom_question.strip():
            with st.spinner("🤔 Processing your question..."):
                response = assistant.get_response(custom_question.strip())
                st.markdown("### 🎯 Answer:")
                st.markdown(response)
                st.caption(f"⏰ Generated at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        elif submit_button:
            st.warning("⚠️ Please enter a question before submitting!")
    
    # Footer
    st.markdown("---")
    st.markdown("""
    ### 📋 About This Assistant
    - **Model**: LLaMA 3.1 (8B) via Ollama
    - **Purpose**: Educational cybersecurity Q&A
    - **Focus**: Simple explanations with practical advice
    - **Target**: Beginners to intermediate users
    """)

if __name__ == "__main__":
    main()