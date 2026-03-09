import streamlit as st
import pandas as pd
import altair as alt

# -----------------------------
# Page setup
# -----------------------------
st.set_page_config(page_title="Interactive Resume - Lindsey Lei", page_icon="📄", layout="wide")

# -----------------------------
# Header
# -----------------------------
st.title("Lindsey Lei — Interactive Resume")
st.caption("Master of Management Analytics (MMA) Candidate | Rotman School of Management, University of Toronto")

colA, colB, colC = st.columns([1.2, 1, 1])
with colA:
    st.write("**Location:** Toronto, Canada")
    st.write("**Interests:** Analytics, AI Product/Strategy, Marketing Analytics, Experimentation")
with colB:
    st.write("**Email:** lindsey.lei@rotman.utoronto.ca")
    st.write("**LinkedIn:** linkedin.com/in/lindseylei")
with colC:
    st.write("**GitHub:** github.com/lindseylei")
    st.write("**Portfolio:** lindseylei.github.io")
st.divider()

# -----------------------------
# Sidebar controls (Widgets)
# -----------------------------
st.sidebar.header("Controls")

# Widget 1: Select section
section = st.sidebar.selectbox(
    "Jump to a section",
    ["Overview", "Experience", "Projects", "Skills", "Education"]
)

# Widget 2: Slider to filter experiences by minimum year
min_year = st.sidebar.slider("Show experiences from year >=", 2020, 2026, 2024)

# Widget 3: Checkbox to show/hide details
show_details = st.sidebar.checkbox("Show bullet-point details", value=True)

# Widget 4 (extra): multiselect to filter by tags
tag_filter = st.sidebar.multiselect(
    "Filter by tags",
    ["Analytics", "Marketing", "AI/ML", "Product", "Experimentation", "Leadership"],
    default=["Analytics", "AI/ML", "Product"]
)

# -----------------------------
# Data (edit this to personalize)
# -----------------------------
experience_data = [
    {
        "Year": 2024,
        "Company": "ISWAD (Ottawa, Canada)",
        "Role": "Marketing & Business Development Intern",
        "Tags": ["Marketing", "Product", "Analytics"],
        "Highlights": [
            "Led market segmentation and competitive landscape analysis for an AI-driven product.",
            "Translated strategy into MVP feature priorities and investor-facing narratives.",
            "Supported positioning & go-to-market recommendations with SWOT and feasibility checks."
        ]
    },
    {
        "Year": 2025,
        "Company": "Nemo Language Learning (Internship)",
        "Role": "AI App Marketing / Growth Intern",
        "Tags": ["Marketing", "Experimentation", "Analytics"],
        "Highlights": [
            "Designed content and campaign experiments to improve acquisition and retention.",
            "Interpreted funnel metrics and proposed iterative growth hypotheses.",
            "Worked cross-functionally to align product messaging with user needs."
        ]
    },
    {
        "Year": 2026,
        "Company": "TSSA Practicum (Rotman)",
        "Role": "Marketing Analytics / Product Analytics Lead",
        "Tags": ["AI/ML", "Analytics", "Product"],
        "Highlights": [
            "Built risk-based predictive modeling pipeline (LogReg, LightGBM) with explainability.",
            "Created 'attention indicators' and maintenance gap features across multi-table data.",
            "Communicated model insights and operational recommendations to stakeholders."
        ]
    },
    {
        "Year": 2026,
        "Company": "TPS CityOps Studio (Case Competition)",
        "Role": "Data Science / Strategy (1st Place)",
        "Tags": ["Analytics", "Experimentation", "Leadership"],
        "Highlights": [
            "Developed event-day safety risk scoring for transit hubs using ML + evaluation strategy.",
            "Presented recommendation framework to stakeholders, focusing on deployment decisions.",
            "Won 1st place; prepared executive story and Q&A for final presentation."
        ]
    },
]

education_data = [
    {"School": "University of Toronto — Rotman School of Management", "Program": "Master of Management Analytics (MMA)", "Year": "2025–2026"},
    {"School": "Undergraduate (Your School)", "Program": "Philosophy / Marketing / Analytics (edit)", "Year": "YYYY–YYYY"},
]

skills_data = [
    {"Skill": "Python", "Level": 8, "Category": "Analytics"},
    {"Skill": "SQL", "Level": 8, "Category": "Analytics"},
    {"Skill": "Experimentation / A/B Testing", "Level": 7, "Category": "Experimentation"},
    {"Skill": "Machine Learning (LightGBM, Sklearn)", "Level": 7, "Category": "AI/ML"},
    {"Skill": "Product Strategy", "Level": 7, "Category": "Product"},
    {"Skill": "Marketing Analytics", "Level": 8, "Category": "Marketing"},
    {"Skill": "Data Visualization (Altair/Plotly)", "Level": 7, "Category": "Analytics"},
    {"Skill": "Communication & Storytelling", "Level": 8, "Category": "Leadership"},
]

projects_data = [
    {"Project": "Risk-based Elevator Inspection (TSSA)", "Year": 2026, "Tag": "AI/ML", "What": "Predictive modeling + explainability for operational prioritization."},
    {"Project": "Transit Safety Risk Scoring (TPS CityOps)", "Year": 2026, "Tag": "Analytics", "What": "Event-day risk scoring, deployment recommendations, evaluation plan."},
    {"Project": "AML Clustering & Anomaly Detection (Competition)", "Year": 2026, "Tag": "AI/ML", "What": "Unsupervised segmentation + supervised risk modeling approach."},
]

# Convert to DataFrames for tables/charts
exp_rows = []
for e in experience_data:
    exp_rows.append({
        "Year": e["Year"],
        "Company": e["Company"],
        "Role": e["Role"],
        "Tags": ", ".join(e["Tags"])
    })
exp_df = pd.DataFrame(exp_rows)

edu_df = pd.DataFrame(education_data)
skills_df = pd.DataFrame(skills_data)
proj_df = pd.DataFrame(projects_data)

# -----------------------------
# Helpers
# -----------------------------
def tag_match(row_tags, selected_tags):
    if not selected_tags:
        return True
    return any(t in row_tags for t in selected_tags)

def render_experience():
    st.subheader("Experience")
    filtered = [e for e in experience_data if e["Year"] >= min_year and tag_match(e["Tags"], tag_filter)]
    if not filtered:
        st.info("No experiences match your filters. Try adjusting the year slider or tags.")
        return

    for e in sorted(filtered, key=lambda x: x["Year"], reverse=True):
        st.markdown(f"### {e['Role']} — {e['Company']} ({e['Year']})")
        st.caption("Tags: " + ", ".join(e["Tags"]))
        if show_details:
            for h in e["Highlights"]:
                st.write(f"- {h}")
        st.write("")

    st.markdown("#### Experience Table")
    st.dataframe(exp_df[exp_df["Year"] >= min_year], use_container_width=True)

def render_projects():
    st.subheader("Projects")
    filtered_proj = proj_df[proj_df["Year"] >= min_year]
    st.dataframe(filtered_proj, use_container_width=True)

    st.markdown("#### Project Timeline (Chart)")
    timeline = alt.Chart(filtered_proj).mark_circle(size=140).encode(
        x=alt.X("Year:O", title="Year"),
        y=alt.Y("Project:N", sort="-x", title=None),
        tooltip=["Project", "Year", "Tag", "What"]
    ).properties(height=220)
    st.altair_chart(timeline, use_container_width=True)

def render_skills():
    st.subheader("Skills")

    # Widget on page: select category (additional interactivity)
    categories = ["All"] + sorted(skills_df["Category"].unique().tolist())
    cat = st.selectbox("Skill category", categories, index=0)

    # Widget on page: slider for minimum level
    min_level = st.slider("Minimum proficiency level", 1, 10, 6)

    filtered_skills = skills_df.copy()
    if cat != "All":
        filtered_skills = filtered_skills[filtered_skills["Category"] == cat]
    filtered_skills = filtered_skills[filtered_skills["Level"] >= min_level]

    st.markdown("#### Skills Table")
    st.table(filtered_skills.sort_values(["Category", "Level"], ascending=[True, False]))

    st.markdown("#### Skills Proficiency (Chart)")
    chart = alt.Chart(filtered_skills).mark_bar().encode(
        x=alt.X("Level:Q", title="Proficiency (1–10)"),
        y=alt.Y("Skill:N", sort="-x"),
        tooltip=["Skill", "Level", "Category"]
    ).properties(height=320)
    st.altair_chart(chart, use_container_width=True)

def render_education():
    st.subheader("Education")
    st.table(edu_df)

def render_overview():
    st.subheader("Overview")
    st.write(
        "This is an interactive resume built with Streamlit. Use the sidebar filters to customize what you see. "
        "You can filter experiences by year and tags, and explore skills with interactive controls."
    )
    st.markdown("#### Quick Snapshot")
    c1, c2, c3 = st.columns(3)
    c1.metric("Years Shown (min)", min_year)
    c2.metric("Selected Tags", len(tag_filter))
    c3.metric("Skill Entries", len(skills_df))

    st.markdown("#### Highlights")
    st.write("- MMA candidate at Rotman (UofT), focusing on analytics for strategy and product decisions.")
    st.write("- Experience across marketing analytics, AI/ML modeling, and stakeholder storytelling.")
    st.write("- Interested in roles: Product Analyst, AI PM, Strategy/Analytics, Marketing Analytics.")

# -----------------------------
# Render selected section
# -----------------------------
if section == "Overview":
    render_overview()
elif section == "Experience":
    render_experience()
elif section == "Projects":
    render_projects()
elif section == "Skills":
    render_skills()
elif section == "Education":
    render_education()
