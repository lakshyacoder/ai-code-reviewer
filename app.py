import streamlit as st
import requests

# Page Configuration
st.set_page_config(page_title="AI Code Reviewer", page_icon="💻", layout="wide")

st.title("💻 Simple AI Code Reviewer & Prep Bot")
st.caption("Paste your C, C++, or Python code to check logic, efficiency, and prepare for interviews.")

# Sidebar Selection
language = st.sidebar.selectbox("Select Language", ["Python", "C", "C++"])

# Code Input Field
user_code = st.sidebar.text_area("Paste your code here:", height=300, placeholder="def my_function()...")

# Button to submit
if st.sidebar.button("Analyze Code", type="primary"):
    if not user_code.strip():
        st.error("Please paste some code before analyzing!")
    else:
        with st.spinner("Analyzing code efficiency and logic..."):
            try:
                # Payload matching our FastAPI backend schema
                payload = {"code": user_code, "language": language}
                
                # Send POST request to local FastAPI server
                response = requests.post("http://127.0.0.1:8000/review", json=payload)
                
                if response.status_code == 200:
                    data = response.json()
                    
                    # Layout layout splitting metrics and response 
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.subheader("📊 Complexity Analysis")
                        st.info(f"**Time Complexity:** {data['time_complexity']}")
                        st.warning(f"**Space Complexity:** {data['space_complexity']}")
                        
                        st.subheader("🪲 Bugs & Logic Errors")
                        st.markdown(data['bugs_found'])
                        
                    with col2:
                        st.subheader("💡 Optimized Implementation")
                        st.code(data['optimized_code'], language=language.lower())
                    
                    st.divider()
                    st.subheader("🎯 Technical Interview Prep Question")
                    st.success(data['interview_question'])
                    
                else:
                    st.error(f"Backend Error: {response.text}")
                    
            except requests.exceptions.ConnectionError:
                st.error("Could not connect to backend. Is your FastAPI server running on port 8000?")