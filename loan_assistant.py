import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import re
def show_related_graph(df, question):
    q = question.lower()
    st.subheader("📊 RELATED GRAPH ANALYSIS")
    graphs = []
    if ("income" in q or "salary" in q) and ("loan amount" not in q):
        fig = px.box(df,x="loan_status",y="income_annum",color="education",points="all")
        fig.update_layout(template="plotly_white",xaxis_title="Loan Status",yaxis_title="Income Annum",legend_title="Education")
        graphs.append(("Income Distribution by Loan Status", fig))
    if "cibil" in q or "credit score" in q:
        fig = px.box(df,x="loan_status",y="cibil_score",color="education",points="all")
        fig.update_layout(template="plotly_white",xaxis_title="Loan Status",yaxis_title="CIBIL Score",legend_title="Education")
        graphs.append(("Loan Status vs CIBIL Score", fig))
    if "asset" in q or "assets" in q:
        fig = px.box(df,y=["residential_assets_value","commercial_assets_value","luxury_assets_value","bank_asset_value"],points="all")
        fig.update_layout(template="plotly_white",xaxis_title="Asset Types",yaxis_title="Asset Value")
        graphs.append(("Distribution of Assets Values and Outliers", fig))
    if "income distribution" in q or "salary distribution" in q:
        fig = px.histogram(df,x="income_annum",color="loan_status",text_auto=True,marginal="box",nbins=20)
        fig.update_layout(template="plotly_white",width=1000, height=500,xaxis_title="Income Annum",legend_title="Loan Status")
        graphs.append(("Income Distribution", fig))
    if "cibil distribution" in q or "credit score distribution" in q:
        fig = px.histogram(df,x="cibil_score",color="loan_status",marginal="box",text_auto=True,nbins=30)
        fig.update_layout(template="plotly_white",width=1000, height=500,xaxis_title="CIBIL Score",legend_title="Loan Status")
        graphs.append(("CIBIL Score Distribution", fig))
    if "education" in q:
        fig = px.histogram(df,x="education",color="loan_status",barmode="group",text_auto=True)
        fig.update_layout(template="plotly_white",xaxis_title="Education Level",yaxis_title="Number of Applicants",legend_title="Loan Status")
        graphs.append(("Education vs Loan Status", fig))
    if "self employed" in q or "employment" in q:
        fig = px.histogram(df,x="self_employed",color="loan_status",barmode="group",text_auto=True)
        fig.update_layout(template="plotly_white",xaxis_title="Self Employed",yaxis_title="Number of Applicants",legend_title="Loan Status")
        graphs.append(("Self Employed vs Loan Status", fig))
    if "loan term" in q or "duration" in q:
        fig = px.parallel_coordinates(df,dimensions=["income_annum","loan_amount","loan_term","cibil_score"],color="cibil_score",color_continuous_scale=px.colors.sequential.Viridis)
        fig.update_layout(template="plotly_white",coloraxis_colorbar_title="CIBIL Score")
        graphs.append(("Parallel Coordinates Analysis", fig))
    if any(word in q for word in ["applicant profile","applicant characteristics","education","employment"]):
        fig = px.sunburst(df,path=["education","loan_status","self_employed"])
        fig.update_traces(textinfo="label+percent entry")
        fig.update_layout(template="plotly_white",width=700, height=500,margin=dict(t=50,l=20,r=20,b=20))
        graphs.append(("Education, Loan Status and Employment", fig))
    if "approved" in q or "rejected" in q or "loan status" in q:
        fig = px.treemap(df,path=["loan_status","education","self_employed"])
        fig.update_traces(textinfo="label+value")
        fig.update_layout(template="plotly_white",margin=dict(t=50,l=20,r=20,b=20))
        graphs.append(("Loan Status Hierarchy", fig))
    if "education distribution" in q:
        fig = px.pie(df,names="education",hole=0.4)
        fig.update_traces(textinfo="percent+label")
        fig.update_layout(template="plotly_white",width=700, height=500,legend_title="Education")
        graphs.append(("Education Distribution", fig))
    if "employment distribution" in q or "self employed distribution" in q:
        fig = px.pie(df,names="self_employed",hole=0.4)
        fig.update_traces(textinfo="percent+label")
        fig.update_layout(template="plotly_white",width=700, height=500,legend_title="Employment Status")
        graphs.append(("Self Employed Distribution", fig))
    if "loan amount" in q:
        fig = px.scatter(df,x="income_annum",y="loan_amount",color="loan_status",size="cibil_score",symbol="education")       
        fig.update_layout(template="plotly_white",xaxis_title="Annual Income",yaxis_title="Loan Amount",legend_title="Loan Status")   
        fig.update_traces(marker=dict(line=dict(width=1)))
        graphs.append(("Relationship between Income Annum and Loan Amount", fig))
    if "correlation" in q or "relationship between numerical" in q:
        fig, ax = plt.subplots(figsize=(12, 8))
        corr = df.select_dtypes(include="number").corr()
        sns.heatmap(corr,annot=True,cmap="coolwarm",ax=ax)
        graphs.append(("Relationship between Numerical Features", fig))
    if graphs:
        for title, fig in graphs:
            st.markdown(f"### 📈 {title}")
            if isinstance(fig, plt.Figure):
                st.pyplot(fig)
                plt.close(fig)
            else:
                st.plotly_chart(fig,use_container_width=True)
    else:
        st.info("No directly related graph found for this question.")
def format_number(value):
    return f"{value:,.2f}"
def answer_question(data, question):
    q = question.lower().strip()
    numeric_columns = ["no_of_dependents","income_annum","loan_amount","loan_term","cibil_score","residential_assets_value","commercial_assets_value","luxury_assets_value","bank_asset_value"]
    column_keywords = {"income_annum": ["income", "salary", "annual income", "earning"],"loan_amount": ["loan amount", "amount"],"cibil_score": ["cibil", "credit score", "credit"],"loan_term": ["loan term", "duration", "loan duration"],"no_of_dependents": ["dependents", "dependent"],"residential_assets_value": ["residential assets", "house assets"],"commercial_assets_value": ["commercial assets"],"luxury_assets_value": ["luxury assets"],"bank_asset_value": ["bank assets", "bank asset"]}
    selected_column = None
    for col, keywords in column_keywords.items():
        if any(word in q for word in keywords):
            selected_column = col
            break
    if any(word in q for word in ["show all", "show records", "all applicants","complete details", "show details","display all", "show applicants"]):
        return (f"Showing all {len(data)} matching applicants.",data)
    if any(word in q for word in ["how many", "number of", "count"]):
        if selected_column:
            return (f"Total applicants in this group: {len(data)}",None)
        return (f"Total matching applicants: {len(data)}",None)
    if any(word in q for word in ["average", "mean"]):
        if selected_column in numeric_columns:
            avg = data[selected_column].mean()
            return (f"Average {selected_column.replace('_', ' ')}: "f"{format_number(avg)}",None)
        return ("Please mention a valid numerical column","such as income, loan amount or CIBIL score.",None)
    if any(word in q for word in ["highest", "maximum", "max", "largest"]):
        if selected_column in numeric_columns:
            result = data[selected_column].max()
            return (f"Highest {selected_column.replace('_', ' ')}: "f"{format_number(result)}",data[data[selected_column] == result])
    if any(word in q for word in ["lowest", "minimum", "min", "smallest"]):
        if selected_column in numeric_columns:
            result = data[selected_column].min()
            return (f"Lowest {selected_column.replace('_', ' ')}: "f"{format_number(result)}",data[data[selected_column] == result])
    if selected_column in numeric_columns:
        match = re.search(r"(greater than|more than|above|over|higher than|"r"less than|below|under|lower than|equal to)\s*([\d,]+(?:\.\d+)?)",q)
        if match:
            operator = match.group(1)
            number = float(match.group(2).replace(",", ""))
            if operator in ["greater than", "more than", "above","over", "higher than"]:
                result = data[data[selected_column] > number]
            elif operator in ["less than", "below", "under", "lower than"]:
                result = data[data[selected_column] < number]
            else:
                result = data[data[selected_column] == number]
            return (f"Found {len(result)} applicants where "f"{selected_column.replace('_', ' ')} "f"matches your condition.",result)
        between = re.search(r"between\s*([\d,]+(?:\.\d+)?)\s*"r"(?:and|to)\s*([\d,]+(?:\.\d+)?)",q)
        if between:
            low = float(between.group(1).replace(",", ""))
            high = float(between.group(2).replace(",", ""))
            result = data[data[selected_column].between(low, high)]
            return (f"Found {len(result)} applicants between "f"{format_number(low)} and {format_number(high)}.",result)
    category_columns = ["education","self_employed"]
    for col in category_columns:
        if col in data.columns:
            for value in data[col].dropna().unique():
                if str(value).lower() in q:
                    result = data[data[col].astype(str).str.lower()== str(value).lower()]
                    return (f"Found {len(result)} applicants "f"with {col.replace('_', ' ')}: {value}.",result)
    if any(word in q for word in ["characteristics", "profile", "why approved","why rejected", "reason", "analysis"]):
        details = []
        for col in numeric_columns:
            if col in data.columns:
                details.append(f"Average {col.replace('_', ' ')}: "f"{format_number(data[col].mean())}")
        for col in category_columns:
            if col in data.columns and not data[col].mode().empty:
                details.append(f"Most common {col.replace('_', ' ')}: "f"{data[col].mode().iloc[0]}")
        return ("Applicant group profile:\n\n"+ "\n".join(details)+ "\n\nThese are observed patterns, not confirmed ""individual loan rejection or approval reasons.",None)
    return ("Sorry, I could not understand this question yet. ""Try asking about average income, loan amount, CIBIL ""score, highest value, lowest value or matching records.",None)
def render_loan_assistant(df):
    if "assistant_answer" not in st.session_state:
        st.session_state["assistant_answer"] = None 
    if "assistant_result" not in st.session_state:
        st.session_state["assistant_result"] = None
    if "assistant_question" not in st.session_state:
        st.session_state["assistant_question"] = ""
    st.title("💬 LOAN ANALYSIS ASSISTANT")
    st.write("Explore approved and rejected applicants, ""ask questions and discover useful insights ""from the loan dataset.")
    st.divider()
    data = df.copy()
    data.columns = data.columns.str.strip()
    data["loan_status"] = (data["loan_status"].astype(str).str.strip().str.title())
    st.subheader("Select Loan Status")
    st.markdown("""
    <style>
    div[data-testid="stRadio"] div[role="radiogroup"] {gap: 100px;}
    div[data-testid="stRadio"] div[role="radiogroup"] label {border: 2px solid black !important;border-radius: 30px !important;padding: 40px 40px !important;}
    </style>
    """, unsafe_allow_html=True)
    with st.container(border=True):
        status = st.radio("Which applicants do you want to explore?",["Approved", "Rejected"],horizontal=True)
        selected_data = data[data["loan_status"] == status].copy()
    st.divider()
    st.subheader(f"{status} Applicants Overview")
    col1, col2, col3 = st.columns(3)
    with col1:
        with st.container(border=True):
            st.metric("Total Applicants", len(selected_data))
    with col2:
        with st.container(border=True):
            if len(selected_data) > 0:
                st.metric("Average Annual Income",f"{selected_data['income_annum'].mean():,.0f}")
    with col3:
        with st.container(border=True):
            if len(selected_data) > 0:
                st.metric("Average CIBIL Score",f"{selected_data['cibil_score'].mean():,.0f}")
    if selected_data.empty:
        st.warning("No applicants found for this loan status.")
        return
    st.divider()
    with st.expander("📋 View Complete Applicant Records"):
        st.dataframe(selected_data,use_container_width=True,hide_index=True)
    st.divider()
    st.subheader("Ask Questions")
    questions = ["What is the total number of applicants?","What is the average income?","What is the average loan amount?","What is the average CIBIL score?","What is the average CIBIL score of approved and rejected applicants?","Which applicants have the highest income?","What is the relationship between annual income and loan amount?","How does education affect loan approval?","Does self employment affect loan status?","What is the relationship between income and loan amount?","Show CIBIL score distribution?","Show asset distribution?"]
    all_questions = ["Select a question"] + questions
    selected_question = st.selectbox("Choose or write your question:",all_questions,key="question_selector")
    if selected_question == "✍️ Ask Your Own Question":
        user_question = st.text_input("Enter your own question:",placeholder="Example: Show applicants with income greater than 5000000",key="custom_question_input")
        question_to_ask = user_question
    else:
        question_to_ask = selected_question
    if st.button("🔍 Get Answer", key="common_answer"):
        if question_to_ask and question_to_ask != "Select a question":
            answer, result = answer_question(selected_data,question_to_ask)
            st.session_state["assistant_answer"] = answer
            st.session_state["assistant_result"] = result
            st.session_state["assistant_question"] = question_to_ask
        else:
            st.warning("Please select or enter a question first.")
    if "assistant_answer" in st.session_state:
        st.divider()
    st.subheader("Analysis Result")
    st.info(f"Question: {st.session_state['assistant_question']}")
    st.success(st.session_state["assistant_answer"])
    result = st.session_state.get("assistant_result")
    if result is not None:
        if isinstance(result, pd.DataFrame):
            st.dataframe(result,use_container_width=True,hide_index=True)
    st.divider()
    if st.session_state.get("assistant_question"):
        show_related_graph(selected_data,st.session_state["assistant_question"])
    st.divider()