# 📊 Childhood Malnutrition Analytics Dashboard

## 📌 Project Overview

This project is an interactive **Childhood Malnutrition Analytics Dashboard** built using **Python, Pandas, Streamlit, and Plotly**.

The dashboard analyzes childhood malnutrition patterns based on region, gender, malnutrition status, age, food security, antenatal care, mother's BMI, exclusive breastfeeding, and meal frequency.

## 🛠️ Tools & Technologies

* Python
* Pandas
* Streamlit
* Plotly
* CSV Dataset
* Data Visualization

## 📂 Dataset

The dashboard uses a cleaned CSV dataset:

```text
cleaned_malnutrition_data.csv
```

The analysis uses variables including:

* Region
* Gender
* Malnutrition Status
* Child Age in Months
* Food Security Status
* ANC Visits
* Mother's BMI
* Exclusive Breastfeeding
* Meal Frequency

## 🎛️ Interactive Filters

The dashboard provides sidebar filters for:

* **Region**
* **Gender**
* **Malnutrition Status**

All dashboard calculations and visualizations update based on the selected filters.

## 📌 KPI Cards

The dashboard displays four main KPIs:

* **Total Children**
* **Malnourished Children**
* **Normal Children**
* **Malnutrition Rate**

The malnutrition rate is calculated as the percentage of children whose malnutrition status is not **Normal**.

## 📈 Dashboard Analysis

### 1. Malnutrition Status Distribution

A bar chart displays the distribution of children across different malnutrition status categories.

### 2. Malnutrition Status by Gender

A bar chart compares malnutrition status across genders using a cross-tabulation of:

* Gender
* Malnutrition Status

### 3. Malnutrition Status by Region

A bar chart compares malnutrition status across different regions.

### 4. Age Group Analysis

Child age in months is grouped into:

* 0–6 Months
* 7–12 Months
* 13–24 Months
* 25–36 Months
* 37–48 Months
* 49–60 Months

A line chart shows the number of children in each age group.

### 5. Food Security Analysis

A bar chart shows the number of children according to their **Food Security Status**.

### 6. Antenatal Care Analysis

ANC visits are grouped into:

* 0 Visits
* 1 Visit
* 2 Visits
* 3 Visits
* 4 Visits
* 5+ Visits

A bar chart displays the number of mothers in each ANC visit category.

### 7. Mother's BMI & Child Malnutrition

Mother's BMI is categorized into:

* Underweight
* Normal
* Overweight
* Obese

A cross-tabulation is used to compare mother's BMI category with child malnutrition status.

### 8. Exclusive Breastfeeding Analysis

A Plotly donut chart shows the distribution of children based on **Exclusive Breastfeeding Status**.

### 9. Meal Frequency Analysis

A Plotly donut chart shows the distribution of children according to **Meal Frequency**.

## 🔄 Dashboard Functionality

The dashboard dynamically:

* Loads the cleaned CSV dataset
* Applies selected sidebar filters
* Recalculates KPIs
* Updates charts based on filtered data
* Displays the number of children included after filtering

## 🎯 Project Objective

The objective of this project is to build an interactive dashboard that helps analyze **childhood malnutrition patterns** and explore how malnutrition status varies across demographic, nutritional, maternal, and food-security-related factors.

## 📁 Project Files

```text
Childhood-Malnutrition-Dashboard/
│
├── app.py
├── cleaned_malnutrition_data.csv
└── README.md
```

## ▶️ How to Run

Install the required libraries:

```bash
pip install streamlit pandas plotly
```

Run the Streamlit application:

```bash
streamlit run app.py
```

The dashboard will open in your web browser.

## 📊 Dashboard Technology

The dashboard was developed using **Streamlit** for the interactive web interface, **Pandas** for data processing and analysis, and **Plotly** for interactive visualizations.
