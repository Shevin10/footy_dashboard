import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="Team Analytics",
    page_icon="📊",
    layout="wide"
)

# --------------------------------------------------
# DARK THEME
# --------------------------------------------------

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

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

df = pd.read_csv("data/results.csv")

# --------------------------------------------------
# TITLE
# --------------------------------------------------

st.title("📊 Team Analytics")

st.markdown(
"""
Analyze team performance across international football history.
"""
)

st.markdown("---")

# --------------------------------------------------
# TEAM SELECTOR
# --------------------------------------------------

team = st.selectbox(
    "Select Team",
    sorted(df["home_team"].unique())
)

# --------------------------------------------------
# TEAM MATCHES
# --------------------------------------------------

matches = df[
    (df["home_team"] == team)
    |
    (df["away_team"] == team)
]

# --------------------------------------------------
# STATS
# --------------------------------------------------

matches_played = len(matches)

wins = 0
draws = 0
losses = 0

goals_scored = 0
goals_conceded = 0

for _, row in matches.iterrows():

    if row["home_team"] == team:

        goals_scored += row["home_score"]
        goals_conceded += row["away_score"]

        if row["home_score"] > row["away_score"]:
            wins += 1

        elif row["home_score"] == row["away_score"]:
            draws += 1

        else:
            losses += 1

    else:

        goals_scored += row["away_score"]
        goals_conceded += row["home_score"]

        if row["away_score"] > row["home_score"]:
            wins += 1

        elif row["away_score"] == row["home_score"]:
            draws += 1

        else:
            losses += 1

win_percentage = (
    wins / matches_played * 100
    if matches_played > 0
    else 0
)

goal_difference = goals_scored - goals_conceded

# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown(f"# 🏆 {team}")

# --------------------------------------------------
# KPI CARDS
# --------------------------------------------------

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "🏟 Matches",
    matches_played
)

col2.metric(
    "🏆 Wins",
    wins
)

col3.metric(
    "📈 Win %",
    f"{win_percentage:.2f}%"
)

col4.metric(
    "⚽ Goals",
    goals_scored
)

st.markdown("---")

# --------------------------------------------------
# TABS
# --------------------------------------------------

tab1, tab2, tab3 = st.tabs(
[
    "📊 Overview",
    "⚽ Goals",
    "🕒 Recent Matches"
]
)

# ==================================================
# OVERVIEW TAB
# ==================================================

with tab1:

    left, right = st.columns(2)

    with left:

        gauge = go.Figure(
            go.Indicator(
                mode="gauge+number",
                value=win_percentage,
                title={
                    "text":"Win Percentage"
                },
                gauge={
                    "axis":{
                        "range":[0,100]
                    }
                }
            )
        )

        gauge.update_layout(
            template="plotly_dark",
            height=400
        )

        st.plotly_chart(
            gauge,
            use_container_width=True
        )

    with right:

        results_df = pd.DataFrame({
            "Result":[
                "Wins",
                "Draws",
                "Losses"
            ],
            "Count":[
                wins,
                draws,
                losses
            ]
        })

        pie = px.pie(
            results_df,
            names="Result",
            values="Count",
            hole=0.6,
            title="Results Breakdown"
        )

        pie.update_layout(
            template="plotly_dark"
        )

        st.plotly_chart(
            pie,
            use_container_width=True
        )

# ==================================================
# GOALS TAB
# ==================================================

with tab2:

    col1, col2 = st.columns(2)

    with col1:

        goal_df = pd.DataFrame({
            "Category":[
                "Scored",
                "Conceded"
            ],
            "Goals":[
                goals_scored,
                goals_conceded
            ]
        })

        bar = px.bar(
            goal_df,
            x="Category",
            y="Goals",
            title="Goals Comparison"
        )

        bar.update_layout(
            template="plotly_dark"
        )

        st.plotly_chart(
            bar,
            use_container_width=True
        )

    with col2:

        st.metric(
            "Goal Difference",
            goal_difference
        )

        st.metric(
            "Goals Scored",
            goals_scored
        )

        st.metric(
            "Goals Conceded",
            goals_conceded
        )

# ==================================================
# RECENT MATCHES TAB
# ==================================================

with tab3:

    st.subheader(
        "🔥 Last 10 Matches"
    )

    recent_matches = matches.tail(10)

    st.dataframe(
        recent_matches[
            [
                "date",
                "home_team",
                "home_score",
                "away_score",
                "away_team",
                "tournament"
            ]
        ],
        use_container_width=True,
        hide_index=True
    )