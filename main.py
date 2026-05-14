import streamlit as st

st.text("This quiz will verify your identification to proceed to site ")

score = 0

question1 = st.text_input("What's your favorite board game color?")
question2 = st.selectbox("What are you? (select from multiple choices)",["Alien","Chef","Doctor","Lawyer","construction worker"])
question3 = st.selectbox("What's your favorite show?",["Tom & Jerry","The Bear","Simpsons","Friends","All or Nothing: Arsenal"])
question4 = st.text_input("Who do you cheer for in the NHL?")
results = st.button("Submit Answer")

if results:
    if question1 == "Red":
        score+=1
    if question2 == "Doctor":
        score+=1
    if question3 == "Friends":
        score+=1
    if question4 == "Oilers":
        score+=1
    if score == 4:
        st.success("Access granted. You may proceed to site.")
        st.link_button("CLICK HERE", "https://tothebestparents.my.canva.site/kalegift/mom")