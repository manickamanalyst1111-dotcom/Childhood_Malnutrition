import streamlit as st
import pandas as pd

# -----------------------------
# PAGE CONFIGURATION
# -----------------------------
st.set_page_config(
    page_title="Childhood Malnutrition Dashboard",
    page_icon="📊",
    layout="wide"
)

# -----------------------------
# LOAD CLEANED DATASET
# -----------------------------
df = pd.read_csv(
    r"C:\Users\ashiv\Downloads\cleaned_malnutrition_data.csv"
)

# -----------------------------
# DASHBOARD TITLE
# -----------------------------
st.title("CHILDHOOD MALNUTRITION ANALYTICS DASHBOARD")

st.markdown(
    "Interactive dashboard for analysing childhood malnutrition patterns."
)

# -----------------------------
# SIDEBAR FILTERS
# -----------------------------
st.sidebar.header("Dashboard Filters")

# Region
regions = ["All"] + sorted(
    df["Region"].dropna().unique().tolist()
)

selected_region = st.sidebar.selectbox(
    "Select Region",
    regions
)

# Gender
genders = ["All"] + sorted(
    df["Gender"].dropna().unique().tolist()
)

selected_gender = st.sidebar.selectbox(
    "Select Gender",
    genders
)

# Malnutrition Status
statuses = ["All"] + sorted(
    df["Malnutrition_Status"].dropna().unique().tolist()
)

selected_status = st.sidebar.selectbox(
    "Select Malnutrition Status",
    statuses
)

# -----------------------------
# APPLY FILTERS
# -----------------------------
filtered_df = df.copy()

if selected_region != "All":
    filtered_df = filtered_df[
        filtered_df["Region"] == selected_region
    ]

if selected_gender != "All":
    filtered_df = filtered_df[
        filtered_df["Gender"] == selected_gender
    ]

if selected_status != "All":
    filtered_df = filtered_df[
        filtered_df["Malnutrition_Status"] == selected_status
    ]

# -----------------------------
# KPI CALCULATIONS
# -----------------------------
total_children = len(filtered_df)

total_malnourished = filtered_df[
    filtered_df["Malnutrition_Status"] != "Normal"
].shape[0]

normal_children = filtered_df[
    filtered_df["Malnutrition_Status"] == "Normal"
].shape[0]

malnutrition_rate = (
    total_malnourished / total_children * 100
    if total_children > 0 else 0
)

# -----------------------------
# KPI CARDS
# -----------------------------
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Total Children",
        f"{total_children:,}"
    )

with col2:
    st.metric(
        "Malnourished Children",
        f"{total_malnourished:,}"
    )

with col3:
    st.metric(
        "Normal Children",
        f"{normal_children:,}"
    )

with col4:
    st.metric(
        "Malnutrition Rate",
        f"{malnutrition_rate:.1f}%"
    )

# -----------------------------
# CHARTS - SIDE BY SIDE
# -----------------------------

chart1, chart2 = st.columns(2)

# Chart 1 - Malnutrition Status
with chart1:
    st.subheader("Malnutrition Status Distribution")

    malnutrition_counts = (
        filtered_df["Malnutrition_Status"]
        .value_counts()
    )

    st.bar_chart(malnutrition_counts)


# -----------------------------
# FILTERED DATA INFORMATION
# -----------------------------
st.write(
    f"Showing {len(filtered_df):,} children based on the selected filters."
)
# -----------------------------
# GENDER ANALYSIS
# -----------------------------

st.subheader("Malnutrition Status by Gender")

gender_data = pd.crosstab(
    filtered_df["Gender"],
    filtered_df["Malnutrition_Status"]
)

st.bar_chart(gender_data)

# -----------------------------
# REGION-WISE MALNUTRITION
# -----------------------------

st.subheader("Malnutrition Status by Region")

region_data = pd.crosstab(
    filtered_df["Region"],
    filtered_df["Malnutrition_Status"]
)

st.bar_chart(region_data)

# -----------------------------
# AGE-WISE MALNUTRITION COUNT
# -----------------------------

st.subheader("Number of Children by Age Group")

age_data = filtered_df.copy()

# Create age groups
age_data["Age_Group"] = pd.cut(
    age_data["Child_Age_Months"],
    bins=[0, 6, 12, 24, 36, 48, 60],
    labels=[
        "0-6 Months",
        "7-12 Months",
        "13-24 Months",
        "25-36 Months",
        "37-48 Months",
        "49-60 Months"
    ],
    include_lowest=True
)

# Count children in each age group
age_counts = (
    age_data["Age_Group"]
    .value_counts()
    .sort_index()
)

st.line_chart(age_counts)

# -----------------------------
# FOOD SECURITY ANALYSIS
# -----------------------------

st.subheader("Children by Food Security Status")

food_security_counts = (
    filtered_df["Food_Security_Status"]
    .value_counts()
)

st.bar_chart(food_security_counts)


# -----------------------------
# ANTENATAL CARE VISITS
# -----------------------------

st.subheader("Number of Mothers by ANC Visits")

anc_data = filtered_df.copy()

# Group ANC visits into meaningful categories
anc_data["ANC_Group"] = pd.cut(
    anc_data["ANC_Visits"],
    bins=[-1, 0, 1, 2, 3, 4, float("inf")],
    labels=[
        "0 Visits",
        "1 Visit",
        "2 Visits",
        "3 Visits",
        "4 Visits",
        "5+ Visits"
    ]
)

# Count mothers in each ANC category
anc_counts = (
    anc_data["ANC_Group"]
    .value_counts()
    .sort_index()
)

st.bar_chart(anc_counts)

# -----------------------------
# MOTHER'S NUTRITION & CHILD MALNUTRITION
# -----------------------------

st.subheader("Mother's BMI Category and Child Malnutrition")

mother_bmi_data = filtered_df.copy()

# Create meaningful BMI categories
mother_bmi_data["Mother_BMI_Category"] = pd.cut(
    mother_bmi_data["Mother_BMI"],
    bins=[0, 18.5, 25, 30, float("inf")],
    labels=[
        "Underweight",
        "Normal",
        "Overweight",
        "Obese"
    ],
    include_lowest=True
)

bmi_malnutrition = pd.crosstab(
    mother_bmi_data["Mother_BMI_Category"],
    mother_bmi_data["Malnutrition_Status"]
)

st.bar_chart(bmi_malnutrition)

# -----------------------------
# EXCLUSIVE BREASTFEEDING
# -----------------------------

import plotly.express as px

st.subheader("Exclusive Breastfeeding Status")

breastfeeding_counts = (
    filtered_df["Exclusive_Breastfeeding"]
    .value_counts()
    .reset_index()
)

breastfeeding_counts.columns = [
    "Breastfeeding_Status",
    "Children"
]

fig = px.pie(
    breastfeeding_counts,
    names="Breastfeeding_Status",
    values="Children",
    hole=0.5,
    title="Children by Exclusive Breastfeeding Status"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# -----------------------------
# MEAL FREQUENCY ANALYSIS
# -----------------------------

import plotly.express as px

st.subheader("Children by Meal Frequency")

meal_counts = (
    filtered_df["Meal_Frequency"]
    .value_counts()
    .reset_index()
)

meal_counts.columns = [
    "Meal_Frequency",
    "Children"
]

fig = px.pie(
    meal_counts,
    names="Meal_Frequency",
    values="Children",
    hole=0.5,
    title="Meal Frequency Distribution"
)

st.plotly_chart(
    fig,
    use_container_width=True
)