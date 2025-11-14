import streamlit as st
import random
from datetime import date
import requests
from deep_translator import GoogleTranslator

# ---------- TRANSLATION ----------
def translate_text(text, target_language):
    try:
        return GoogleTranslator(source='auto', target=target_language).translate(text)
    except Exception:
        return "⚠ Translation unavailable."

# ---------- FALLBACK COST PREDICTOR ----------
def predict_cost(days, activities, mode="Mixed"):
    return int(1200 * days + 300 * activities)

# ---------- FUNCTIONS ----------
def get_destination_info(destination):
    info = {
        "Goa": "Goa is a coastal paradise known for golden beaches, seafood, and vibrant nightlife.",
        "Delhi": "Delhi blends history with modern charm — from monuments to street food and markets.",
        "Paris": "Paris, the City of Lights, is famous for the Eiffel Tower, art, and romance.",
        "Tokyo": "Tokyo fuses tradition and technology — temples, neon lights, and futuristic vibes.",
        "Bangkok": "Bangkok delights travelers with ornate temples, floating markets, and spicy Thai food."
    }
    return info.get(destination, f"{destination} offers unique culture, nature, and adventures!")

def get_weather(destination):
    try:
        geo = requests.get(f"https://geocoding-api.open-meteo.com/v1/search?name={destination}&count=1").json()
        if not geo.get("results"):
            return "🌤 Weather info unavailable"
        lat, lon = geo["results"][0]["latitude"], geo["results"][0]["longitude"]
        data = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true").json()
        temp = data["current_weather"]["temperature"]
        return f"🌡 Current Temperature: {temp}°C"
    except Exception:
        return "🌤 Weather info unavailable"

def get_currency_and_lang(destination):
    mapping = {
        "India": ("Indian Rupee (INR)", "Hindi, English"),
        "France": ("Euro (EUR)", "French"),
        "Japan": ("Japanese Yen (JPY)", "Japanese"),
        "Thailand": ("Thai Baht (THB)", "Thai"),
        "USA": ("US Dollar (USD)", "English")
    }
    if destination.lower() in ["goa", "delhi"]:
        return mapping["India"]
    elif destination.lower() == "paris":
        return mapping["France"]
    elif destination.lower() == "tokyo":
        return mapping["Japan"]
    elif destination.lower() == "bangkok":
        return mapping["Thailand"]
    return ("Local Currency", "Local Language")

# ---------- CSS STYLING ----------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #ffe4ec, #ffd6e8);
    font-family: 'Poppins', sans-serif;
    color: #2f2f2f;
}

/* 🎨 Label text color for input fields */
label, .stTextInput label, .stNumberInput label, .stDateInput label {
    color: #8b1874 !important;
    font-weight: 700 !important;
    font-size: 16px !important;
}

/* Input & Dropdown unified style */
input, select, textarea, [data-baseweb="input"] input, [data-baseweb="select"] {
    border: 2px solid #ec4899 !important;
    border-radius: 10px !important;
    padding: 8px !important;
    background: linear-gradient(135deg, #f9a8d4, #fbc2eb) !important;
    color: #2f2f2f !important;
    font-weight: 600;
}

/* Buttons */
div.stButton > button {
    background: linear-gradient(135deg, #f472b6, #fbc2eb);
    border: none;
    border-radius: 12px;
    color: white;
    font-weight: 700;
    font-size: 16px;
    padding: 10px 25px;
    box-shadow: 0 5px 15px rgba(0,0,0,0.2);
    transition: all 0.3s ease-in-out;
}
div.stButton > button:hover {
    transform: scale(1.07);
    box-shadow: 0 8px 25px rgba(0,0,0,0.3);
}

/* Info Boxes */
.feature-block {
    border-radius: 14px;
    padding: 15px;
    margin: 12px 0;
    color: #fff;
    font-weight: 600;
    box-shadow: 0 4px 20px rgba(0,0,0,0.15);
}
.dest-info { background: linear-gradient(135deg, #84fab0, #8fd3f4); }
.summary-info { background: linear-gradient(135deg, #ff9a9e, #fecfef); color:#3c0a2e; }
.translated-box { background: linear-gradient(135deg, #a1c4fd, #c2e9fb); color:#1e1b4b; }
.itinerary-day { background: linear-gradient(135deg, #fbc2eb, #a6c1ee); color:#2f2f2f; }

h4 {
    color: #db2777;
    font-weight: 700;
    text-align: center;
}
</style>
""", unsafe_allow_html=True)

# ---------- APP HEADER ----------
st.title("💖 Smart Travel Planner AI")
st.markdown("<h4>🧳 Enter Your Travel Details</h4>", unsafe_allow_html=True)

# ---------- INPUT FIELDS ----------
col1, col2 = st.columns(2)
with col1:
    from_location = st.text_input("🏁 From:", "Delhi")
    to_location = st.text_input("🎯 To:", "Goa")
with col2:
    days = st.number_input("📅 Days:", min_value=1, max_value=30, value=5)
    budget = st.number_input("💰 Budget (₹):", min_value=1000, value=40000, step=1000)

travel_date = st.date_input("🗓 Start Date:", date.today())

# ---------- SESSION STATE ----------
if "show_plans" not in st.session_state:
    st.session_state["show_plans"] = False
if "selected_plan" not in st.session_state:
    st.session_state["selected_plan"] = None
if "plan_confirmed" not in st.session_state:
    st.session_state["plan_confirmed"] = False

# ---------- GENERATE BUTTON ----------
if st.button("🚀 Generate Smart Travel Plans", key="generate"):
    st.session_state["show_plans"] = True

# ---------- DISPLAY PLANS ----------
if st.session_state["show_plans"]:

    dest_info = get_destination_info(to_location)
    weather = get_weather(to_location)
    currency, lang = get_currency_and_lang(to_location)

    # --- Destination Info ---
    st.markdown(f"""
    <div class='feature-block dest-info'>
    <b>📍 Destination Info:</b><br>
    🌴 <b>{to_location}</b>: {dest_info}<br>
    {weather}<br>
    💱 <b>Currency:</b> {currency}<br>
    🗣 <b>Languages:</b> {lang}
    </div>
    """, unsafe_allow_html=True)

    # --- Translation ---
    st.markdown("<h4>🌐 Translate Info</h4>", unsafe_allow_html=True)
    language_map = {
        "🇬🇧 English": "en",
        "🇮🇳 Hindi (हिन्दी)": "hi",
        "🇫🇷 French (Français)": "fr",
        "🇪🇸 Spanish (Español)": "es",
        "🇯🇵 Japanese (日本語)": "ja",
        "🇹🇭 Thai (ไทย)": "th"
    }
    lang_name = st.selectbox("🌐 Choose Language:", list(language_map.keys()), key="lang_select")
    translated = translate_text(dest_info, language_map[lang_name])
    st.markdown(f"<div class='feature-block translated-box'>🌈 <b>Translated Info:</b><br><br>{translated}</div>", unsafe_allow_html=True)

    # --- Summary ---
    st.markdown(f"""
    <div class='feature-block summary-info'>
    🌍 <b>Trip Summary</b><br>
    🏁 {from_location} → 🎯 {to_location}<br>
    📅 {days} Days | 💰 ₹{budget}<br>
    🗓 {travel_date.strftime('%d %B %Y')}
    </div>
    """, unsafe_allow_html=True)

    # --- SMART PLANS ---
    st.markdown("<h4>💡 Smart Travel Plans</h4>", unsafe_allow_html=True)
    travel_prices = {"Flight": random.randint(2000, 8000), "Train": random.randint(500, 2000), "Bus": random.randint(300, 1500)}
    acc_prices = {"High": 5000, "Medium": 2500, "Low": 1500}
    modes = [("Flight", "High"), ("Train", "Medium"), ("Bus", "Low")]
    activities = [
        "Visit landmarks", "Try local food", "Relax on beach", "Explore museums",
        "Shop at local markets", "Watch sunset", "Cultural event", "Adventure sports"
    ]

    for i, (mode, hotel) in enumerate(modes):
        total = travel_prices[mode] + acc_prices[hotel]*days + predict_cost(days, 3)
        st.markdown(f"""
        <div class='feature-block' style='background: linear-gradient(135deg, #fad0c4, #ffd1ff);'>
        🧭 <b>Plan {i+1}</b><br>
        ✈ Mode: {mode}<br>
        🏨 Hotel: {hotel}<br>
        💵 Estimated Cost: ₹{total}
        </div>
        """, unsafe_allow_html=True)

        with st.expander(f"📜 Itinerary for Plan {i+1}", expanded=False):
            for d in range(1, days+1):
                st.markdown(f"<div class='itinerary-day'>🌅 <b>Day {d}:</b> {random.choice(activities)}</div>", unsafe_allow_html=True)

        if st.button(f"💖 Choose Plan {i+1}", key=f"choose_{i}"):
            st.session_state["selected_plan"] = {"index": i+1, "mode": mode, "hotel": hotel, "cost": total}

# ---------- SHOW SELECTED PLAN ----------
if st.session_state["selected_plan"]:
    p = st.session_state["selected_plan"]
    st.markdown(f"""
    <div class='feature-block summary-info'>
    💞 <b>Selected Plan {p['index']}</b><br>
    ✈ {p['mode']} | 🏨 {p['hotel']}<br>
    💰 Total: ₹{p['cost']}
    </div>
    """, unsafe_allow_html=True)

    if st.button("🌈 Confirm This Plan", key="confirm"):
        st.session_state["plan_confirmed"] = True
        st.balloons()

# ---------- CONFIRMATION ----------
if st.session_state["plan_confirmed"]:
    st.markdown("""
    <div class='feature-block dest-info' style='text-align:center; font-size:20px;'>
    🌸💜 Happy Journey! ✈️ Safe travels & beautiful memories! 💖
    </div>
    """, unsafe_allow_html=True)
