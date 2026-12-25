
import streamlit as st
import pandas as pd
import plotly.express as px
import math

st.set_page_config(
    page_title="Supply Chain Programme Discovery",
    layout="wide"
)

st.sidebar.title("Programme Discovery")

page = st.sidebar.radio(
    "Navigation",
    [
        "Overview",
        "Market Opportunity",
        "Target Audience",
        "Competitor Analysis",
        "Proposed Programme",
        "Learning Modules",
        "Revenue Simulation",
        "Launch Roadmap",
        "Sources & Assumptions"
    ]
)

st.sidebar.divider()
st.sidebar.caption("IIIT Hyderabad")
st.sidebar.caption("Supply Chain Programme Discovery")
st.sidebar.caption("Strategic Business Case")

if page == "Overview":

    st.title(
        "AI-Powered Supply Chain & Manufacturing"
    )

    st.caption("Proposed Executive Education Programme")

    st.info("Status: Market Validation Required")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Duration", "4 Months")
    col2.metric("Indicative Fee", "₹1.25 Lakh")
    col3.metric("Pilot Cohort", "40")
    col4.metric("Gross Revenue Potential", "₹50 Lakh")

    st.divider()

    st.subheader("Strategic Opportunity")

    st.write("""
    Organisations are increasingly exploring
    artificial intelligence to improve demand
    forecasting, inventory management,
    procurement, production planning and
    manufacturing efficiency.
    """)

    st.subheader("Proposed Value Proposition")

    st.markdown("""
    - AI-powered demand forecasting
    - Intelligent inventory optimisation
    - Predictive maintenance
    - AI-enabled quality inspection
    - Supply chain control towers
    - Hands-on enterprise projects
    """)

    st.subheader("Executive Recommendation")

    st.success("""
    Proceed with structured market validation
    before committing to a full programme launch.
    """)
