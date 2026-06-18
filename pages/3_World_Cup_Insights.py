import streamlit as st
import pandas as pd
import plotly.express as px

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="World Cup Insights",
    page_icon="🏆",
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
# WORLD CUP DATA
# --------------------------------------------------

world_cup = df[
    df["tournament"]
    .str.contains(
        "World Cup",
        case=False,
        na=False
    )
]

# --------------------------------------------------
# TITLE
# --------------------------------------------------

st.title("🏆 FIFA World Cup Insights")

st.markdown(
"""
Explore historical FIFA World Cup statistics,
trends and performance insights.
"""
)

st.markdown("---")

# --------------------------------------------------
# KPIs
# --------------------------------------------------

total_matches = len(world_cup)

total_teams = len(
    set(world_cup["home_team"])
    |
    set(world_cup["away_team"])
)

total_goals = (
    world_cup["home_score"].sum()
    +
    world_cup["away_score"].sum()
)

total_countries = world_cup["country"].nunique()

col1,col2,col3,col4 = st.columns(4)

col1.metric(
    "🏟 Matches",
    total_matches
)

col2.metric(
    "⚽ Teams",
    total_teams
)

col3.metric(
    "🥅 Goals",
    total_goals
)

col4.metric(
    "🌍 Host Countries",
    total_countries
)

st.markdown("---")

# --------------------------------------------------
# TABS
# --------------------------------------------------

tab1, tab2, tab3 = st.tabs(
[
    "📊 Top Teams",
    "📈 Trends",
    "🌍 Hosts"
]
)

# ==================================================
# TAB 1 - TOP TEAMS
# ==================================================

with tab1:

    team_counts = (
        pd.concat(
            [
                world_cup["home_team"],
                world_cup["away_team"]
            ]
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
        title="Top 10 World Cup Teams"
    )

    fig.update_layout(
        template="plotly_dark",
        height=500
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# ==================================================
# TAB 2 - TRENDS
# ==================================================

with tab2:

    world_cup["year"] = pd.to_datetime(
        world_cup["date"]
    ).dt.year

    yearly_matches = (
        world_cup.groupby("year")
        .size()
        .reset_index(name="Matches")
    )

    fig = px.line(
        yearly_matches,
        x="year",
        y="Matches",
        title="World Cup Matches Over Time"
    )

    fig.update_layout(
        template="plotly_dark",
        height=500
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# ==================================================
# TAB 3 - HOST COUNTRIES
# ==================================================

with tab3:

    host_counts = (
        world_cup["country"]
        .value_counts()
        .head(10)
        .reset_index()
    )

    host_counts.columns = [
        "Country",
        "Matches"
    ]

    fig = px.bar(
        host_counts,
        x="Country",
        y="Matches",
        title="Top World Cup Host Countries"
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
# GOAL ANALYSIS
# --------------------------------------------------

st.markdown("---")

st.subheader("⚽ Goal Statistics")

goal_df = pd.DataFrame({
    "Category":[
        "Home Goals",
        "Away Goals"
    ],
    "Goals":[
        world_cup["home_score"].sum(),
        world_cup["away_score"].sum()
    ]
})

fig = px.pie(
    goal_df,
    names="Category",
    values="Goals",
    hole=0.6,
    title="Home vs Away Goals"
)

fig.update_layout(
    template="plotly_dark",
    height=500
)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.markdown("---")

st.success(
"""
🏆 World Cup Insights Loaded Successfully

Explore:
• Top Teams
• Historical Trends
• Host Countries
• Goal Statistics
"""
)