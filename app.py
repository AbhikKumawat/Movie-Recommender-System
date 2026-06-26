import streamlit as st
import pickle
import pandas as pd

st.set_page_config(
    page_title="Movie Recommender",
    page_icon="🎬",
    layout="centered"
)

st.markdown("""
<style>

.stApp {
    background-color: #0E1117;
}

.title {
    text-align: center;
    color: white;
    font-size: 48px;
    font-weight: bold;
}

.subtitle {
    text-align: center;
    color: #B0B0B0;
    font-size: 18px;
    margin-bottom: 30px;
}

.movie-card {
    background-color: #1C1F26;
    color: white;
    padding: 15px;
    margin: 10px 0;
    border-radius: 10px;
    border-left: 5px solid #E50914;
    font-size: 18px;
}

</style>
""", unsafe_allow_html=True)

def recommend(movie):
    movies_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movies_index]

    movies_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommended_movies = []

    for i in movies_list:
        recommended_movies.append(movies.iloc[i[0]].title)

    return recommended_movies

m_list = pickle.load(open('movies_dict.pkl', 'rb'))
movies = pd.DataFrame(m_list)

similarity = pickle.load(open('similarity (1).pkl', 'rb'))

st.markdown("<div class='title'>🎬 Movie Recommender System</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Discover movies similar to your favourites.</div>", unsafe_allow_html=True)

selected_movie_name = st.selectbox(
    "Choose a Movie",
    movies['title'].values
)

if st.button("Recommend 🎥"):

    with st.spinner("Finding similar movies..."):
        recommendation = recommend(selected_movie_name)

    st.success("Recommendations Ready!")

    st.write("## ⭐ Recommended Movies")

    for movie in recommendation:
        st.markdown(
            f"<div class='movie-card'>🎬 {movie}</div>",
            unsafe_allow_html=True
        )
