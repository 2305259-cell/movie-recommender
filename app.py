import streamlit as st
from recommender import recommend

st.title("Movie Recommendation System 🎬")

movie = st.selectbox("Choose a movie:", ["Avengers", "Iron Man", "Thor", "Titanic", "Notebook"])

if st.button("Recommend"):
    result = recommend(movie)
    st.write("Recommended Movies:")
    for i in result:
        st.write(i)