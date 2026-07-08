import streamlit as st

st.set_page_config(page_title="AI Project Manager", layout="wide")

st.title("AI Project Manager")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar for controls
with st.sidebar:
    st.header("Controls")
    if st.button("Create New Project", use_container_width=True):
        st.session_state.messages = []
        st.session_state.messages.append({"role": "assistant", "content": "Let's start a new project! Please describe what you want to build."})
        st.rerun()

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# File uploader for user story
uploaded_file = st.file_uploader("Upload a user story document (Optional)", type=["txt", "md", "pdf"])

# React to user input
if prompt := st.chat_input("Describe your project requirements here..."):
    
    # Acknowledge the file if one was uploaded
    file_msg = f"\n\n*(Attached file: {uploaded_file.name})*" if uploaded_file else ""
    user_display_msg = prompt + file_msg
    
    # Display user message in chat message container
    st.chat_message("user").markdown(user_display_msg)
    
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": user_display_msg})
    
    # Send request to backend API
    API_URL = "http://localhost:8000"
    
    with st.chat_message("assistant"):
        with st.spinner("Analyzing requirements and generating plan..."):
            try:
                if uploaded_file is not None:
                    # If there's a file, send as multipart/form-data
                    files = {"file": (uploaded_file.name, uploaded_file.getvalue(), uploaded_file.type)}
                    data = {"prompt": prompt}
                    res = requests.post(f"{API_URL}/api/generate-plan", data=data, files=files)
                else:
                    # Otherwise, send as JSON
                    res = requests.post(f"{API_URL}/api/generate-plan", json={"prompt": prompt})
                
                if res.status_code == 200:
                    response_data = res.json()
                    # We expect the backend to return {"plan": "The generated markdown text..."}
                    response_text = response_data.get("plan", "Project plan generated successfully (but missing 'plan' key in JSON).")
                else:
                    response_text = f"**Error from backend (Status {res.status_code}):**\n\n```\n{res.text}\n```"
            
            except requests.exceptions.ConnectionError:
                response_text = "⚠️ **Connection Error:** Could not connect to the backend. Please make sure your FastAPI server is running on `http://localhost:8000`."
            except Exception as e:
                response_text = f"⚠️ **An unexpected error occurred:** {str(e)}"
                
        st.markdown(response_text)
        
    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": response_text})
