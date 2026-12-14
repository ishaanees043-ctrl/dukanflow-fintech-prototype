import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

st.set_page_config(page_title="DukaanFlow | Merchant Hub", page_icon="💠", layout="wide", initial_sidebar_state="expanded")

# ---------- Brand styling ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');
:root { --ink:#14263d; --muted:#718096; --green:#12a879; --mint:#e9f8f2; --line:#e8eef3; }
html, body, [class*="css"] { font-family:'DM Sans',sans-serif; }
.stApp { background:linear-gradient(180deg,#f6faf9 0%,#f7f9fc 55%,#f7f9fc 100%); color:var(--ink); }
.block-container { padding-top:2rem; padding-bottom:3rem; max-width:1400px; }
[data-testid="stSidebar"] { background:#10243b; border-right:1px solid #203a55; }
[data-testid="stSidebar"] * { color:#eef7f5 !important; }
[data-testid="stSidebar"] [data-testid="stRadio"] label { background:rgba(255,255,255,.055); border:1px solid rgba(255,255,255,.08); padding:11px 14px; border-radius:12px; margin:5px 0; }
[data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked) { background:#1b765f; border-color:#2da985; }
.brand-mark { width:42px;height:42px;border-radius:14px;background:linear-gradient(135deg,#26c58e,#0c8e72);display:inline-flex;align-items:center;justify-content:center;color:white;font-size:22px;font-weight:800;box-shadow:0 8px 20px #0b8c6b40; }
.brand-name { font-family:Manrope,sans-serif;font-size:21px;font-weight:800;letter-spacing:-.6px;color:white; }
.sidebar-note { color:#a8bdcb !important;font-size:12px;line-height:1.5; }
.eyebrow { color:#159b75;font-size:11px;font-weight:800;letter-spacing:1.7px;text-transform:uppercase;margin-bottom:8px; }
.hero { background:linear-gradient(115deg,#102a43 0%,#164b53 58%,#137c65 100%);padding:30px 34px;border-radius:24px;color:white;margin-bottom:24px;box-shadow:0 16px 38px rgba(16,42,67,.13);position:relative;overflow:hidden; }
.hero:after { content:' ';position:absolute;width:260px;height:260px;border:1px solid #ffffff20;border-radius:50%;right:-70px;top:-120px;box-shadow:0 0 0 28px #ffffff08,0 0 0 58px #ffffff06; }
.hero h1 { font-family:Manrope,sans-serif;font-size:34px;line-height:1.15;margin:0 0 9px;color:white;font-weight:800;letter-spacing:-1.2px; }
.hero p { color:#d3e9e3;margin:0;font-size:14px;max-width:650px; }
.hero-pill { display:inline-block;background:#ffffff1b;border:1px solid #ffffff35;border-radius:30px;padding:6px 11px;font-size:11px;color:#e7fff6;margin-bottom:17px;font-weight:700; }
.section-head { font-family:Manrope,sans-serif;font-size:21px;font-weight:800;color:#172b43;margin:20px 0 5px;letter-spacing:-.5px; }
.section-sub { color:#77879a;font-size:13px;margin-bottom:17px; }
.kpi { background:white;border:1px solid var(--line);border-radius:18px;padding:18px 19px;box-shadow:0 5px 18px rgba(26,50,76,.035);min-height:122px; }
.kpi-label { color:#75859a;font-size:12px;font-weight:600;margin-bottom:10px; }
.kpi-value { font-family:Manrope,sans-serif;color:#172b43;font-size:25px;font-weight:800;letter-spacing:-.8px; }
.kpi-foot { color:#159b75;font-size:11px;font-weight:700;margin-top:7px; }
.panel { background:white;border:1px solid var(--line);border-radius:18px;padding:20px 22px;box-shadow:0 5px 18px rgba(26,50,76,.035); }
.panel-title { font-family:Manrope,sans-serif;font-size:16px;font-weight:800;color:#1b3049;margin-bottom:3px; }
.panel-caption { color:#8492a3;font-size:12px;margin-bottom:14px; }
.step { display:flex;gap:12px;align-items:flex-start;padding:10px 0;border-bottom:1px solid #edf1f4; }
.step:last-child { border-bottom:0; }
.step-no { background:#e9f8f2;color:#11865f;width:28px;height:28px;border-radius:9px;display:flex;align-items:center;justify-content:center;font-size:12px;font-weight:800;flex-shrink:0; }
.step-title { font-weight:700;color:#24384e;font-size:13px; }
.step-desc { color:#8492a3;font-size:11px;margin-top:2px; }
.notice { background:#fff9e9;border:1px solid #f5e7bc;color:#7b6226;padding:12px 15px;border-radius:12px;font-size:12px; }
.tag { display:inline-block;padding:5px 9px;border-radius:20px;background:#e8f8f1;color:#11865f;font-size:10px;font-weight:800; }
div[data-testid="stTabs"] button { font-weight:700; }
.stButton>button { border-radius:11px;border:0;background:#119b75;color:white;font-weight:700;padding:.62rem 1rem; }
.stButton>button:hover { background:#0d805f;color:white; }
[data-testid="stMetric"] { background:white;border:1px solid var(--line);border-radius:15px;padding:14px 16px; }
[data-testid="stMetricLabel"] { color:#74859a; }
[data-testid="stMetricValue"] { color:#172b43;font-family:Manrope,sans-serif; }
[data-testid="stDataFrame"] { border:1px solid var(--line);border-radius:12px;overflow:hidden; }
footer { visibility:hidden; }
</style>
""", unsafe_allow_html=True)

# ---------- Sidebar ----------
with st.sidebar:
    st.markdown('<div style="display:flex;align-items:center;gap:11px;margin:8px 0 5px"><div class="brand-mark">D</div><div><div class="brand-name">DukaanFlow</div><div class="sidebar-note">MERCHANT FINANCE, SIMPLIFIED</div></div></div>', unsafe_allow_html=True)
    st.markdown('<div style="height:1px;background:#ffffff20;margin:22px 0 18px"></div>', unsafe_allow_html=True)
    st.markdown('<div class="sidebar-note" style="font-weight:800;letter-spacing:1.4px;margin-bottom:9px">WORKSPACE</div>', unsafe_allow_html=True)
    page = st.radio("Navigate", ["Overview", "Revenue Simulator", "Transactions"], label_visibility="collapsed")
    st.markdown('<div style="height:1px;background:#ffffff20;margin:20px 0"></div>', unsafe_allow_html=True)
    st.markdown('<div class="sidebar-note">DEMO MERCHANT</div><div style="font-weight:700;margin-top:5px">Ahmed General Store</div><div class="sidebar-note">Lahore, Pakistan</div>', unsafe_allow_html=True)
    st.markdown('<div style="height:1px;background:#ffffff20;margin:20px 0"></div><div class="sidebar-note">Educational prototype · Demo data only</div>', unsafe_allow_html=True)

# ---------- Shared data ----------
data = pd.DataFrame([
    {"Date":"01 Dec 2026", "Reference":"DF-1001", "Type":"QR sale", "Amount (PKR)":1200, "Status":"Successful"},
    {"Date":"01 Dec 2026", "Reference":"DF-1002", "Type":"QR sale", "Amount (PKR)":750, "Status":"Successful"},
    {"Date":"02 Dec 2026", "Reference":"DF-1003", "Type":"QR sale", "Amount (PKR)":2100, "Status":"Successful"},
    {"Date":"02 Dec 2026", "Reference":"DF-1004", "Type":"Refund", "Amount (PKR)":-500, "Status":"Processed"},
    {"Date":"03 Dec 2026", "Reference":"DF-1005", "Type":"QR sale", "Amount (PKR)":950, "Status":"Successful"},
])

# ---------- Hero ----------
st.markdown('<div class="hero"><div class="hero-pill">✦ &nbsp; SMARTER PAYMENTS FOR SMALL BUSINESS</div><h1>Your shop. Your money.<br>One simple view.</h1><p>Track QR payments, understand your sales and keep your digital khata organised — all from one merchant workspace.</p></div>', unsafe_allow_html=True)
st.markdown('<div class="notice">⚑ &nbsp; <b>Demo notice:</b> This is an educational prototype using simulated data. It does not process real payments, store real customer information or provide financial advice.</div>', unsafe_allow_html=True)

if page == "Overview":
    st.markdown('<div class="eyebrow">MERCHANT OVERVIEW</div><div class="section-head">Good afternoon, Ahmed 👋</div><div class="section-sub">Here is what is happening with your store today.</div>', unsafe_allow_html=True)
    cols = st.columns(4)
    metrics = [("MONTHLY SALES", "PKR 250,000", "↑ Sample monthly volume"), ("DIGITAL SHARE", "35%", "QR and digital payments"), ("TRANSACTIONS", "175", "Illustrative monthly count"), ("NET SAMPLE SALES", f"PKR {data['Amount (PKR)'].sum():,}", "From sample ledger")]
    for col, (label, value, foot) in zip(cols, metrics):
        col.markdown(f'<div class="kpi"><div class="kpi-label">{label}</div><div class="kpi-value">{value}</div><div class="kpi-foot">{foot}</div></div>', unsafe_allow_html=True)
    st.markdown('<div class="section-head">Your business at a glance</div><div class="section-sub">A simple snapshot of the DukaanFlow merchant experience.</div>', unsafe_allow_html=True)
    left, right = st.columns([1.35, 1])
    with left:
        st.markdown('<div class="panel"><div class="panel-title">Recent payment activity</div><div class="panel-caption">Illustrative daily payment volume · PKR</div>', unsafe_allow_html=True)
        daily = pd.DataFrame({"Day":["Mon","Tue","Wed","Thu","Fri","Sat","Sun"],"Sales":[8200,10500,7600,14200,11800,16900,13200]}).set_index("Day")
        st.bar_chart(daily, color="#16a57b", height=235)
        st.markdown('</div>', unsafe_allow_html=True)
    with right:
        st.markdown('<div class="panel"><div class="panel-title">How DukaanFlow works</div><div class="panel-caption">A clear journey from scan to sales record</div><div class="step"><div class="step-no">01</div><div><div class="step-title">Create your merchant profile</div><div class="step-desc">Set up your shop details.</div></div></div><div class="step"><div class="step-no">02</div><div><div class="step-title">Display your QR code</div><div class="step-desc">Use a supported payment partner.</div></div></div><div class="step"><div class="step-no">03</div><div><div class="step-title">Receive payment confirmation</div><div class="step-desc">Successful payments are recorded.</div></div></div><div class="step"><div class="step-no">04</div><div><div class="step-title">Review your digital khata</div><div class="step-desc">See transactions and sales summaries.</div></div></div></div>', unsafe_allow_html=True)
    st.markdown('<div class="section-head">Latest transactions</div><div class="section-sub">A quick look at recent activity in your sample ledger.</div>', unsafe_allow_html=True)
    st.dataframe(data.head(3), use_container_width=True, hide_index=True)

elif page == "Revenue Simulator":
    st.markdown('<div class="eyebrow">BUSINESS PLANNER</div><div class="section-head">Revenue simulator</div><div class="section-sub">Adjust the assumptions and see how digital payments could affect platform revenue.</div>', unsafe_allow_html=True)
    with st.container(border=True):
        st.markdown("**01 · Merchant activity assumptions**")
        c1, c2, c3 = st.columns(3)
        with c1:
            monthly_sales = st.number_input("Total monthly shop sales (PKR)", min_value=1000, max_value=10000000, value=250000, step=5000)
        with c2:
            digital_share = st.slider("Sales received digitally", 0, 100, 35, format="%d%%")
        with c3:
            average_ticket = st.number_input("Average digital transaction (PKR)", min_value=50, max_value=100000, value=500, step=50)
        st.markdown("**02 · DukaanFlow pricing assumptions**")
        d1, d2, d3 = st.columns(3)
        with d1:
            merchant_fee = st.slider("Merchant service fee", 0.0, 2.0, 0.4, 0.1, format="%.1f%%")
        with d2:
            monthly_subscription = st.number_input("Monthly subscription (PKR)", 0, 5000, 299, 50)
        with d3:
            processing_cost = st.slider("Estimated processing cost", 0.0, 1.5, 0.15, 0.05, format="%.2f%%")
    digital_value = monthly_sales * digital_share / 100
    transaction_count = int(digital_value / average_ticket) if average_ticket else 0
    transaction_revenue = digital_value * merchant_fee / 100
    total_revenue = transaction_revenue + monthly_subscription
    processing_expense = digital_value * processing_cost / 100
    estimated_contribution = total_revenue - processing_expense
    st.markdown('<div class="section-head">Your estimated monthly results</div><div class="section-sub">Calculated from the assumptions entered above.</div>', unsafe_allow_html=True)
    out = st.columns(4)
    for col, label, value in zip(out, ["DIGITAL PAYMENT VALUE","EST. TRANSACTIONS","PLATFORM REVENUE","CONTRIBUTION*"], [f"PKR {digital_value:,.0f}", f"{transaction_count:,}", f"PKR {total_revenue:,.0f}", f"PKR {estimated_contribution:,.0f}"]):
        col.markdown(f'<div class="kpi"><div class="kpi-label">{label}</div><div class="kpi-value" style="font-size:22px">{value}</div></div>', unsafe_allow_html=True)
    left, right = st.columns([1.2,1])
    with left:
        st.markdown('<div class="panel"><div class="panel-title">Revenue breakdown</div><div class="panel-caption">Estimated PKR by revenue and cost category</div>', unsafe_allow_html=True)
        chart_data = pd.DataFrame({"Amount (PKR)": [transaction_revenue, monthly_subscription, processing_expense, estimated_contribution]}, index=["Transaction fee", "Subscription", "Processing cost", "Contribution"])
        st.bar_chart(chart_data, color="#16a57b", height=260)
        st.markdown('</div>', unsafe_allow_html=True)
    with right:
        st.markdown('<div class="panel"><div class="panel-title">Calculation summary</div><div class="panel-caption">How the estimate is calculated</div>', unsafe_allow_html=True)
        st.write(f"**Transaction fee revenue**  \nPKR {transaction_revenue:,.2f}")
        st.write(f"**Subscription revenue**  \nPKR {monthly_subscription:,.2f}")
        st.write(f"**Processing expense**  \nPKR {processing_expense:,.2f}")
        st.markdown(f'<div style="background:#e9f8f2;border-radius:12px;padding:14px;margin-top:10px"><div style="color:#16865f;font-size:11px;font-weight:800">ESTIMATED CONTRIBUTION</div><div style="font-family:Manrope;font-size:25px;font-weight:800;color:#145b49">PKR {estimated_contribution:,.2f}</div></div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
    st.caption("*Contribution is before other operating expenses, taxes and any additional partner charges. All assumptions are illustrative, not actual commercial offers.")

else:
    st.markdown('<div class="eyebrow">DIGITAL KHATA</div><div class="section-head">Transaction ledger</div><div class="section-sub">Review sample QR sales and refunds in one organised view.</div>', unsafe_allow_html=True)
    a,b,c = st.columns(3)
    a.metric("Total entries", f"{len(data)}")
    b.metric("Successful sales", f"{(data['Status']=='Successful').sum()}")
    c.metric("Net sample sales", f"PKR {data['Amount (PKR)'].sum():,}")
    st.markdown('<div class="panel"><div class="panel-title">Illustrative transaction history</div><div class="panel-caption">Fictional records for demonstration only</div>', unsafe_allow_html=True)
    st.dataframe(data, use_container_width=True, hide_index=True)
    st.markdown('</div>', unsafe_allow_html=True)
    st.markdown('<div style="margin-top:16px" class="notice">All transaction references and amounts shown here are sample data. No real customer or payment information is used.</div>', unsafe_allow_html=True)

st.markdown('<div style="text-align:center;color:#9aa7b5;font-size:11px;margin-top:34px;padding-top:18px;border-top:1px solid #e8eef3">DUKAANFLOW · SIMPLE QR PAYMENTS & DIGITAL KHATA · EDUCATIONAL PROTOTYPE</div>', unsafe_allow_html=True)
