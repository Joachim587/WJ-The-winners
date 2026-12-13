import streamlit as st
st.image("logo.png",width=200)
st.title("W- THE WINNERS")
st.write("Bienvenu chez Joa! Ici on apprend,on partage,on gagne enseemble.")
if st.button("Messages des ammis"):
    st.success("Salut Joa! C'est ton premier message. Bravo, tu as créé une application!")
if st.button("Mûr Educatif"):
    st.info("Leçon du jour:la loi d'ohm,c'est U=R*I.Tu es un winner, tu peux apprendre!")
if st.button("Parler à l'Assistant"):
    st.warning("Bonjour, je suis l'Assistant de The winners. Demande moi quelque chose.")
    st.write("Win with Joa - The winners")
