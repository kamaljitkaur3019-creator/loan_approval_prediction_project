import streamlit as st
import pandas as pd
import plotly.express as px
import matplotlib.pyplot as plt
import seaborn as sns


def render_loan_assistant(df):

    st.title("💬 LOAN ANALYSIS ASSISTANT")

    st.write(
        "Ask any question related to the four sections "
        "of the Loan Approval Analysis Dashboard."
    )

    st.divider()

    questions = {

        "🏠 HOME": [
            "What is the project about?",
            "What are the project objectives?",
            "Which technologies are used?",
            "What is the dataset source?"
        ],

        "📂 DATASET": [
            "What is the introduction of this project?",
            "Show the complete dataset",
            "What are the column names?",
            "What are the first five rows?",
            "What are the last five rows?",
            "What is the shape of the dataset?",
            "What are the data types?",
            "Show statistical information",
            "Are there any missing values?",
            "Are there any duplicate values?",
            "Explain data preprocessing"
        ],

        "📊 EDA ANALYSIS": [
            "Show Income Distribution by Loan Status Box Plot",
            "Show Loan Status vs CIBIL Score Box Plot",
            "Explain Distribution of Assets Values?",
            "Show Income Distribution Histogram",
            "Show CIBIL Score Distribution Histogram",
            "Show Education vs Loan Status Graph",
            "Show Self Employed vs Loan Status Graph",
            "Explain Parallel Coordinates Analysis",
            "Explain Education, Loan Status and Employment Sunburst",
            "What does Loan Status Treemap show?",
            "Explain Education Distribution Pie Chart",
            "Show Self Employed Pie Chart",
            "Show Relationship between Income and Loan Amount",
            "Show Correlation Heatmap"
        ],

        "📌 ABOUT": [
            "What is the project conclusion?",
            "What are the key findings?",
            "What is the project summary?",
            "Why did we choose this project?",
            "What is the future scope?",
            "What are the benefits of this project?"
        ]
    }

    all_questions = [
        "Select Your Question:"
    ]

    for section in questions:
        all_questions.extend(questions[section])

    question = st.selectbox(
        "💡 Select Your Question:",
        all_questions
    )

    if st.button("🔍 Get Answer"):

        if question == "Select Your Question:":
            st.warning("Please select a question.")

        else:

            st.divider()
            st.subheader("📖 Answer")

            # HOME SECTION

            if question == "What is the project about?":

                st.write("📁 ABOUT PROJECT")

                st.write("""
                This project is based on the Loan Approval Dataset
                collected from Kaggle.

                The dataset was explored and preprocessed to
                understand its structure and improve data quality.

                Various visualizations, including Box Plot,
                Histogram, Parallel Coordinates, Sunburst,
                Treemap, Pie Chart, Scatter Plot and Heatmap,
                were created to analyze patterns and identify
                important insights related to loan approval.

                This project provides an interactive dashboard
                for analyzing loan approval data.

                Different graphs are used to present the data
                in a clear and easy-to-understand format.

                The dashboard helps users quickly explore
                the dataset and understand important patterns.
                """)

            elif question == "What are the project objectives?":

                st.write("🎯 PROJECT OBJECTIVES")

                st.write("""
                - Analyze the LOAN APPROVAL DATASET USING
                  Python and Streamlit.

                - Perform data exploration and data
                  preprocessing for better data understanding.

                - Visualize key insights through an interactive
                  Streamlit Dashboard.
                """)

            elif question == "Which technologies are used?":

                st.write("🛠️ TECHNOLOGIES USED")

                for tech in [
                    "Python", "Pandas", "NumPy",
                    "Plotly", "Seaborn",
                    "Matplotlib", "Streamlit"
                ]:
                    st.write("•", tech)

            elif question == "What is the dataset source?":

                st.write("""
                DATASET NAME: Loan Approval Prediction Dataset

                SOURCE: Kaggle

                LINK:
                https://www.kaggle.com/datasets/architsharma01/loan-approval-prediction-dataset

                This dataset was collected from Kaggle
                for educational purposes.
                """)

            # DATASET SECTION

            elif question == "What is the introduction of this project?":

                st.write("""
                - The dataset used in this project was collected
                  from Kaggle for educational and analytical purposes.

                - This project analyzes loan approval data to
                  understand the factors that affect loan approval
                  decisions.

                - The dataset includes applicant details such as
                  income, CIBIL score, education, employment status,
                  loan amount, and assets.

                - Different data visualization techniques are used
                  to identify patterns, trends, and relationships
                  in the dataset.

                - The main goal of this project is to gain useful
                  insights from the data and better understand
                  the loan approval process.
                """)

            elif question == "Show the complete dataset":

                st.write("🗂️ COMPLETE LOAN APPROVAL DATASET")
                st.dataframe(df, use_container_width=True)

            elif question == "What are the column names?":

                st.write("🏷️ COLUMN NAMES")
                st.dataframe(
                    pd.DataFrame({"Column Names": df.columns})
                )

                st.write("""
                - Shows the names of all columns present in
                  the dataset.
                - It helps identify the available features
                  used for analysis and visualization.
                """)

            elif question == "What are the first five rows?":

                st.write("🔝 FIRST FIVE ROWS OF DATASET")
                st.dataframe(df.head())

                st.write("""
                - Displays the first five records of the dataset.
                - It provides a quick preview of the data structure
                  and values.
                """)

            elif question == "What are the last five rows?":

                st.write("🔚 LAST FIVE ROWS OF DATASET")
                st.dataframe(df.tail())

                st.write("""
                - Displays the last five records of the dataset.
                - It helps verify the ending entries and
                  overall data consistency.
                """)

            elif question == "What is the shape of the dataset?":

                st.subheader("📐 SHAPE OF DATASET")

                st.write("Rows:", df.shape[0])
                st.write("Columns:", df.shape[1])

                st.write("""
                - Shows the total number of rows and columns
                  in the dataset.
                - It gives an overview of the dataset size
                  and dimensions.
                """)

            elif question == "What are the data types?":

                st.write("🧩 DATA TYPES")

                st.dataframe(
                    df.dtypes.reset_index()
                )

                st.write("""
                - Displays the data type of each column,
                  such as integer, float, or object.
                - It helps understand the format of data
                  before preprocessing and analysis.
                """)

            elif question == "Show statistical information":

                st.write("📉 STATISTICAL INFORMATION")
                st.dataframe(df.describe(include="all"))

                st.write("""
                - Provides statistical summaries such as count,
                  mean, standard deviation, minimum, and
                  maximum values.
                - It helps understand the overall distribution
                  and characteristics of the dataset.
                """)

            elif question == "Are there any missing values?":

                st.write("🚫 MISSING VALUES OF EACH COLUMN")
                st.dataframe(df.isnull().sum())

                st.write("""
                - Displays the number of missing values in each
                  column.
                - It helps identify incomplete data that may
                  require preprocessing.
                - No missing values were found in the original
                  dataset, so no data imputation was required.
                """)

            elif question == "Are there any duplicate values?":

                st.write("♻️ DUPLICATE VALUES")

                st.write(
                    "Duplicate values:",
                    df.duplicated().sum()
                )

                st.write("""
                - Shows the total number of duplicate records
                  in the dataset.
                - It helps detect repeated entries that could
                  affect analysis accuracy.
                - No duplicate values were found in the original
                  dataset, so no duplicates were removed.
                """)

            elif question == "Explain data preprocessing":

                st.write("🧹 DATA PREPROCESSING")

                st.write("1. Removing Extra Spaces")
                st.write(
                    "Removes unnecessary spaces from column names."
                )

                st.write("2. Missing Values")
                st.dataframe(df.isnull().sum())

                st.write("3. Duplicate Values")
                st.write(
                    "Duplicate values:",
                    df.duplicated().sum()
                )

            # EDA ANALYSIS SECTION

            elif question == "Show Income Distribution by Loan Status Box Plot":

                st.subheader("Income Distribution by Loan Status")

                fig = px.box(
                    df,
                    x="loan_status",
                    y="income_annum",
                    color="education",
                    points="all"
                )

                fig.update_layout(
                    template="plotly_white",
                    xaxis_title="Loan Status",
                    yaxis_title="Income Annum",
                    legend_title="Education"
                )

                st.plotly_chart(fig, use_container_width=True)

                st.write("""
                - The graph compares applicant's annual income
                  for Approved and Rejected loan applications.
                - It shows the income spread (minimum, maximum,
                  median, and quartiles) for each loan status.
                - The colors represent education level.
                - It helps identify whether income has an impact
                  on loan approval.
                - It also highlights income variation and outliers.
                """)

            elif question == "Show Loan Status vs CIBIL Score Box Plot":

                st.subheader("Loan Status vs CIBIL Score")

                fig = px.box(
                    df,
                    x="loan_status",
                    y="cibil_score",
                    color="education",
                    points="all"
                )

                fig.update_layout(
                    template="plotly_white",
                    xaxis_title="Loan Status",
                    yaxis_title="CIBIL Score",
                    legend_title="Education"
                )

                st.plotly_chart(fig, use_container_width=True)

                st.write("""
                - The graph compares CIBIL scores of applicants
                  with Approved and Rejected loans.
                - It shows the distribution, median, and outliers
                  of CIBIL scores for each loan status.
                - The colors represent education level.
                - It helps determine whether CIBIL score
                  influences loan approval.
                - It also identifies score variations and outliers.
                """)

            elif question == "Explain Distribution of Assets Values?":

                st.subheader(
                    "Distribution of Assets Values and Outliers"
                )

                fig = px.box(
                    df,
                    y=[
                        "residential_assets_value",
                        "commercial_assets_value",
                        "luxury_assets_value",
                        "bank_asset_value"
                    ],
                    points="all"
                )

                fig.update_layout(
                    template="plotly_white",
                    xaxis_title="Asset types",
                    yaxis_title="Asset value"
                )

                st.plotly_chart(fig, use_container_width=True)

                st.write("""
                - The graph compares the value distribution of
                  residential, commercial, luxury, and bank assets.
                - It shows the median, spread, and range of
                  each asset type.
                - It identifies outliers, indicating applicants
                  with unusually high or low asset values.
                - It helps compare the financial strength of
                  different asset types.
                - It also detects unusual applicant profiles.
                """)

            elif question == "Show Income Distribution Histogram":

                st.subheader("Income Distribution")

                fig = px.histogram(
                    df,
                    x="income_annum",
                    color="loan_status",
                    text_auto=True,
                    marginal="box",
                    nbins=20
                )

                fig.update_layout(
                    template="plotly_white",
                    xaxis_title="Income Annum",
                    legend_title="Loan Status"
                )

                st.plotly_chart(fig, use_container_width=True)

                st.write("""
                - The graph shows how annual income is distributed
                  among all applicants.
                - The colors compare Approved and Rejected
                  loan applications across different income ranges.
                - The box plot highlights income spread,
                  median, and outliers.
                - It helps understand the overall income pattern.
                """)

            elif question == "Show CIBIL Score Distribution Histogram":

                st.subheader("CIBIL Score Distribution")

                fig = px.histogram(
                    df,
                    x="cibil_score",
                    color="loan_status",
                    marginal="box",
                    text_auto=True,
                    nbins=30
                )

                fig.update_layout(
                    template="plotly_white",
                    xaxis_title="CIBIL Score",
                    legend_title="Loan Status"
                )

                st.plotly_chart(fig, use_container_width=True)

                st.write("""
                - The graph shows the distribution of CIBIL scores
                  among all loan applicants.
                - The colors compare Approved and Rejected
                  loan applications.
                - The box plot displays the median, spread,
                  and outliers of CIBIL scores.
                - It helps analyze the credit score pattern
                  of applicants.
                """)

            elif question == "Show Education vs Loan Status Graph":

                st.subheader("Education vs Loan Status")

                fig = px.histogram(
                    df,
                    x="education",
                    color="loan_status",
                    barmode="group",
                    text_auto=True
                )

                fig.update_layout(
                    template="plotly_white",
                    xaxis_title="Education level",
                    yaxis_title="Number of Applicants",
                    legend_title="Loan Status"
                )

                st.plotly_chart(fig, use_container_width=True)

                st.write("""
                - The graph compares Approved and Rejected
                  loan applications for each education level.
                - It shows which education group has more applicants.
                - It helps identify whether loan approval
                  differs across education levels.
                - It provides insight into the relationship
                  between education and loan status.
                """)

            elif question == "Show Self Employed vs Loan Status Graph":

                st.subheader("Self Employed vs Loan Status")

                fig = px.histogram(
                    df,
                    x="self_employed",
                    color="loan_status",
                    barmode="group",
                    text_auto=True
                )

                fig.update_layout(
                    template="plotly_white",
                    xaxis_title="Self Employed",
                    yaxis_title="Number of Applicants",
                    legend_title="Loan Status"
                )

                st.plotly_chart(fig, use_container_width=True)

                st.write("""
                - The graph compares Approved and Rejected
                  loan applications for self-employed and
                  non-self-employed applicants.
                - It shows which employment category has
                  more loan applicants.
                - It helps identify whether self-employment
                  status affects loan approval.
                - It provides insight into the relationship
                  between self-employment and loan status.
                """)

            elif question == "Explain Parallel Coordinates Analysis":

                st.subheader("Parallel Coordinates Analysis")

                fig = px.parallel_coordinates(
                    df,
                    dimensions=[
                        "income_annum",
                        "loan_amount",
                        "loan_term",
                        "cibil_score"
                    ],
                    color="cibil_score",
                    color_continuous_scale=px.colors.sequential.Viridis
                )

                fig.update_layout(
                    template="plotly_white",
                    coloraxis_colorbar_title="CIBIL Score"
                )

                st.plotly_chart(fig, use_container_width=True)

                st.write("""
                - The graph compares income, loan amount,
                  loan term, and CIBIL score for each applicant.
                - The line color represents the CIBIL score.
                - It helps detect patterns and relationships
                  between multiple loan-related features.
                - It makes it easier to identify trends,
                  patterns, and unusual applicant profiles.
                """)

            elif question == "Explain Education, Loan Status and Employment Sunburst":

                st.subheader(
                    "Education, Loan Status and Employment"
                )

                fig = px.sunburst(
                    df,
                    path=[
                        "education",
                        "loan_status",
                        "self_employed"
                    ]
                )

                fig.update_traces(
                    textinfo="label+percent entry"
                )

                fig.update_layout(
                    template="plotly_white"
                )

                st.plotly_chart(fig, use_container_width=True)

                st.write("""
                - The graph shows the hierarchical relationship
                  between education, loan status, and self-employment.
                - It displays the percentage and proportion
                  of applicants in each category.
                - It helps identify which education and
                  employment groups have more approved
                  or rejected loans.
                - It visualizes multiple categorical variables
                  in a single chart.
                """)

            elif question == "What does Loan Status Treemap show?":

                st.subheader("Loan Status Hierarchy")

                fig = px.treemap(
                    df,
                    path=[
                        "loan_status",
                        "education",
                        "self_employed"
                    ]
                )

                fig.update_traces(
                    textinfo="label+value"
                )

                fig.update_layout(
                    template="plotly_white"
                )

                st.plotly_chart(fig, use_container_width=True)

                st.write("""
                - The graph shows the hierarchical distribution
                  of applicants by loan status, education,
                  and self-employment.
                - The size of each box represents the number
                  of applicants in that category.
                - It helps identify which education and
                  employment groups have more approved
                  or rejected loans.
                - It provides a clear hierarchical view
                  of the loan applicant data.
                """)

            elif question == "Explain Education Distribution Pie Chart":

                st.subheader("Education Distribution")

                fig = px.pie(
                    df,
                    names="education",
                    hole=0.4
                )

                fig.update_traces(
                    textinfo="percent+label"
                )

                fig.update_layout(
                    template="plotly_white",
                    legend_title="Education"
                )

                st.plotly_chart(fig, use_container_width=True)

                st.write("""
                - The graph shows the percentage distribution
                  of applicants across different education levels.
                - It identifies which education category has
                  the highest and lowest number of applicants.
                - It provides a quick overview of the dataset
                  based on education.
                - It makes category comparison simple.
                """)

            elif question == "Show Self Employed Pie Chart":

                st.subheader("Self Employed")

                fig = px.pie(
                    df,
                    names="self_employed",
                    hole=0.4
                )

                fig.update_traces(
                    textinfo="percent+label"
                )

                fig.update_layout(
                    template="plotly_white",
                    legend_title="Employment Status"
                )

                st.plotly_chart(fig, use_container_width=True)

                st.write("""
                - The graph shows the percentage distribution
                  of self-employed and non-self-employed applicants.
                - It identifies which employment category
                  has more applicants.
                - It provides a quick overview of the
                  employment composition of the dataset.
                - It makes it easy to compare both groups.
                """)

            elif question == "Show Relationship between Income and Loan Amount":

                st.subheader(
                    "Relationship between Income Annum and Loan Amount"
                )

                fig = px.scatter(
                    df,
                    x="income_annum",
                    y="loan_amount",
                    color="loan_status",
                    size="cibil_score",
                    symbol="education"
                )

                fig.update_layout(
                    template="plotly_white",
                    xaxis_title="Annual Income",
                    yaxis_title="Loan Amount",
                    legend_title="Loan Status"
                )

                st.plotly_chart(fig, use_container_width=True)

                st.write("""
                - The graph shows the relationship between
                  annual income and loan amount for each applicant.
                - The color indicates loan status.
                - The bubble size represents CIBIL score.
                - The symbol represents education level.
                - It helps identify trends, clusters, and
                  unusual applicant profiles.
                """)

            elif question == "Show Correlation Heatmap":

                st.subheader(
                    "Relationship between Numerical Features"
                )

                fig, ax = plt.subplots(figsize=(12, 8))

                corr = df.select_dtypes(
                    include="number"
                ).corr()

                sns.heatmap(
                    corr,
                    annot=True,
                    cmap="coolwarm",
                    ax=ax
                )

                st.pyplot(fig)
                plt.close(fig)

                st.write("""
                - The graph shows the correlation between
                  all numerical variables in the dataset.
                - Warmer colors (red) indicate a stronger
                  positive correlation, while cooler colors
                  (blue) indicate a weaker or negative correlation.
                - It helps identify which features are strongly
                  related and which are not.
                - It is useful for understanding relationships
                  between numerical features.
                """)

            # ABOUT SECTION

            elif question == "What is the project conclusion?":

                st.subheader("📌 PROJECT CONCLUSION")

                st.write("""
                - This project analyzes the Loan Approval Dataset
                  using Python and Streamlit.
                - Data exploration, preprocessing, and interactive
                  visualizations were used to understand the dataset
                  and identify important patterns.
                - The dashboard presents the analysis in a simple,
                  clear, and user-friendly way, making it easier
                  to understand the factors related to loan
                  approval decisions.
                """)

            elif question == "What are the key findings?":

                st.subheader("💡 KEY FINDING")

                st.write("""
                - Applicants with higher CIBIL scores have a
                  greater chance of loan approval.
                - Higher annual income is generally associated
                  with better loan approval chances.
                - Education and self-employment status influence
                  loan approval patterns.
                - Interactive visualizations make it easier
                  to identify trends and understand the dataset.
                """)

            elif question == "What is the project summary?":

                st.subheader("📝 SUMMARY")

                st.write("""
                - This project analyzes loan applicant data using
                  different data visualization techniques.
                - It examines important factors such as income,
                  CIBIL score, education, employment status,
                  loan amount, and assets.
                - The analysis helps identify patterns and
                  relationships that influence loan approval
                  decisions.
                - Various charts and graphs are used to present
                  the data in a clear and easy-to-understand way.
                - Overall, the project provides meaningful insights
                  into the loan approval process and applicant
                  profiles.
                """)

            elif question == "Why did we choose this project?":

                st.subheader("🎯 WHY DID WE CHOOSE THIS PROJECT?")

                st.write("""
                - We chose the Loan Approval Analysis project
                  because it is a real-world problem used by banks
                  and financial institutions.
                - It is easy to understand, provides meaningful
                  insights through data analysis, and helps us
                  apply Python, data preprocessing, and data
                  visualization skills in a practical way.
                """)

            elif question == "What is the future scope?":

                st.subheader("🚀 FUTURE SCOPE")

                st.write("""
                - This project can be extended by adding machine
                  learning models to predict loan approval
                  automatically.
                - It can be integrated with bank systems to support
                  faster and more accurate loan decisions.
                - More features and real-time data can be added
                  to improve the analysis and make the dashboard
                  more useful.
                """)

            elif question == "What are the benefits of this project?":

                st.subheader("✅ BENEFITS OF THIS PROJECT")

                st.write("""
                - It helps understand the factors that affect
                  loan approval.
                - It presents complex data in a simple and
                  interactive dashboard.
                - It supports better analysis and decision-making
                  through visualizations.
                - It improves data analysis and visualization
                  skills using Python and Streamlit.
                """)
