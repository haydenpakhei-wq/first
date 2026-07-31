import streamlit as st

st.title("echo bot")
user_message= st.chat_input("type a message")

import requests
POE_API_URL="https://api.poe.com/v1/chat/completions"
POE_API_KEY="sk-poe-MjhH3Icmmm2EsGarbnOn0F4Vr20NDXnDd2XCIa3F1LI"
POE_HEADER={"Authorization":f"Bearer {POE_API_KEY}","Content-Type":"application/json"}
requests_body={"model":"Gemini-3.5-Flash","messages":[{"role":"user", 
"content":"Explain GET and POST in one sentence each."}]}
response= requests.post(
   POE_API_URL,
   headers=POE_HEADER,
   json=requests_body,
   timeout=30
 )
st.write(response.json())

response_body=response.json()
reply=response_body["choices"][0]["message"]["content"]
print(reply)


if user_message:

    st.chat_message("user").write(user_message)
    st.chat_message("assistant").write(f"You said: {user_message}")

if "messages" not in st.session_state:
    st.session_state.messages=[]


if user_message:
    st.session_state.messages.append({"role":"user","content":user_message})
    requests_body={"model":"Gemini-3.5-Flash","messages":st.session_state.messages}
    with st.spinner("Thinking.........."):
        ai_response=requests.post (POE_API_URL,headers=POE_HEADER,json=requests_body,timeout=30)
        ai_response.raise_for_status()
    reply=ai_response.json()["choices"][0]["message"]["content"]
    st.session_state.messages.append({"role":"assistant","content": reply})

import requests
POE_API_URL="https://api.poe.com/v1/chat/completions"
POE_API_KEY="sk-poe-MjhH3Icmmm2EsGarbnOn0F4Vr20NDXnDd2XCIa3F1LI"
POE_HEADER={"Authorization":f"Bearer {POE_API_KEY}","Content-Type":"application/json"}
requests_body={"model":"Gemini-3.5-Flash","messages":[{"role":"user", 
"content":"Explain GET and POST in one sentence each."}]}
response= requests.post(
   POE_API_URL,
   headers=POE_HEADER,
   json=requests_body,
   timeout=30
 )
st.write(response.json())

response_body=response.json()
reply=response_body["choices"][0]["message"]["content"]
print(reply)



for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])



