import streamlit as st
import requests

# 🔥 DARK CSS
st.markdown("""
<style>
.stApp {
    background-color: #000000;
    color: white;
}
html, body, [class*="css"]  {
    color: white !important;
}
.card {
    background-color: #1c1c1c;
    color: white;
    padding: 15px;
    border-radius: 12px;
    border: 1px solid #333;
    margin-bottom: 12px;
}
.good {
    color: #00FFAA;
    font-weight: bold;
}
.bad {
    color: #FF4B4B;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

st.title("🎉 Festiva AI Planner")

# Inputs
event = st.selectbox("Event Type", ["wedding", "birthday", "corporate"])
city = st.text_input("City", "Bangalore")
budget = st.number_input("Budget", value=1000000)

# Button
if st.button("Generate Plan"):

    url = f"http://127.0.0.1:8000/agent-plan?event={event}&budget={budget}&city={city}"

    try:
        response = requests.get(url)
        data = response.json()
    except:
        st.error("Backend not running")
        st.stop()
        # =========================
        # 🏆 FINAL RECOMMENDATION
        # =========================
        st.subheader("🏆 Final Recommendation")

        vendors = data.get("vendors", {})

        best_vendor = None
        best_score = 0
        best_category = ""

        for category, items in vendors.items():
            if items:
                top = items[0]  # already sorted
            if top["score"] > best_score:
                best_score = top["score"]
                best_vendor = top
                best_category = category

            if best_vendor:
                st.success(
                f"""
                🏆 Best Overall Vendor: {best_category.upper()} (Vendor {best_vendor['vendor_id']})
        
                💸 Price: ₹{best_vendor['price']}
                ⭐ Rating: {best_vendor['rating']}
                📊 Score: {best_vendor['score']}
        
                💡 Reason: Best balance of price and quality within your budget.
                """
            )
            else:
                st.warning("No vendors found")

    # 📋 PLAN
    st.subheader("📋 Plan")
    st.write(data.get("plan"))

    # 🏢 VENDORS
    st.subheader("🏢 Recommended Vendors")

    vendors = data.get("vendors", {})

    for category, items in vendors.items():
        st.markdown(f"### {category.upper()}")

        for i, v in enumerate(items):

            # 🔥 BEST VENDOR
            if i == 0:
                st.markdown(
                f"""
                <div class="card" style="border:2px solid #00FFAA">
                🏆 <b>BEST CHOICE</b><br><br>

                <b>Vendor {v['vendor_id']}</b><br>
                💸 ₹{v['price']}<br>
                ⭐ Rating: {v['rating']}<br>
                📊 Score: {v['score']}
                </div>
                """,
                unsafe_allow_html=True
            )
        else:
            st.markdown(
                f"""
                <div class="card">
                <b>Vendor {v['vendor_id']}</b><br>
                💸 ₹{v['price']}<br>
                ⭐ Rating: {v['rating']}<br>
                📊 Score: {v['score']}
                </div>
                """,
                unsafe_allow_html=True
            )

    # 💰 QUOTES (✅ NOW INSIDE BLOCK)
    st.subheader("💰 Quote Analysis")

    quotes = data.get("quotes", {})

    for category, items in quotes.items():
        st.markdown(f"### {category.upper()}")

        for q in items:

            status_class = "good" if q["status"] == "good deal" else "bad"

            st.markdown(
                f"""
                <div class="card">
                <b>Vendor {q['vendor_id']}</b><br><br>

                💸 Price: ₹{q['vendor_price']}<br>
                📊 Market: ₹{q['market_estimate']}<br>
                📉 Difference: {q['difference_percent']}%<br><br>

                <span class="{status_class}">{q['status']}</span><br>
                💡 {q['negotiation']}
                </div>
                """,
                unsafe_allow_html=True
            )

            # 🔥 ADD VISUAL BARS
            st.write("Price vs Market")

            st.progress(min(q["vendor_price"] / 1000000, 1.0))  # normalize
            st.caption(f"Vendor Price: ₹{q['vendor_price']}")

            st.progress(min(q["market_estimate"] / 1000000, 1.0))
            st.caption(f"Market Price: ₹{q['market_estimate']}")

            st.markdown("---")

    for category, items in quotes.items():
        st.markdown(f"### {category.upper()}")

        for q in items:

            status_class = "good" if q["status"] == "good deal" else "bad"

            st.markdown(
                f"""
                <div class="card">
                <b>Vendor {q['vendor_id']}</b><br><br>

                💸 Price: ₹{q['vendor_price']}<br>
                📊 Market: ₹{q['market_estimate']}<br>
                📉 Difference: {q['difference_percent']}%<br><br>

                <span class="{status_class}">{q['status']}</span><br>
                💡 {q['negotiation']}
                </div>
                """,
                unsafe_allow_html=True
            )