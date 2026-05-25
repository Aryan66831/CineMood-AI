import streamlit as st
import random
from recommender import recommend_movies

# Page setup
st.set_page_config(
    page_title="CineMood AI - Movie Recommender",
    page_icon="🎬",
    layout="centered"
)

# Title
st.title("🎭 CineMood AI - Movie Recommender")
st.subheader("Emotion-Based Intelligent Movie Recommender")

st.markdown("---")

# Mood dictionary with emojis
moods = {
    "😊 Happy": "happy",
    "😢 Sad": "sad",
    "🤯 Mind-Blown": "mind-blown",
    "🔥 Excited": "excited",
    "💔 Emotional": "emotional",
    "👻 Scared": "scared",
    "❤️ Romantic": "romantic",
    "😡 Angry": "angry",
    "🧠 Thoughtful": "thoughtful",
    "⚡ Motivated": "motivated"
}

# Background colors for moods
mood_colors = {
    "happy": "#FFD700",
    "sad": "#87CEEB",
    "mind-blown": "#9400D3",
    "excited": "#FF4500",
    "emotional": "#FFB6C1",
    "scared": "#800000",
    "romantic": "#FF69B4",
    "angry": "#DC143C",
    "thoughtful": "#708090",
    "motivated": "#32CD32"
}

# Industry selection
industry = st.selectbox(
    "🎥 Choose Industry",
    ["Bollywood", "Hollywood", "Tollywood", "Kollywood"]
)

# Mood selection
selected_emoji_mood = st.selectbox(
    "💭 How are you feeling today?",
    list(moods.keys())
)

# Convert emoji mood to real mood
selected_mood = moods[selected_emoji_mood]

# Apply dynamic background color
selected_color = mood_colors.get(selected_mood, "#FFFFFF")

st.markdown(
    f"""
    <style>

    .stApp {{
        background: linear-gradient(
            135deg,
            {selected_color},
            #0f172a,
            #111827
        );
        background-size: 400% 400%;
        animation: gradient 15s ease infinite;
        color: white;
    }}

    @keyframes gradient {{
        0% {{
            background-position: 0% 50%;
        }}
        50% {{
            background-position: 100% 50%;
        }}
        100% {{
            background-position: 0% 50%;
        }}
    }}

    .movie-card {{
        background: rgba(255,255,255,0.08);
        backdrop-filter: blur(10px);
        padding: 20px;
        border-radius: 20px;
        margin-top: 15px;
        text-align: center;
        color: white;
        font-size: 22px;
        font-weight: bold;
        box-shadow: 0 8px 32px rgba(0,0,0,0.3);
        transition: 0.3s;
    }}

    .movie-card:hover {{
        transform: scale(1.05);
        box-shadow: 0 10px 40px rgba(255,255,255,0.3);
    }}

    </style>
    """,
    unsafe_allow_html=True
)
st.sidebar.title("🎛️ CineMood Controls")

movie_night = st.sidebar.checkbox("🍿 Movie Night Mode")

if movie_night:
    st.sidebar.success("Movie Night Activated ✨")

volume = st.sidebar.slider(
    "🎵 Excitement Level",
    1,
    10,
    5
)

# AI message
st.info("🤖 Tell me your mood and I will find perfect movies for you 🍿")

if st.button("🎲 Surprise Me"):

    random_mood = random.choice(list(moods.values()))

    recommendations = recommend_movies(random_mood, industry)

    st.write(f"## 🎭 Surprise Mood: {random_mood}")

    for movie in recommendations:

        st.markdown(
            f"""
            <div class="movie-card">
                🎬 {movie}
            </div>
            """,
            unsafe_allow_html=True
        )
# Recommendation button
if st.button("✨ Recommend Movies"):

    recommendations = recommend_movies(selected_mood, industry)

    st.write(f"## 🎬 Movies for your mood: {selected_mood}")

    if recommendations:

        for movie in recommendations:

            st.markdown(
                f"""
    
                <div class="movie-card">
                     🎬 {movie}
                </div>
             """,
             unsafe_allow_html=True
)
        
    else:
        st.warning("No movies found for this mood.")