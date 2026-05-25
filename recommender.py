import pandas as pd

# Load dataset
movies = pd.read_csv("movies.csv")

# Recommendation function
def recommend_movies(user_mood, industry):

    filtered_movies = movies[
        (movies['mood'] == user_mood) &
        (movies['industry'] == industry)
    ]

    return filtered_movies['title'].tolist()