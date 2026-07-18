import streamlit as st
import pickle
import joblib
import sklearn
import nltk
import pandas as pd

#----------- title ----------------------------------
st.set_page_config(
    page_title="Movie Recommendation System",
    page_icon="🎬",
    layout="centered"
)

st.title("Movie Recommendation System")
st.caption("Similarity Based Recommendation Engine")
st.caption("Discover movies similar to your favorites using a Content-Based Recommendation Engine.")

st.divider()




# ------- Loading movies name for drop down menu------------------
with open('movies.pickle','rb') as m:
    movies = pickle.load(m)

movie_names = movies['title'].values


# ------------------------------------------------------------------------------------
similarity = joblib.load('Similarities.joblib')

# final recommed function
def recommend(movie_selected):
    movie_index = movies[movies['title']==movie_selected].index[0]

    recommendation = similarity[movie_index]

    movie_list = sorted(enumerate(recommendation),  reverse = True, key=lambda x:x[1])[1:6]  

    recommended_movies = []
    for i in movie_list:
       recommended_movies.append(movies.iloc[i[0]].title)
    
    return recommended_movies


#---------------------- Drop down menu for movie name-------------
movie_selected = st.selectbox("Enter the Movie Name", movie_names)

if st.button("Recommed"):
    r= recommend(movie_selected)

    st.write("The Recommended Movies are")

    for i in r:
        st.write(i)








# ------------------------------ SIDE BAR----------------------
with st.sidebar:

    st.header("ℹ️ About")

    st.write(
        """
        This application recommends movies similar to your favorite movies using a
        **Content-Based Recommendation System**.

        It analyzes movie features and finds the most similar titles based on the
        precomputed similarity matrix.
        """
    )

    st.divider()

    st.subheader("🛠️ Technologies Used")

    st.markdown("""
    - Python
    - Streamlit
    - Scikit-learn
    - Joblib
    - Pickle
    """)

    st.divider()

    st.subheader("👨‍💻 Developer")

    st.write("**Dhruv Gupta**")

    st.link_button(
        "🌐 GitHub",
        "https://github.com/dhruvg308",
        use_container_width=True,
    )

    st.link_button(
        "💼 LinkedIn",
        "https://www.linkedin.com/in/dhruvg308/",
        use_container_width=True,
    )

    st.divider()

    st.caption("Made with ❤️ using Streamlit")


