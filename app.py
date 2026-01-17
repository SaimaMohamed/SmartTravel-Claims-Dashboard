import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px

# 1. Database Connection & Data Loading
def load_data():
    conn = sqlite3.connect(':memory:') # Use an in-memory DB for this demo
    
    # Create mock data for the project
    policies = pd.DataFrame({
        'policy_id': [1, 2, 3, 4, 5],
        'premium_amount': [100, 250, 150, 300, 100],
        'plan_type': ['Basic', 'Gold', 'Silver', 'Gold', 'Basic'],
        'region': ['Europe', 'USA', 'Asia', 'USA', 'Europe']
    })
    
    claims = pd.DataFrame({
        'claim_id': [101, 102],
        'policy_id': [2, 4], # Gold plan holders had claims
        'claim_amount': [500, 1200],
        'status': ['Approved', 'Approved']
    })
    
    policies.to_sql('Policies', conn, index=False)
    claims.to_sql('Claims', conn, index=False)
    return conn

conn = load_data()

# 2. Metric Calculations (SQL)
# Formula: (Total Claims / Total Premiums) * 100
query = """
SELECT 
    p.plan_type,
    SUM(p.premium_amount) as total_premiums,
    COALESCE(SUM(c.claim_amount), 0) as total_claims
FROM Policies p
LEFT JOIN Claims c ON p.policy_id = c.policy_id
GROUP BY p.plan_type
"""
df_metrics = pd.read_sql(query, conn)
df_metrics['loss_ratio'] = (df_metrics['total_claims'] / df_metrics['total_premiums']) * 100

# 3. Streamlit UI
st.title("📈 Travel Insurance Driving Metrics")
st.markdown("Analyzing portfolio performance for **Group Benefits & Travel**.")

# Display Top-Level Metrics
col1, col2, col3 = st.columns(3)
total_premium = df_metrics['total_premiums'].sum()
total_claims = df_metrics['total_claims'].sum()
overall_loss_ratio = (total_claims / total_premium) * 100

col1.metric("Total Premiums", f"${total_premium}")
col2.metric("Total Claims", f"${total_claims}")
col3.metric("Overall Loss Ratio", f"{overall_loss_ratio:.1f}%")

# Visualization: Loss Ratio by Plan Type
st.subheader("Loss Ratio by Plan Type")
fig = px.bar(df_metrics, x='plan_type', y='loss_ratio', 
             title="Profitability per Plan (Lower is better)",
             labels={'loss_ratio': 'Loss Ratio (%)'},
             color='loss_ratio', color_continuous_scale='RdYlGn_r')
st.plotly_chart(fig)

st.info("💡 A Loss Ratio > 100% means the plan is losing money (Claims > Premiums).")

st.sidebar.header("AI Claims Triage")
new_claim_amt = st.sidebar.number_input("Enter New Claim Amount ($)", value=0)

if st.sidebar.button("Run AI Risk Assessment"):
    # Simple heuristic AI logic
    if new_claim_amt > 1000:
        st.sidebar.error("⚠️ HIGH RISK: Claim exceeds standard threshold. Flagging for manual audit.")
    elif new_claim_amt == 0:
        st.sidebar.warning("Please enter a valid amount.")
    else:
        st.sidebar.success("✅ LOW RISK: Claim within automated payout limits.")
