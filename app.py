import streamlit as st

st.title("communtiy rating box")
left_column, right_column= st.columns(2)
with left_column:

    st.header("leave a rating")
    with st.form("rating_form"):
        name= st.text_input(
            "your name"
        )
        rating=st.slider(
            "rating",
            1,
            5,
            5
        )
        comment=st.text_area(
            "comment"
        )
        submitted=st.form_submit_button(
            "submit rating"
        )
if "ratings" not in st.session st.session.ratings:
    st.session.rating=[]
if submitted:
    new_rating={
        "name":name,
        "rating":rating,
        "comment": comment
        }
with right_column:
    for item in st.session_state.ratings:
        st.subheader(item["name"])
        st.write("⭐"* item["rating"])
        st.write(item["comment"])
        st.divider