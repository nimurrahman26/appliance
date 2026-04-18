import streamlit as st
import joblib
import pandas as pd

from monitor import get_usd_bdt, get_market_data
from forecast import forecast_prices, trend_signal

# -------------------------
# LOAD MODEL
# -------------------------
model = joblib.load("model.pkl")

# -------------------------
# PAGE CONFIG
# -------------------------
st.set_page_config(page_title="Appliance AI SaaS", layout="wide")

# -------------------------
# SIDEBAR (PAGE MENU)
# -------------------------
page = st.sidebar.selectbox("📂 Menu", [
    "🏠 Market Monitor",
    "📊 Forecast System"
])

# -------------------------
# LIVE DATA
# -------------------------
data = get_market_data()
usd_bdt = get_usd_bdt()

steel = st.sidebar.number_input("Steel", value=data["steel"])
aluminum = st.sidebar.number_input("Aluminum", value=data["aluminum"])
copper = st.sidebar.number_input("Copper", value=data["copper"])

product = st.sidebar.selectbox("Product", [
    "Washing Machine",
    "Electric Cooker",
    "Oven",
    "Gas Stove",
    "Cookware"
])

# -------------------------
# PRODUCT FACTOR
# -------------------------
factor = {
    "Washing Machine": 1.0,
    "Electric Cooker": 0.7,
    "Oven": 0.8,
    "Gas Stove": 0.6,
    "Cookware": 0.3
}

# ======================================================
# 🏠 PAGE 1: MARKET MONITOR
# ======================================================
if page == "🏠 Market Monitor":

    st.title("🏭 Market Monitoring System")

    if st.button("📊 Analyze Market"):

        input_df = pd.DataFrame([[steel, aluminum, copper, usd_bdt, 85]],
                                columns=["steel","aluminum","copper","usd_bdt","oil"])

        base_price = model.predict(input_df)[0]
        final_price = base_price * factor[product]

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Base Cost", f"৳{int(base_price)}")

        with col2:
            st.metric("Market Price", f"৳{int(final_price)}")

        with col3:
            st.metric("USD Price", f"${final_price/usd_bdt:.2f}")

        # BUSINESS SIGNAL
        if final_price > 40000:
            st.error("🔴 High Price Risk")
        else:
            st.success("🟢 Stable Market")

# ======================================================
# 📊 PAGE 2: FORECAST SYSTEM
# ======================================================
elif page == "📊 Forecast System":

    st.title("📈 AI Forecast System (30 Days)")

    input_df = pd.DataFrame([[steel, aluminum, copper, usd_bdt, 85]],
                            columns=["steel","aluminum","copper","usd_bdt","oil"])

    base_price = model.predict(input_df)[0]
    final_price = base_price * factor[product]

    days, forecast = forecast_prices(final_price)

    st.subheader("📊 Forecast Chart")
    st.line_chart(pd.DataFrame({"Price": forecast}))

    st.subheader("📌 Trend")
    st.info(trend_signal(forecast))

    st.subheader("💰 Future Price (30 Days)")
    st.success(f"৳{int(forecast[-1])}")