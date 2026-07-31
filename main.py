import streamlit as st
import requests
st.title("Class Forum")
st.header("All class comments")

BASE_URL="https://ai-edu.sillykeungvalley.tech/api/v1/applications"
COMMENTS_URL=f"{BASE_URL}/comments"
response=requests.get(COMMENTS_URL)
response.raise_for_status()
response_body=response.json()
comments=response_body["comments"]

left_column,right_column = st.columns(2)
with left_column:
    st.header("Leave a comment")
    with st.form("comment_form"):
        name = st.text_input("Your name")
        passcode=st.text_input("Your passcode", type="password")
        message= st.text_area("Your comment")
        submitted=st.form_submit_button("post comment")
        if submitted requests_body={
            "name":
        }
with right_column:
    st.header("all class comments")
    response=requests.post(message,timeout=10)
     
    
    
    for comment in comments:
    st.subheader(comment["name"])
    st.subheader(comment["message"])
    st.divider()

