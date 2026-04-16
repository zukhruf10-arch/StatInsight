import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np
from sklearn.linear_model import LinearRegression

# 1. PAGE CONFIG & THEME
st.set_page_config(page_title="Universal Analytics Pro", page_icon="🌍", layout="wide")

# ELITE CUSTOM CSS
st.markdown("""
    <style>
    .stApp { background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%); }
    .hero-container { padding: 3rem; background: white; border-radius: 20px; box-shadow: 0 10px 25px rgba(0,0,0,0.05); text-align: center; margin-bottom: 2rem; }
    .hero-title { color: #004A99; font-size: 3rem !important; font-weight: 800; }
    .feature-card { background: white; padding: 20px; border-radius: 15px; border-top: 5px solid #004A99; text-align: center; box-shadow: 0 4px 6px rgba(0,0,0,0.05); height: 100%; }
    div[data-testid="stMetric"] { background-color: white; border-left: 5px solid #004A99 !important; border-radius: 10px; padding: 15px; box-shadow: 0 2px 4px rgba(0,0,0,0.05); }
    .stButton>button { background-color: #004A99; color: white; border-radius: 8px; width: 100%; border: none; font-weight: bold; }
    </style>
    """, unsafe_allow_html=True)

# SIDEBAR
with st.sidebar:
    st.markdown("## 📊 DATA PRO")
    st.title("BI Control Panel")
    uploaded_file = st.file_uploader("📤 Upload Business Dataset", type=["xlsx", "xls", "csv"])
    st.divider()
    
    if not uploaded_file:
        sample_csv = "Date,Revenue,Cost\n2023-01-01,5000,3000\n2023-02-01,6200,3200\n2023-03-01,7500,4000"
        st.download_button("📂 Download Sample CSV", data=sample_csv, file_name="sample.csv")
    
    st.caption("Version 7.0 - Premium Edition")
    st.write("---")
    
    # --- UPDATE YOUR EMAIL HERE ---
    contact_email = "zukhruf10@gmail.com"
    st.markdown(f'<a href="mailto:{contact_email}" style="text-decoration:none;"><div style="text-align:center; padding:10px; background-color:#004A99; color:white; border-radius:8px; font-weight:bold;">📞 Request Support</div></a>', unsafe_allow_html=True)

# --- UI LOGIC ---
if not uploaded_file:
    st.markdown("""<div class="hero-container"><h1 class="hero-title">🚀 Transform Data into Decisions</h1><p style="color:#555; font-size:1.2rem;">The most advanced universal analytics dashboard for Excel and CSV files.</p></div>""", unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)
    with col1: st.markdown("""<div class="feature-card"><h3>📊</h3><b>Automated Visuals</b><p>Instant bar, line, and scatter plots.</p></div>""", unsafe_allow_html=True)
    with col2: st.markdown("""<div class="feature-card"><h3>🔗</h3><b>Correlation Map</b><p>Find hidden links between your KPIs.</p></div>""", unsafe_allow_html=True)
    with col3: st.markdown("""<div class="feature-card"><h3>🤖</h3><b>AI Forecasting</b><p>Predict future trends with Machine Learning.</p></div>""", unsafe_allow_html=True)
else:
    try:
        if uploaded_file.name.endswith(".csv"):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)

        df = df.dropna(how='all').dropna(axis=1, how='all')
        df = df.loc[:, ~df.columns.str.contains('^Unnamed')]
        df.columns = [str(col).strip() for col in df.columns]
        numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
        categorical_cols = df.select_dtypes(exclude=[np.number]).columns.tolist()

        if numeric_cols:
            st.title("📈 Executive Data Summary")
            target = st.selectbox("Select Primary KPI:", numeric_cols)
            
            c1, c2, c3, c4 = st.columns(4)
            c1.metric(f"Total {target}", f"{df[target].sum():,.0f}")
            c2.metric("Average", f"{df[target].mean():,.2f}")
            c3.metric("Max Value", f"{df[target].max():,.0f}")
            c4.metric("Data Quality", f"{(1 - df[target].isna().mean())*100:.0f}%")

            t1, t2, t3, t4 = st.tabs(["📊 Visuals", "📝 Full Statistics", "🔗 Correlation", "🤖 AI Prediction"])
            
            with t1:
                x_ax = st.selectbox("Category (X):", categorical_cols + numeric_cols if categorical_cols else numeric_cols)
                st.plotly_chart(px.bar(df, x=x_ax, y=target, template="plotly_white", color_discrete_sequence=['#004A99']), width="stretch")
            
            with t2:
                st.subheader("💡 Automated Insights")
                if df[target].mean() > df[target].median():
                    st.info(f"**Analysis:** {target} is positively skewed. Higher extreme values are present.")
                else:
                    st.info(f"**Analysis:** {target} is fairly symmetric.")
                st.write(f"**Average {target}:** {df[target].mean():,.2f} | **Max {target}:** {df[target].max():,.2f}")
                st.divider()
                st.dataframe(df.describe().T.style.background_gradient(cmap='Blues'), width="stretch")
            
            with t3:
                if len(numeric_cols) > 1:
                    st.plotly_chart(px.imshow(df[numeric_cols].corr(), text_auto=".2f", color_continuous_scale='RdBu_r'), width="stretch")
            
            with t4:
                st.write("### AI-Powered Forecasting")
                if len(numeric_cols) >= 2:
                    feat_x = st.selectbox("Predict based on:", numeric_cols, index=0)
                    feat_y = st.selectbox("Forecast this:", numeric_cols, index=1)
                    m_df = df[[feat_x, feat_y]].dropna()
                    
                    if len(m_df) < 5:
                        st.warning("⚠️ Need at least 5 rows of data for prediction.")
                    else:
                        reg = LinearRegression().fit(m_df[[feat_x]], m_df[feat_y])
                        val = st.number_input(f"Enter {feat_x}:", value=float(m_df[feat_x].median()))
                        
                        # THE FIX: converting prediction to a simple float
                        pred_output = reg.predict(pd.DataFrame({feat_x: [val]}))[0]
                        
                        st.success(f"🤖 **AI Forecast:** Predicted {feat_y} is **{float(pred_output):,.2f}**")
                        st.plotly_chart(px.scatter(m_df, x=feat_x, y=feat_y, trendline="ols", template="plotly_white"), width="stretch")
    except Exception as e:
        st.error(f"Error reading file: {e}")
