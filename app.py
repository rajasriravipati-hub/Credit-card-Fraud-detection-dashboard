import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Fraud Detection Dashboard",
    page_icon="🚨",
    layout="wide"
)

@st.cache_data
def load_data():
    return pd.read_csv("creditcard.csv")

df = load_data()

total_count = len(df)
fraud_count = len(df[df["Class"] == 1])

page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Investigation",
        "Fraud Cases",
        "Transaction Scanner",
        "Analytics",
        "Report Center",
        "Upload Dataset"
    ]
)

if page == "Home":

    st.title("🚨 Fraud Detection Dashboard")
    st.caption(
    "AI-Powered Fraud Monitoring and Investigation Platform"
)

    st.metric("Transactions Loaded", total_count)

    st.metric("Fraud Cases", fraud_count)

    fraud_rate = (fraud_count / total_count) * 100

    st.metric("Fraud Rate", f"{fraud_rate:.3f}%")
    if fraud_rate > 0.15:
        st.error("🔴 Threat Level : HIGH")

    elif fraud_rate > 0.05:
        st.warning("🟡 Threat Level : MEDIUM")

    else:
        st.success("🟢 Threat Level : LOW")
    st.success("System Status : ACTIVE")
    st.metric("Active Alerts",fraud_count)
    st.subheader("🛡️ System Health")

    st.success("""
        ✔ Detection Engine Online

        ✔ Monitoring Active

        ✔ Investigation Services Running

        ✔ Report Center Available
        """)
    st.info(
    """
    Monitoring Status : Active

    Detection Engine : Running

    Security Level : High

    Investigation Mode : Enabled
    """
)
    st.subheader("🚨 Recent Fraud Alerts")

    recent_fraud = df[df["Class"] == 1].head(5)

    for i, row in recent_fraud.iterrows():
        st.error(
            f"""
            ALERT ID : {i}

            Amount : ₹{row['Amount']:.2f}

            Status : Suspicious Transaction

            Priority : HIGH
            """
            )
if page == "Investigation":

    st.title("🔍 Investigation Center")

    if st.button("Start Investigation"):

        progress = st.progress(0)

        for i in range(100):
            progress.progress(i + 1)

        st.success("Investigation Completed")
        st.balloons()

        st.write(f"Transactions Scanned : {total_count}")
        st.write(f"Fraud Cases Found : {fraud_count}")

        threat = "HIGH" if fraud_count > 100 else "LOW"

        st.error(f"Threat Level : {threat}")
if page == "Fraud Cases":

    st.title("🚨 Fraud Cases")
    case_id = st.number_input(
    "Search Case ID",
    min_value=0,
    step=1
)


    if case_id in df.index:
        selected_case = df.loc[case_id]

        st.subheader("Case Details")

        st.write(f"Case ID : {case_id}")
        st.write(f"Amount : ₹{selected_case['Amount']:.2f}")

    if selected_case["Class"] == 1:

        st.error("""
        🚨 FRAUD TRANSACTION DETECTED

        Status : Fraudulent Transaction

        Priority : HIGH

        Immediate Investigation Required
        """)

    else:

        st.success("""
        ✅ NORMAL TRANSACTION

        Status : Genuine Transaction

        Priority : LOW

        No Fraud Detected
        """)
    fraud_df = df[df["Class"] == 1].head(10)

    for i, row in fraud_df.iterrows():


        st.error(f"""
        Alert ID : {i}

        Amount : ₹{row['Amount']:.2f}
        Status : Suspicious Transaction
        Priority : HIGH
        """)
if page == "Transaction Scanner":

    st.title("💳 Transaction Scanner")

    amount = st.number_input(
        "Enter Transaction Amount",
        min_value=0.0
    )

    if st.button("Scan Transaction"):

        fraud_rate = (fraud_count / total_count) * 100

        if amount > 10000:
            risk_score = 95
        elif amount > 3000:
            risk_score = 70
        elif amount > 1000:
            risk_score = 45
        else:
            risk_score = 15

        st.metric("Risk Score", f"{risk_score}%")

        if risk_score >= 80:
            st.error("🚨 HIGH RISK TRANSACTION")
        elif risk_score >= 40:
            st.warning("⚠️ MEDIUM RISK TRANSACTION")
        else:
            st.success("✅ LOW RISK TRANSACTION")
if page == "Report Center":

    st.title("📋 Investigation Report")

    fraud_rate = (
        fraud_count / total_count
    ) * 100
    st.subheader("Executive Summary")

    st.info(
    f"""
    Total Transactions Analyzed : {total_count}

    Fraud Cases Detected : {fraud_count}

    Fraud Rate : {fraud_rate:.3f}%

    Threat Level : HIGH

    Recommendation :
    Continue monitoring suspicious transactions.
    """
)
    st.write(
        f"Transactions Scanned: {total_count}"
    )

    st.write(
        f"Fraud Cases Found: {fraud_count}"
    )

    st.write(
        f"Fraud Rate: {fraud_rate:.3f}%"
    )

    report = f"""
FRAUD INVESTIGATION REPORT

Transactions Scanned : {total_count}

Fraud Cases Found : {fraud_count}

Fraud Rate : {fraud_rate:.3f}%

Threat Level : HIGH

Recommendation :
Enhanced Monitoring Required

Generated By :
Fraud Detection Dashboard
"""
    st.subheader("Investigation Recommendation")

    st.warning(
        """
        High-risk transactions require
        manual review and enhanced monitoring.
        """
)


    st.download_button(
            "Download Report",
            data=report,
            file_name="fraud_report.txt",
            mime="text/plain"
)
if page == "Upload Dataset":
    st.title("📁 Upload Transaction Dataset")
    uploaded_file = st.file_uploader(
        "Choose CSV File",
        type=["csv"]
    )

    if uploaded_file is not None:
        uploaded_df = pd.read_csv(uploaded_file)
        st.success(
            f"Loaded {len(uploaded_df)} transactions"
        )
        st.subheader("Dataset Information")

        rows, cols = uploaded_df.shape

        st.write(f"Rows: {rows}")
        st.write(f"Columns: {cols}")
        st.write("Dataset Shape")
        st.write(uploaded_df.shape)

        st.dataframe(
            uploaded_df.head(10)
        )
        st.markdown("---")
        st.caption("Fraud Detection Dashboard | AI-Powered Transaction Monitoring System")
if page == "Analytics":

    st.title("📊 Fraud Analytics")
    st.subheader("Fraud Percentage")

    st.metric(
            "Fraud %",
            f"{(fraud_count/total_count)*100:.3f}%"
)

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Total Transactions", total_count)

    with col2:
        st.metric("Fraud Cases", fraud_count)

    chart_data = pd.DataFrame({
        "Type": ["Normal", "Fraud"],
        "Count": [
            total_count - fraud_count,
            fraud_count
        ]
    })

    st.subheader("Transaction Distribution")

    fig = px.pie(
       chart_data,
       names="Type",
       values="Count",
       hole=0.5
)

    st.plotly_chart(
        fig,
        use_container_width=True
)
    st.subheader("Top 10 Highest Fraud Transactions")

    top_fraud = (
        df[df["Class"] == 1]
        .sort_values("Amount", ascending=False)
        .head(10)
)

    st.dataframe(
        top_fraud[["Amount"]],
        use_container_width=True
)

