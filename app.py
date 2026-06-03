
import streamlit as st
from dotenv import load_dotenv
import os
import pandas as pd

from services.ai_service import generate_report
from utils.pdf_generator import create_pdf
from utils.parser import (
    extract_metrics,
    extract_score
)
from utils.competitor_parser import (
    generate_competitor_table
)
from utils.dashboard_utils import (
    convert_metric_to_score
)

# ======================
# CONFIG
# ======================

load_dotenv()

st.set_page_config(
    page_title="MarketMind AI",
    page_icon="📊",
    layout="wide"
)

with open("styles.css") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

if "history" not in st.session_state:
    st.session_state.history = []

# ======================
# SIDEBAR
# ======================

with st.sidebar:
    st.sidebar.image(
        "assets/logo.png",
        width=200
    )

    st.title("📌 MarketMind AI")

    analysis_type = st.radio(
        "Choose Analysis Type",
        [
            "Single Company",
            "Company Comparison",
            "Industry Analysis",
            "Scenario Simulator"
        ]
    )

    framework = st.selectbox(
        "Framework",
        [
            "Standard",
            "Porter's Five Forces"
        ]
    )

    st.markdown("---")

    st.info("""
    🚀 4 Analysis Modes

    📊 Company Analysis

    🏭 Industry Analysis

    ⚔️ Competitor Comparison

    🎯 Scenario Simulator

    📄 PDF Export
    """)

    if st.session_state.history:

        st.markdown("---")
        st.subheader("🕒 Recent Analyses")

        for item in reversed(
            st.session_state.history[-5:]
        ):
            st.write(f"• {item}")

# ======================
# HEADER
# ======================

st.title("📊 MarketMind AI")

st.caption(
    "AI-Powered Strategic Intelligence Platform"
)

col1, col2, col3, col4 = st.columns(4)

col1.metric("Analysis Modes", "4")
col2.metric("Frameworks", "2")
col3.metric("Export", "PDF")
col4.metric("AI Model", "Gemini 2.5")
# ======================
# INPUTS
# ======================

inputs = {}
with st.container(border=True):

    st.subheader("⚙️ Analysis Configuration")

    # company
    # industry
    # region
    if analysis_type == "Single Company":

        inputs["company"] = st.text_input(
            "🏢 Company Name"
        )

        inputs["industry"] = st.text_input(
            "📈 Industry"
        )

    elif analysis_type == "Company Comparison":

        inputs["company_a"] = st.text_input(
            "🏢 Company A"
        )

        inputs["company_b"] = st.text_input(
            "🏢 Company B"
        )

        inputs["industry"] = st.text_input(
            "📈 Industry"
        )

    elif analysis_type == "Industry Analysis":

        inputs["industry_name"] = st.text_input(
            "🏭 Industry"
        )

    else:

        inputs["company"] = st.text_input(
            "🏢 Company"
        )

        inputs["scenario"] = st.text_area(
            "🎯 Scenario"
        )

    inputs["region"] = st.selectbox(
        "🌍 Region",
        [
            "Global",
            "India",
            "North America",
            "Europe",
            "Asia"
        ]
    )

# ======================
# GENERATE
# ======================

if st.button(
    "🚀 Generate Report",
    use_container_width=True
):

    try:

        with st.spinner(
            "Generating Report..."
        ):

            if analysis_type == "Single Company":

                if not inputs["company"]:
                    st.warning(
                        "Please enter a company name."
                    )

                    st.stop()

            if analysis_type == "Company Comparison":

                if (
                        not inputs["company_a"]
                        or not inputs["company_b"]
                ):
                    st.warning(
                        "Please enter both companies."
                    )

                    st.stop()

            if analysis_type == "Industry Analysis":

                if not inputs["industry_name"]:
                    st.warning(
                        "Please enter an industry."
                    )

                    st.stop()

            if analysis_type == "Scenario Simulator":

                if (
                        not inputs["company"]
                        or not inputs["scenario"]
                ):
                    st.warning(
                        "Please enter company and scenario."
                    )

                    st.stop()

            report_text, market_data = (
                generate_report(
                    analysis_type,
                    framework,
                    inputs
                )
            )

            # ======================
            # HISTORY
            # ======================

            if analysis_type == "Single Company":

                st.session_state.history.append(
                    inputs["company"]
                )

            elif analysis_type == "Industry Analysis":

                st.session_state.history.append(
                    inputs["industry_name"]
                )

            elif analysis_type == "Company Comparison":

                st.session_state.history.append(
                    f"{inputs['company_a']} vs {inputs['company_b']}"
                )

            # ======================
            # REPORT
            # ======================

            tab1, tab2, tab3 = st.tabs(
                [
                    "📊 Analysis Report",
                    "📈 Executive Dashboard",
                    "📰 Market Intelligence"
                ]
            )

            # ======================
            # REPORT TAB
            # ======================

            with tab1:

                st.markdown(report_text)

            # ======================
            # DASHBOARD TAB
            # ======================

            with tab2:

                metrics = extract_metrics(
                    report_text
                )

                score = extract_score(
                    report_text
                )

                st.subheader(
                    "📈 Executive Dashboard"
                )

                c1, c2, c3, c4 = st.columns(4)

                c1.metric(
                    "📈 Growth",
                    metrics["growth"]
                )

                c2.metric(
                    "⚔️ Competition",
                    metrics["competition"]
                )

                c3.metric(
                    "⚠️ Risk",
                    metrics["risk"]
                )

                c4.metric(
                    "💰 Investment",
                    metrics["investment"]
                )

                if score:
                    st.subheader(
                        "🎯 Strategic Score"
                    )

                    st.progress(
                        score / 100
                    )

                    st.caption(
                        f"{score}/100"
                    )

                st.divider()

                st.subheader(
                    "📊 Market Trend Analysis"
                )

                growth_score = convert_metric_to_score(
                    metrics["growth"]
                )

                risk_score = convert_metric_to_score(
                    metrics["risk"]
                )

                competition_score = convert_metric_to_score(
                    metrics["competition"]
                )

                investment_score = convert_metric_to_score(
                    metrics["investment"]
                )

                chart_df = pd.DataFrame({
                    "Metric": [
                        "Growth",
                        "Competition",
                        "Risk",
                        "Investment"
                    ],
                    "Score": [
                        growth_score,
                        competition_score,
                        risk_score,
                        investment_score
                    ]
                })

                st.bar_chart(
                    chart_df.set_index(
                        "Metric"
                    )
                )

                st.subheader("📊 Strategic Indicators")

                st.dataframe(
                    chart_df,
                    use_container_width=True
                )

                st.bar_chart(
                    chart_df.set_index("Metric")
                )

                st.subheader(
                    "🏭 Industry Health Snapshot"
                )

                h1, h2, h3 = st.columns(3)

                h1.metric(
                    "Market Attractiveness",
                    "High"
                )

                h2.metric(
                    "Competitive Intensity",
                    "Medium"
                )

                h3.metric(
                    "Industry Outlook",
                    "Positive"
                )

            with tab3:

                st.subheader(
                    "📰 Recent Market Intelligence"
                )

                if market_data:

                    for item in market_data[:10]:

                        title = item.get(
                            "title",
                            "No Title"
                        )

                        snippet = item.get(
                            "snippet",
                            "No Summary"
                        )

                        link = item.get(
                            "link",
                            ""
                        )

                        st.markdown(
                            f"### {title}"
                        )

                        st.write(
                            snippet
                        )

                        if link:
                            st.link_button(
                                "Read More",
                                link
                            )

                        st.divider()

                else:

                    st.info(
                        "No market intelligence available."
                    )

            # ======================
            # PDF DOWNLOAD
            # ======================

            pdf_path = create_pdf(
                report_text
            )

            with open(
                pdf_path,
                "rb"
            ) as file:

                st.download_button(
                    label="📄 Download Report",
                    data=file,
                    file_name="MarketMind_Report.pdf",
                    mime="application/pdf"
                )

    except Exception as e:

        st.error(
            f"Error: {str(e)}"
        )
