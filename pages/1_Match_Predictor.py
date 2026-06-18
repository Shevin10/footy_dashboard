import streamlit as st
import pandas as pd
import joblib

# -----------------------------------
# PAGE CONFIG
# -----------------------------------

st.set_page_config(
    page_title="Match Predictor",
    page_icon="⚽",
    layout="wide"
)

# -----------------------------------
# DARK THEME
# -----------------------------------

st.markdown("""
<style>

.stApp{
    background-color:#0E1117;
}

h1,h2,h3,h4,h5,h6,p,label{
    color:white !important;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------------
# LOAD MODEL
# -----------------------------------

model = joblib.load("football_model.pkl")

home_encoder = joblib.load("home_encoder.pkl")

away_encoder = joblib.load("away_encoder.pkl")

result_encoder = joblib.load("result_encoder.pkl")

df = pd.read_csv("data/results.csv")

# -----------------------------------
# TITLE
# -----------------------------------

st.title("⚽ Match Predictor")

st.markdown("""
Predict international football match outcomes using Machine Learning.
""")

st.markdown("---")

# -----------------------------------
# TEAM SELECTION
# -----------------------------------

col1, col2 = st.columns(2)

with col1:

    home_team = st.selectbox(
        "🏠 Home Team",
        sorted(df["home_team"].unique())
    )

with col2:

    away_team = st.selectbox(
        "✈️ Away Team",
        sorted(df["away_team"].unique())
    )

# -----------------------------------
# PREDICT BUTTON
# -----------------------------------

if home_team == away_team:

    st.warning(
        "Please select different teams."
    )

elif st.button("🚀 Predict Match"):

    home = home_encoder.transform(
        [home_team]
    )[0]

    away = away_encoder.transform(
        [away_team]
    )[0]

    match = pd.DataFrame({
        "home_team_encoded":[home],
        "away_team_encoded":[away]
    })

    prediction = model.predict(match)

    probabilities = model.predict_proba(match)[0]

    result = result_encoder.inverse_transform(
        prediction
    )

    confidence = max(probabilities)

    st.markdown("---")

    # -----------------------------------
    # RESULT
    # -----------------------------------

    st.success(
        f"🏆 Predicted Result: {result[0]}"
    )

    st.metric(
        "🎯 Model Confidence",
        f"{confidence*100:.2f}%"
    )

    st.markdown("---")

    # -----------------------------------
    # PROBABILITY CARDS
    # -----------------------------------

    st.subheader(
        "📊 Match Outcome Probabilities"
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "✈️ Away Win",
        f"{probabilities[0]*100:.2f}%"
    )

    col2.metric(
        "🤝 Draw",
        f"{probabilities[1]*100:.2f}%"
    )

    col3.metric(
        "🏠 Home Win",
        f"{probabilities[2]*100:.2f}%"
    )

    st.markdown("---")

    # -----------------------------------
    # PROGRESS BARS
    # -----------------------------------

    st.write(
        f"✈️ Away Win: {probabilities[0]*100:.2f}%"
    )
    st.progress(float(probabilities[0]))

    st.write(
        f"🤝 Draw: {probabilities[1]*100:.2f}%"
    )
    st.progress(float(probabilities[1]))

    st.write(
        f"🏠 Home Win: {probabilities[2]*100:.2f}%"
    )
    st.progress(float(probabilities[2]))

    st.markdown("---")

    # -----------------------------------
    # SUMMARY
    # -----------------------------------

    st.info(
        f"""
        Prediction: {result[0]}

        Match: {home_team} vs {away_team}

        Confidence: {confidence*100:.2f}%
        """
    )