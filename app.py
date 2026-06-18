import streamlit as st
import pandas as pd
import plotly.express as px

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="Footyball",
    page_icon="⚽",
    layout="wide"
)

# --------------------------------------------------
# DARK THEME STYLING
# --------------------------------------------------

st.markdown("""
<style>

.stApp {
    background-color: #0E1117;
    color: white;
}

h1,h2,h3,h4,h5,h6,p,label {
    color: white !important;
}

[data-testid="stMetricValue"] {
    font-size: 30px;
}

[data-testid="stMetricLabel"] {
    font-size: 16px;
}

</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

df = pd.read_csv("data/results.csv")

# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.title("⚽ Footyball")

st.markdown("""
Welcome to the Football Analytics Platform.

Use the sidebar to navigate between:

- ⚽ Match Predictor
- 📊 Team Analytics
- 🏆 World Cup Insights
""")

st.markdown("---")

# --------------------------------------------------
# KPI CARDS
# --------------------------------------------------

total_matches = len(df)

total_teams = len(
    set(df["home_team"]).union(
        set(df["away_team"])
    )
)

total_tournaments = df["tournament"].nunique()

total_countries = df["country"].nunique()

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "🏟 Total Matches",
        f"{total_matches:,}"
    )

with col2:
    st.metric(
        "⚽ Teams",
        total_teams
    )

with col3:
    st.metric(
        "🏆 Tournaments",
        total_tournaments
    )

with col4:
    st.metric(
        "🌍 Countries",
        total_countries
    )

st.markdown("---")

# --------------------------------------------------
# TOP TEAMS CHART
# --------------------------------------------------

st.subheader("🔥 Top 10 Teams by Matches Played")

team_counts = (
    pd.concat(
        [df["home_team"], df["away_team"]]
    )
    .value_counts()
    .head(10)
    .reset_index()
)

team_counts.columns = [
    "Team",
    "Matches"
]

fig = px.bar(
    team_counts,
    x="Team",
    y="Matches",
    title="Most Active International Teams"
)

fig.update_layout(
    template="plotly_dark",
    height=500
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# --------------------------------------------------
# TOURNAMENT DISTRIBUTION
# --------------------------------------------------

st.subheader("🏆 Tournament Distribution")

top_tournaments = (
    df["tournament"]
    .value_counts()
    .head(10)
    .reset_index()
)

top_tournaments.columns = [
    "Tournament",
    "Matches"
]

fig2 = px.pie(
    top_tournaments,
    names="Tournament",
    values="Matches",
    hole=0.5,
    title="Top Tournament Distribution"
)

fig2.update_layout(
    template="plotly_dark",
    height=500
)

st.plotly_chart(
    fig2,
    use_container_width=True
)

# --------------------------------------------------
# DATASET INFO
# --------------------------------------------------

st.markdown("---")

st.subheader("📈 Dataset Overview")

col1, col2 = st.columns(2)

with col1:

    st.info(f"""
    Dataset Records: {len(df):,}

    Date Range:
    {df['date'].min()} ➜ {df['date'].max()}
    """)

with col2:

    st.success("""
    Features Included

    ✅ Match Predictor

    ✅ Team Analytics

    ✅ World Cup Insights

    ✅ Interactive Visualizations
    """)

st.markdown("---")

st.caption(
    "Built with Streamlit • Plotly • Scikit-Learn"
)