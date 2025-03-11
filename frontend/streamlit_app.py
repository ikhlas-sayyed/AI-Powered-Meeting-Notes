import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.title("AI-powered meeting notes")

# Upload file
uploaded_file = st.file_uploader("upload meeting recording", type=["mp3", "wav", "m4a"])
if uploaded_file:
    files = {"file": (uploaded_file.name, uploaded_file, "audio/mpeg")}
    with st.spinner("processing..."):
        response = requests.post(f"{API_URL}/upload/", files=files)
        if response.status_code == 200:
            data = response.json()
            st.subheader("transcript")
            st.text_area("transcript", data["transcript"], height=200)
            
            st.subheader("summary")
            st.text_area("summary", data["summary"], height=150)
            
            st.subheader("action Items")
            st.text_area("action Items", '\n'.join(data["action_items"]), height=150)
        else:
            st.error("err processing file.")


st.subheader("search past Meetings")
query = st.text_input("Enter search query")
if query:
    response = requests.get(f"{API_URL}/search/", params={"query": query})
    if response.status_code == 200:
        results = response.json()["results"]
        for r in results:
            st.write(f"**meeting id:** {r[0]} | **file:** {r[1]}")
            st.write(f"summary: {r[2]}")
    else:
        st.error("err searching meetings.")
