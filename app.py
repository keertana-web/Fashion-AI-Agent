import streamlit as st # type: ignore
import json
import random
import requests # type: ignore
from datetime import datetime

# ─── Page Config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="✨ VOGUE AI — Personal Stylist",
    page_icon="👗",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── Custom CSS ───────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,600;1,300;1,400&family=Montserrat:wght@300;400;500;600&display=swap');

html, body, [class*="css"] { font-family: 'Montserrat', sans-serif; }

.stApp { background: #0a0a0a; color: #f5f0e8; }

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #111 0%, #1a1a1a 100%);
    border-right: 1px solid #2a2a2a;
}
[data-testid="stSidebar"] * { color: #f5f0e8 !important; }

.hero-title {
    font-family: 'Cormorant Garamond', serif;
    font-size: 4rem; font-weight: 300;
    letter-spacing: 0.3em; color: #c9a96e;
    text-align: center; line-height: 1.1;
    margin-bottom: 0; text-transform: uppercase;
    text-shadow: 0 0 10px #c9a96e, 0 0 20px #c9a96e88, 0 0 30px #c9a96e44;
    animation: glow 2s ease-in-out infinite;
}
@keyframes glow {
    0%, 100% { text-shadow: 0 0 10px #c9a96e, 0 0 20px #c9a96e88, 0 0 30px #c9a96e44; }
    50% { text-shadow: 0 0 20px #c9a96e, 0 0 40px #c9a96e99, 0 0 60px #c9a96e66; }
}
.hero-sub {
    font-size: 0.7rem; letter-spacing: 0.4em; color: #888;
    text-align: center; text-transform: uppercase;
    margin-top: 0.3rem; margin-bottom: 2rem;
}
.divider { border: none; border-top: 1px solid #2a2a2a; margin: 1rem 0 2rem 0; }
.gold-divider {
    border: none; height: 1px;
    background: linear-gradient(90deg, transparent, #c9a96e, transparent);
    margin: 1.5rem 0;
}

.weather-card {
    background: linear-gradient(135deg, #0f0f1a 0%, #1a1a2e 100%);
    border: 1px solid #c9a96e33;
    border-radius: 8px; padding: 1rem 1.2rem;
    display: flex; align-items: center; gap: 1rem;
    margin-bottom: 1rem;
}
.weather-icon { font-size: 2.5rem; }
.weather-temp { font-family: 'Cormorant Garamond', serif; font-size: 2rem; color: #c9a96e; }
.weather-desc { font-size: 0.72rem; color: #888; letter-spacing: 0.1em; text-transform: uppercase; }
.weather-city { font-size: 0.8rem; color: #ccc; letter-spacing: 0.15em; }

.outfit-card {
    background: linear-gradient(135deg, #161616 0%, #1e1e1e 100%);
    border: 1px solid #2a2a2a; border-radius: 2px;
    padding: 1.5rem; margin-bottom: 1rem;
    position: relative; overflow: hidden;
}
.outfit-card::before {
    content: ''; position: absolute; top: 0; left: 0;
    width: 3px; height: 100%;
    background: linear-gradient(180deg, #c9a96e, #8b6914);
}
.look-tag {
    display: inline-block; background: #c9a96e22;
    border: 1px solid #c9a96e44; color: #c9a96e;
    font-size: 0.65rem; letter-spacing: 0.2em;
    text-transform: uppercase; padding: 0.2rem 0.6rem;
    border-radius: 1px; margin-bottom: 0.8rem;
}
.item-pill {
    display: inline-block; background: #252525;
    border: 1px solid #333; color: #ccc;
    font-size: 0.7rem; letter-spacing: 0.1em;
    padding: 0.2rem 0.7rem; border-radius: 20px; margin: 0.15rem;
}
.style-score {
    font-family: 'Cormorant Garamond', serif;
    font-size: 2.5rem; color: #c9a96e; font-weight: 300;
}

.stButton > button {
    background: linear-gradient(135deg, #c9a96e 0%, #8b6914 100%);
    color: #0a0a0a; border: none; border-radius: 1px;
    font-family: 'Montserrat', sans-serif; font-size: 0.7rem;
    font-weight: 600; letter-spacing: 0.25em; text-transform: uppercase;
    padding: 0.7rem 2rem; width: 100%; transition: all 0.3s ease;
}
.stButton > button:hover {
    background: linear-gradient(135deg, #dbb87e 0%, #c9a96e 100%);
    transform: translateY(-1px); box-shadow: 0 4px 20px #c9a96e33;
}

.stSelectbox label, .stMultiSelect label, .stTextInput label,
.stSlider label, .stTextArea label {
    color: #ffffff !important; font-size: 0.7rem !important;
    letter-spacing: 0.1em !important; text-transform: uppercase !important;
    font-weight: 500 !important;
}

[data-testid="stSidebar"] .stSelectbox label,
[data-testid="stSidebar"] .stTextInput label,
[data-testid="stSidebar"] .stMultiSelect label {
    color: #000 !important;
    font-weight: 600 !important;
    font-size: 0.75rem !important;
}

[data-testid="stSidebar"] input,
[data-testid="stSidebar"] select,
[data-testid="stSidebar"] textarea {
    color: black !important;
    background-color: #f5f5f5 !important;
}

[data-testid="stSidebar"] .stSelectbox > div {
    color: #000 !important;
}

[data-testid="stSidebar"] .stSelectbox > div > div {
    color: #000 !important;
}

[data-testid="stSidebar"] .stSelectbox > div > div > div {
    color: #000 !important;
}

[data-testid="stSidebar"] .stSelectbox [data-baseweb="select"],
[data-testid="stSidebar"] .stSelectbox [data-baseweb="select"] * {
    color: #000 !important;
    caret-color: #000 !important;
}

[data-testid="stSidebar"] [role="combobox"] {
    color: #000 !important;
    background-color: #f5f5f5 !important;
}

[data-testid="stSidebar"] [role="button"] div,
[data-testid="stSidebar"] [role="button"] span {
    color: #000 !important;
}

[data-testid="stSidebar"] input::placeholder {
    color: #999 !important;
}

[data-testid="stSidebar"] input[type="text"],
[data-testid="stSidebar"] input[type="password"] {
    color: #000 !important;
    background-color: #f5f5f5 !important;
}

[data-testid="stSidebar"] .stMultiSelect [data-baseweb="multi-select"] {
    color: #000 !important;
}

[data-testid="stSidebar"] .stSelectbox [role="button"] {
    color: #000 !important;
    background-color: #f5f5f5 !important;
}

[data-testid="stSidebar"] .stSelectbox [role="button"] span {
    color: #000 !important;
}

[data-testid="stSidebar"] [data-baseweb="select"] {
    color: #000 !important;
}

[data-testid="stSidebar"] [data-baseweb="select"] span {
    color: #000 !important;
}

[data-testid="stSidebar"] [data-baseweb="select"] div {
    color: #000 !important;
}

[data-testid="stSidebar"] .stSelectbox div[data-baseweb="select"] {
    color: #000 !important;
}

[data-testid="stSidebar"] .stSelectbox [role="button"]:has-text {
    color: #000 !important;
}

.section-label {
    font-size: 0.6rem; letter-spacing: 0.35em;
    text-transform: uppercase; color: #c9a96e;
    font-weight: 600; margin-bottom: 0.5rem;
}
.chat-stylist {
    background: #161616; border-left: 2px solid #c9a96e;
    padding: 1rem 1.2rem; border-radius: 0 4px 4px 0;
    margin: 1rem 0; line-height: 1.7; color: #ddd;
    font-style: italic; font-family: 'Cormorant Garamond', serif;
    font-size: 1.05rem;
}
.memory-badge {
    background: #1a1a1a; border: 1px solid #333; border-radius: 2px;
    padding: 0.5rem 0.8rem; font-size: 0.7rem; color: #aaa;
    letter-spacing: 0.1em; margin-bottom: 0.4rem;
}
.api-badge {
    background: #0f1a0f; border: 1px solid #2a4a2a; border-radius: 4px;
    padding: 0.4rem 0.8rem; font-size: 0.68rem; color: #7a9a7a;
    letter-spacing: 0.1em; margin-bottom: 0.3rem; display: inline-block;
}

/* Ensure selected options in sidebar are black, not gold */
[data-testid="stSidebar"] .stSelectbox div span,
[data-testid="stSidebar"] .stSelectbox button div,
[data-testid="stSidebar"] .stSelectbox button span {
    color: #000 !important;
}
</style>
""", unsafe_allow_html=True)

# ─── Session State ─────────────────────────────────────────────────────────────
for key, default in {
    "preferences": {},
    "history": [],
    "current_outfit": None,
    "chat_history": [],
    "weather_data": None,
    "groq_key": "",
    "weather_key": "",
}.items():
    if key not in st.session_state:
        st.session_state[key] = default

# ─── Outfit Images (Unsplash free CDN) ────────────────────────────────────────
OUTFIT_IMAGES = {
    "casual": [
        "https://images.unsplash.com/photo-1516762689617-e1cffcef479d?w=700&q=85",
        "https://images.unsplash.com/photo-1529139574466-a303027c1d8b?w=700&q=85",
        "https://images.unsplash.com/photo-1487412720507-e7ab37603c6f?w=700&q=85",
    ],
    "formal": [
        "https://images.unsplash.com/photo-1490481651871-ab68de25d43d?w=700&q=85",
        "https://images.unsplash.com/photo-1539109136881-3be0616acf4b?w=700&q=85",
        "https://images.unsplash.com/photo-1515886657613-9f3515b0c78f?w=700&q=85",
    ],
    "business": [
        "https://images.unsplash.com/photo-1573497019940-1c28c88b4f3e?w=700&q=85",
        "https://images.unsplash.com/photo-1617922001439-4a2e6562f328?w=700&q=85",
        "https://images.unsplash.com/photo-1580651315530-69c8e0026377?w=700&q=85",
    ],
    "party": [
        "https://images.unsplash.com/photo-1566174053879-31528523f8ae?w=700&q=85",
        "https://images.unsplash.com/photo-1596783074918-c84cb06531ca?w=700&q=85",
        "https://images.unsplash.com/photo-1541101767792-f9b2b1c4f127?w=700&q=85",
    ],
    "outdoor": [
        "https://images.unsplash.com/photo-1509631179647-0177331693ae?w=700&q=85",
        "https://images.unsplash.com/photo-1469334031218-e382a71b716b?w=700&q=85",
        "https://images.unsplash.com/photo-1485968579580-b6d095142e6e?w=700&q=85",
    ],
    "date": [
        "https://images.unsplash.com/photo-1518895949257-7621c3c786d7?w=700&q=85",
        "https://images.unsplash.com/photo-1496747611176-843222e1e57c?w=700&q=85",
        "https://images.unsplash.com/photo-1522337360788-8b13dee7a37e?w=700&q=85",
    ],
    "beach": [
        "https://images.unsplash.com/photo-1507525428034-b723cf961d3e?w=700&q=85",
        "https://images.unsplash.com/photo-1524863479829-916d8e77f114?w=700&q=85",
        "https://images.unsplash.com/photo-1475180098004-ca77a66827be?w=700&q=85",
    ],
    "gym": [
        "https://images.unsplash.com/photo-1517836357463-d25dfeac3438?w=700&q=85",
        "https://images.unsplash.com/photo-1571019613454-1cb2f99b2d8b?w=700&q=85",
        "https://images.unsplash.com/photo-1534438327276-14e5300c3a48?w=700&q=85",
    ],
    "default": [
        "https://images.unsplash.com/photo-1483985988355-763728e1935b?w=700&q=85",
        "https://images.unsplash.com/photo-1445205170230-053b83016050?w=700&q=85",
        "https://images.unsplash.com/photo-1479936343636-73cdc5aae0c3?w=700&q=85",
    ],
    "wedding guest": [
        "https://images.unsplash.com/photo-1507526341050-48c12ba3212f?w=700&q=85",
        "https://images.unsplash.com/photo-1550614000-4b86dbee891b?w=700&q=85",
        "https://images.unsplash.com/photo-1595429676160-cf4ee26b10a3?w=700&q=85",
    ]
}

WEATHER_ICONS = {
    "Clear": "☀️", "Clouds": "☁️", "Rain": "🌧️",
    "Drizzle": "🌦️", "Thunderstorm": "⛈️", "Snow": "❄️",
    "Mist": "🌫️", "Fog": "🌫️", "Haze": "🌫️",
}

def get_outfit_image(occasion: str) -> str:
    occ = occasion.lower()
    for key in OUTFIT_IMAGES:
        if key in occ:
            return random.choice(OUTFIT_IMAGES[key])
    return random.choice(OUTFIT_IMAGES["default"])

# ─── OpenWeatherMap ────────────────────────────────────────────────────────────
def fetch_weather(city: str, api_key: str) -> dict | None:
    try:
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
        r = requests.get(url, timeout=8)
        if r.status_code == 200:
            data = r.json()
            main = data["weather"][0]["main"]
            desc = data["weather"][0]["description"].title()
            temp = round(data["main"]["temp"])
            feels = round(data["main"]["feels_like"])
            humidity = data["main"]["humidity"]
            icon = WEATHER_ICONS.get(main, "🌤️")
            # Convert to a weather label for stylist
            if temp >= 30:
                weather_label = f"Hot & Sunny ({temp}°C)"
            elif temp >= 22:
                weather_label = f"Warm ({temp}°C)"
            elif temp >= 15:
                weather_label = f"Mild ({temp}°C)"
            elif temp >= 8:
                weather_label = f"Cool ({temp}°C)"
            else:
                weather_label = f"Cold ({temp}°C)"
            if main in ("Rain", "Drizzle", "Thunderstorm"):
                weather_label = f"Rainy / Wet ({temp}°C)"
            if main == "Snow":
                weather_label = f"Snowy / Freezing ({temp}°C)"
            return {
                "city": data["name"],
                "country": data["sys"]["country"],
                "temp": temp, "feels": feels,
                "humidity": humidity, "desc": desc,
                "main": main, "icon": icon,
                "weather_label": weather_label,
            }
    except Exception:
        pass
    return None

# ─── Groq LLM ─────────────────────────────────────────────────────────────────
GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "openai/gpt-oss-20b"

def call_groq(system: str, user: str, api_key: str, max_tokens: int = 1500) -> str:
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }
    payload = {
        "model": GROQ_MODEL,
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
        "max_tokens": max_tokens,
        "temperature": 0.85,
    }
    r = requests.post(GROQ_API_URL, headers=headers, json=payload, timeout=30)
    try:
        r.raise_for_status()
    except requests.exceptions.HTTPError as err:
        raise RuntimeError(
            f"Groq request failed {r.status_code}: {r.text.strip() or err}"
        ) from err
    return r.json()["choices"][0]["message"]["content"]

def generate_outfit(occasion, weather, style_prefs, body_type, color_prefs, budget, gender, groq_key):
    prefs_str = json.dumps(st.session_state.preferences, indent=2)

    system = """You are VOGUE AI, an elite personal fashion stylist with 20 years of experience.
You give specific, actionable outfit advice with exact clothing items and styling tips.

CRITICAL: Respond ONLY with a valid JSON object. No preamble, no markdown fences, no explanation.
Use this exact structure:
{
  "outfit_name": "Creative outfit name",
  "tagline": "One evocative sentence",
  "stylist_note": "Personal note from stylist, 2-3 sentences, warm and expert",
  "pieces": [
    {"item": "Item name", "description": "Specific description", "color": "Color", "tip": "Styling tip"}
  ],
  "accessories": ["accessory 1", "accessory 2", "accessory 3"],
  "shoes": "Specific shoe recommendation",
  "color_palette": ["color1", "color2", "color3"],
  "occasion_rating": 9,
  "style_score": 8,
  "care_tip": "One care/maintenance tip",
  "alternative": "Budget-friendly alternative suggestion"
}"""

    user = f"""Create a complete outfit for:
- Occasion: {occasion}
- Weather/Temperature: {weather}
- Gender/Style: {gender}
- Style Preferences: {', '.join(style_prefs) if style_prefs else 'No preference'}
- Body Type: {body_type}
- Preferred Colors: {', '.join(color_prefs) if color_prefs else 'Open to suggestions'}
- Budget: {budget}
- Remembered Preferences: {prefs_str if prefs_str != '{}' else 'None yet'}

Make it specific, fashionable, and perfectly suited to the occasion and weather.
Respond ONLY with the JSON object."""

    raw = call_groq(system, user, groq_key)
    cleaned = raw.strip()
    if cleaned.startswith("```"):
        parts = cleaned.split("```")
        cleaned = parts[1] if len(parts) > 1 else cleaned
        if cleaned.startswith("json"):
            cleaned = cleaned[4:]
    cleaned = cleaned.strip().strip("`").strip()
    return json.loads(cleaned)

def chat_with_stylist(user_message: str, groq_key: str) -> str:
    history_str = "\n".join([
        f"{m['role'].title()}: {m['content']}"
        for m in st.session_state.chat_history[-6:]
    ])
    outfit_ctx = json.dumps(st.session_state.current_outfit, indent=2) \
        if st.session_state.current_outfit else "No outfit generated yet"

    system = """You are VOGUE AI, an elite personal fashion stylist.
Be warm, knowledgeable, and specific. Give fashion advice with confidence and personality.
Keep responses to 2-4 sentences. Speak like a trusted fashion expert friend."""

    user = f"""Current outfit: {outfit_ctx}

Conversation:
{history_str}

User: {user_message}"""

    return call_groq(system, user, groq_key, max_tokens=400)

# ─── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown('<div class="section-label">⚙ API Keys</div>', unsafe_allow_html=True)
    st.markdown('<div class="api-badge">🟢 Groq — Free at console.groq.com</div>', unsafe_allow_html=True)
    groq_key_input = st.text_input("Groq API Key", type="password",
        placeholder="gsk_...", value=st.session_state.groq_key)
    if groq_key_input:
        st.session_state.groq_key = groq_key_input

    st.markdown('<div class="api-badge">🌤 OpenWeatherMap — Free at openweathermap.org</div>', unsafe_allow_html=True)
    weather_key_input = st.text_input("OpenWeather API Key (optional)", type="password",
        placeholder="For live weather...", value=st.session_state.weather_key)
    if weather_key_input:
        st.session_state.weather_key = weather_key_input

    city_input = st.text_input("📍 Your city (for live weather)", placeholder="e.g. Mumbai, London, New York")
    if city_input and st.session_state.weather_key:
        if st.button("🌤 Fetch Live Weather"):
            with st.spinner("Getting weather..."):
                wd = fetch_weather(city_input, st.session_state.weather_key)
                if wd:
                    st.session_state.weather_data = wd
                    st.success(f"Got weather for {wd['city']}!")
                else:
                    st.error("City not found. Check spelling or API key.")
    elif city_input and not st.session_state.weather_key:
        st.caption("Add OpenWeather API key above for live weather.")

    st.markdown('<div class="gold-divider"></div>', unsafe_allow_html=True)
    st.markdown('<div class="section-label">✦ Style Profile</div>', unsafe_allow_html=True)

    gender = st.selectbox("Style for", ["Women", "Men", "Non-binary / Gender-fluid"])
    body_type = st.selectbox("Body Type", [
        "Prefer not to say", "Petite", "Tall", "Athletic", "Curvy",
        "Straight / Rectangle", "Pear", "Apple", "Hourglass"
    ])

    st.markdown('<div class="gold-divider"></div>', unsafe_allow_html=True)
    st.markdown('<div class="section-label">✦ Style Memory</div>', unsafe_allow_html=True)

    if st.session_state.preferences:
        for k, v in st.session_state.preferences.items():
            st.markdown(
                f'<div class="memory-badge">◆ {k}: <span style="color:#c9a96e">{v}</span></div>',
                unsafe_allow_html=True
            )
    else:
        st.markdown('<div style="color:#555;font-size:0.75rem;letter-spacing:0.1em">No preferences saved yet</div>',
                    unsafe_allow_html=True)

    st.markdown('<div class="gold-divider"></div>', unsafe_allow_html=True)
    if st.button("🗑 Clear Memory"):
        st.session_state.preferences = {}
        st.rerun()
    if st.button("🔄 New Session"):
        st.session_state.current_outfit = None
        st.session_state.chat_history = []
        st.session_state.weather_data = None
        st.rerun()

# ─── Header ────────────────────────────────────────────────────────────────────
st.markdown('<div class="hero-title">Virtual Fashion Stylist Agent</div>', unsafe_allow_html=True)
st.markdown('<div class="hero-sub">AI-Powered Personal Styling · Powered by Groq · Free Forever</div>',
            unsafe_allow_html=True)

st.markdown(
    '<div style="background:linear-gradient(135deg, #0f1a0f 0%, #1a0f0f 100%);border:1px solid #c9a96e33;'
    'border-radius:8px;padding:1.5rem;margin:1.5rem 0;color:#ddd;font-size:0.85rem;line-height:1.8;text-align:center;'
    'letter-spacing:0.05em">'
    'Your intelligent personal fashion companion powered by advanced AI. Transform your wardrobe with customized outfit '
    'recommendations tailored to your style, budget, and weather. Discover fashion insights, get real-time styling advice, '
    'and build a cohesive wardrobe that matches your unique personality. Let our AI agent elevate your fashion game effortlessly.'
    '</div>',
    unsafe_allow_html=True
)

st.markdown('<hr class="divider">', unsafe_allow_html=True)

# ─── Stylist Chat (TOP SECTION) ──────────────────────────────────────────────
st.markdown('<div class="section-label">✦ Ask Your Stylist</div>', unsafe_allow_html=True)
st.markdown(
    '<div style="color:#666;font-size:0.75rem;letter-spacing:0.1em;margin-bottom:1rem">'
    'Ask styling questions, request tweaks, or get fashion advice</div>',
    unsafe_allow_html=True
)

for msg in st.session_state.chat_history:
    if msg["role"] == "user":
        st.markdown(
            f'<div style="text-align:right;margin:0.5rem 0">'
            f'<span style="background:#222;border:1px solid #333;color:#ddd;padding:0.5rem 1rem;'
            f'border-radius:20px 20px 4px 20px;font-size:0.82rem;display:inline-block">'
            f'{msg["content"]}</span></div>',
            unsafe_allow_html=True
        )
    else:
        st.markdown(f'<div class="chat-stylist">{msg["content"]}</div>', unsafe_allow_html=True)

chat_c1, chat_c2 = st.columns([4, 1])
with chat_c1:
    user_q = st.text_input("Stylist question", placeholder="e.g. Can I make this more casual? What bag should I carry?",
                            label_visibility="collapsed", key="chat_input")
with chat_c2:
    ask_clicked = st.button("Ask ✦")

if ask_clicked and user_q:
    if not st.session_state.groq_key:
        st.error("Add your Groq API key in the sidebar.")
    else:
        st.session_state.chat_history.append({"role": "user", "content": user_q})
        with st.spinner("Styling advice incoming..."):
            reply = chat_with_stylist(user_q, st.session_state.groq_key)
        st.session_state.chat_history.append({"role": "assistant", "content": reply})
        st.rerun()

# ─── Quick Prompts ────────────────────────────────────────────────────────────
st.markdown('<div class="section-label" style="margin-top:1rem">✦ Quick Style Questions</div>', unsafe_allow_html=True)
qcols = st.columns(4)
for i, (col, prompt) in enumerate(zip(qcols, [
    "Make it more casual", "What jewelry works best?",
    "How to style my hair?", "Suggest a bag to match"
])):
    with col:
        if st.button(prompt, key=f"quick_{i}"):
            if not st.session_state.groq_key:
                st.error("Add your Groq API key.")
            else:
                st.session_state.chat_history.append({"role": "user", "content": prompt})
                with st.spinner("..."):
                    reply = chat_with_stylist(prompt, st.session_state.groq_key)
                st.session_state.chat_history.append({"role": "assistant", "content": reply})
                st.rerun()

st.markdown('<div class="gold-divider"></div>', unsafe_allow_html=True)

# Show weather card and input controls on right side
chat_col, input_col = st.columns([1.5, 1], gap="large")

with input_col:
    st.markdown('<div class="section-label">✦ Style Me</div>', unsafe_allow_html=True)
    
    # Show weather card if fetched
    if st.session_state.weather_data:
        wd = st.session_state.weather_data
        st.markdown(f"""
        <div class="weather-card" style="margin-bottom: 1rem">
            <div class="weather-icon">{wd['icon']}</div>
            <div>
                <div class="weather-city">📍 {wd['city']}, {wd['country']}</div>
                <div class="weather-temp">{wd['temp']}°C</div>
                <div class="weather-desc">{wd['desc']} · Feels like {wd['feels']}°C · Humidity {wd['humidity']}%</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown('<div class="section-label">✦ The Occasion</div>', unsafe_allow_html=True)
    occasion = st.selectbox("What's the occasion?", [
        "Casual Day Out", "Business Meeting", "Formal Event / Gala",
        "Date Night", "Job Interview", "Wedding Guest",
        "Outdoor Adventure", "Beach / Resort", "Gym / Activewear",
        "Cocktail Party", "Art Gallery Opening", "Travel / Airport"
    ])

    # Auto-fill weather from live data OR let user pick manually
    weather_options = [
        "Hot & Sunny (30°C+)", "Warm (20-30°C)", "Mild (15-20°C)",
        "Cool (10-15°C)", "Cold (0-10°C)", "Rainy / Wet", "Snowy / Freezing"
    ]
    if st.session_state.weather_data:
        auto_label = st.session_state.weather_data["weather_label"]
        # Find closest match
        default_idx = 1
        for i, opt in enumerate(weather_options):
            if any(w in auto_label for w in ["Hot", "Warm", "Mild", "Cool", "Cold", "Rain", "Snow"]):
                for j, o in enumerate(weather_options):
                    first_word = auto_label.split()[0]
                    if first_word in o:
                        default_idx = j
                        break
                break
        weather = st.selectbox("Today's Weather", weather_options, index=default_idx,
                               help="Auto-filled from live weather ✓")
    else:
        weather = st.selectbox("Today's Weather", weather_options)

    budget = st.select_slider("Budget Range", options=[
        "Budget (Under ₹2,000)", "Affordable (₹2,000–5,000)",
        "Mid-range (₹5,000–15,000)", "Premium (₹15,000–40,000)", "Luxury (₹40,000+)"
    ], value="Mid-range (₹5,000–15,000)")

    st.markdown('<div class="section-label">✦ Your Style</div>', unsafe_allow_html=True)
    style_prefs = st.multiselect("Style Aesthetic", [
        "Minimalist", "Classic / Timeless", "Bohemian", "Streetwear",
        "Preppy", "Romantic / Feminine", "Edgy / Rock", "Sporty",
        "Vintage / Retro", "Maximalist", "Cottagecore", "Dark Academia"
    ], max_selections=3)

    color_prefs = st.multiselect("Preferred Colors", [
        "Neutrals (Black, White, Beige)", "Earth Tones", "Navy & Blues",
        "Pastels", "Bold & Bright", "Jewel Tones", "Monochromes", "Prints & Patterns"
    ], max_selections=3)

    avoid = st.text_input("Anything to avoid?", placeholder="e.g., tight clothes, bright colors...")

with chat_col:
    st.markdown('<div class="section-label">✦ Your Preferences</div>', unsafe_allow_html=True)
    if st.session_state.preferences:
        for key, value in st.session_state.preferences.items():
            st.markdown(f'<div class="memory-badge">{key}: {value}</div>', unsafe_allow_html=True)
    else:
        st.markdown('<div style="color:#666;font-size:0.75rem">No preferences saved yet</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="gold-divider"></div>', unsafe_allow_html=True)
    
    st.markdown('<div class="section-label">✦ Fashion Tips</div>', unsafe_allow_html=True)
    tips = [
        "💡 Balance fitted pieces with relaxed silhouettes",
        "🎨 Use the 60-30-10 color rule for outfits",
        "👢 Neutral shoes work with almost everything",
        "✨ Accessories can transform your entire look",
        "👔 Quality fabrics elevate any outfit",
        "🌈 Mix and match from your base colors"
    ]
    for tip in tips:
        st.markdown(f'<div style="color:#aaa;font-size:0.75rem;padding:0.4rem 0;border-left:2px solid #c9a96e44;padding-left:0.6rem">{tip}</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="gold-divider"></div>', unsafe_allow_html=True)
    
    st.markdown('<div class="section-label">✦ Popular Combos</div>', unsafe_allow_html=True)
    combos = [
        ("Neutral Base", "Black, White, Beige, Gray"),
        ("Earth Tones", "Terracotta, Olive, Rust, Camel"),
        ("Jewel Tones", "Emerald, Sapphire, Amethyst"),
        ("Pastels", "Blush, Mint, Lavender, Cream"),
        ("Bold Look", "Navy, Gold, White")
    ]
    for combo_name, colors in combos:
        st.markdown(f'<div class="memory-badge">◆ {combo_name}: {colors}</div>', unsafe_allow_html=True)

st.markdown('<div class="gold-divider"></div>', unsafe_allow_html=True)

# ─── Generate ──────────────────────────────────────────────────────────────────
_, gen_col, _ = st.columns([1, 2, 1])
with gen_col:
    generate_clicked = st.button("✦ Style Me Now ✦")

if generate_clicked:
    if not st.session_state.groq_key:
        st.error("Please enter your Groq API key in the sidebar. Get one free at console.groq.com")
        st.stop()

    # Save to memory
    if style_prefs:
        st.session_state.preferences["Aesthetic"] = ", ".join(style_prefs)
    if color_prefs:
        st.session_state.preferences["Colors"] = ", ".join(color_prefs)
    if body_type != "Prefer not to say":
        st.session_state.preferences["Body Type"] = body_type
    if avoid:
        st.session_state.preferences["Avoids"] = avoid
    st.session_state.preferences["Gender"] = gender

    with st.spinner("Curating your perfect look..."):
        try:
            outfit = generate_outfit(
                occasion, weather, style_prefs, body_type,
                color_prefs, budget, gender, st.session_state.groq_key
            )
            st.session_state.current_outfit = outfit
        except Exception as e:
            st.error(f"Styling error: {e}")
            st.stop()

# ─── Outfit Display ────────────────────────────────────────────────────────────
if st.session_state.current_outfit:
    outfit = st.session_state.current_outfit
    st.markdown('<div class="gold-divider"></div>', unsafe_allow_html=True)

    st.markdown(
        f'<div style="font-family:Cormorant Garamond,serif;font-size:2.2rem;font-weight:300;color:#c9a96e;letter-spacing:0.1em">'
        f'{outfit.get("outfit_name","Your Look")}</div>', unsafe_allow_html=True
    )
    st.markdown(
        f'<div style="color:#888;font-size:0.8rem;letter-spacing:0.2em;font-style:italic;margin-bottom:1rem">'
        f'{outfit.get("tagline","")}</div>', unsafe_allow_html=True
    )
    st.markdown(f'<div class="chat-stylist">"{outfit.get("stylist_note","")}"</div>', unsafe_allow_html=True)

    img_col, detail_col = st.columns([1, 1.4], gap="large")

    with img_col:
        img_url = get_outfit_image(occasion)
        st.image(img_url, use_container_width=True, caption="Style Inspiration · Unsplash")

        # Live weather overlay if available
        if st.session_state.weather_data:
            wd = st.session_state.weather_data
            st.markdown(
                f'<div style="background:#0f0f1a;border:1px solid #c9a96e22;border-radius:4px;padding:0.6rem 1rem;'
                f'font-size:0.72rem;color:#c9a96e;letter-spacing:0.1em;margin-top:0.5rem">'
                f'{wd["icon"]} Styled for {wd["city"]} · {wd["temp"]}°C {wd["desc"]}</div>',
                unsafe_allow_html=True
            )

        st.markdown('<div class="section-label" style="margin-top:1rem">✦ Color Palette</div>', unsafe_allow_html=True)
        palette = outfit.get("color_palette", [])
        st.markdown(' '.join([f'<span class="item-pill">◆ {c}</span>' for c in palette]), unsafe_allow_html=True)

        s1, s2 = st.columns(2)
        with s1:
            st.markdown(
                f'<div class="section-label" style="margin-top:1rem">Occasion Fit</div>'
                f'<div class="style-score">{outfit.get("occasion_rating","9")}/10</div>',
                unsafe_allow_html=True
            )
        with s2:
            st.markdown(
                f'<div class="section-label" style="margin-top:1rem">Style Score</div>'
                f'<div class="style-score">{outfit.get("style_score","8")}/10</div>',
                unsafe_allow_html=True
            )

    with detail_col:
        st.markdown('<div class="section-label">✦ The Look</div>', unsafe_allow_html=True)
        for piece in outfit.get("pieces", []):
            st.markdown(f"""
            <div class="outfit-card">
                <div class="look-tag">{piece.get('color','')}</div>
                <div style="font-size:0.95rem;font-weight:500;color:#f5f0e8;margin-bottom:0.3rem">{piece.get('item','')}</div>
                <div style="font-size:0.8rem;color:#aaa;margin-bottom:0.5rem">{piece.get('description','')}</div>
                <div style="font-size:0.72rem;color:#c9a96e;letter-spacing:0.05em">💡 {piece.get('tip','')}</div>
            </div>
            """, unsafe_allow_html=True)

        if outfit.get("shoes"):
            st.markdown(
                f'<div class="section-label">✦ Footwear</div>'
                f'<div style="color:#ddd;font-size:0.85rem;padding:0.5rem 0">{outfit["shoes"]}</div>',
                unsafe_allow_html=True
            )

        accessories = outfit.get("accessories", [])
        if accessories:
            st.markdown('<div class="section-label">✦ Accessories</div>', unsafe_allow_html=True)
            st.markdown(' '.join([f'<span class="item-pill">{a}</span>' for a in accessories]), unsafe_allow_html=True)

    st.markdown('<div class="gold-divider"></div>', unsafe_allow_html=True)
    tc, ac = st.columns(2)
    with tc:
        st.markdown(
            f'<div class="section-label">✦ Care Tip</div>'
            f'<div style="color:#aaa;font-size:0.8rem;line-height:1.6">{outfit.get("care_tip","")}</div>',
            unsafe_allow_html=True
        )
    with ac:
        st.markdown(
            f'<div class="section-label">✦ Budget Alternative</div>'
            f'<div style="color:#aaa;font-size:0.8rem;line-height:1.6">{outfit.get("alternative","")}</div>',
            unsafe_allow_html=True
        )

# ─── Footer ───────────────────────────────────────────────────────────────────
st.markdown('<div class="gold-divider"></div>', unsafe_allow_html=True)
st.markdown(
    '<div style="text-align:center;color:#333;font-size:0.65rem;letter-spacing:0.3em;text-transform:uppercase;padding:1rem 0">'
    'Vogue AI · Groq LLaMA-3 · OpenWeatherMap · Unsplash · No Anthropic Key Needed</div>',
    unsafe_allow_html=True
)