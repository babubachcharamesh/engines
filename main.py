# -*- coding: utf-8 -*-
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# -------------------- PAGE CONFIG --------------------
st.set_page_config(
    page_title="Engine Evolution Explorer",
    layout="wide",
    page_icon="⚙️"
)

# -------------------- ASSET PATH --------------------
ASSETS = Path(__file__).parent / "assets" / "images"

# -------------------- CUSTOM CSS --------------------
st.markdown("""
<style>
body {
    background-color: #0e1117;
    color: white;
}
.main-title {
    font-size: 48px;
    font-weight: bold;
    text-align: center;
    background: -webkit-linear-gradient(#00c6ff, #0072ff);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.card {
    padding: 20px;
    border-radius: 20px;
    background: rgba(255,255,255,0.05);
    box-shadow: 0 0 15px rgba(0,255,255,0.2);
    margin-bottom: 20px;
}
.info-card {
    background: linear-gradient(135deg, rgba(0,198,255,0.12), rgba(0,114,255,0.08));
    border: 1px solid rgba(0,198,255,0.25);
    border-radius: 16px;
    padding: 28px 32px;
    margin: 16px 0;
    box-shadow: 0 4px 24px rgba(0,198,255,0.12);
}
.info-card-title {
    font-size: 22px;
    font-weight: 700;
    color: #00c6ff;
    margin-bottom: 6px;
    letter-spacing: 0.5px;
}
.info-card-subtitle {
    font-size: 13px;
    color: rgba(255,255,255,0.45);
    margin-bottom: 18px;
    text-transform: uppercase;
    letter-spacing: 1.5px;
}
.info-card-body {
    font-size: 15px;
    color: rgba(255,255,255,0.82);
    line-height: 1.75;
}
.stat-grid {
    display: flex;
    gap: 24px;
    margin-top: 18px;
    flex-wrap: wrap;
}
.stat-item {
    background: rgba(0,198,255,0.08);
    border-radius: 10px;
    padding: 12px 20px;
    text-align: center;
    flex: 1 1 100px;
}
.stat-value {
    font-size: 22px;
    font-weight: 800;
    color: #00c6ff;
}
.stat-label {
    font-size: 11px;
    color: rgba(255,255,255,0.5);
    text-transform: uppercase;
    letter-spacing: 1px;
    margin-top: 2px;
}
</style>
""", unsafe_allow_html=True)

# -------------------- HEADER --------------------
st.markdown('<div class="main-title">⚙️ Engine Evolution Explorer</div>', unsafe_allow_html=True)
st.write("A deep, interactive journey from ancient mechanisms to futuristic engines 🚀")

# -------------------- SIDEBAR --------------------
st.sidebar.title("Navigation")
section = st.sidebar.radio("Go to:", [
    "Overview",
    "Ancient Engines",
    "Steam Era",
    "Internal Combustion",
    "Jet & Rocket",
    "Electric & Future",
    "Timeline",
    "Search Engine Concepts"
])

# -------------------- IMAGE FUNCTION --------------------
def show_local_images(title, filenames, captions=None):
    """Display images from the local assets/images directory."""
    st.subheader(title)
    valid = [(ASSETS / f) for f in filenames if (ASSETS / f).exists()]
    if not valid:
        st.info("No images found in assets folder.")
        return
    cols = st.columns(len(valid))
    for i, (col, path) in enumerate(zip(cols, valid)):
        cap = captions[i] if captions and i < len(captions) else path.stem.replace("_", " ").title()
        col.image(str(path), caption=cap, use_container_width=True)

def info_card(icon, title, subtitle, body, stats=None):
    """Render a premium styled info card with optional stat tiles."""
    stats_html = ""
    if stats:
        items = "".join(
            f'<div class="stat-item"><div class="stat-value">{v}</div><div class="stat-label">{k}</div></div>'
            for k, v in stats.items()
        )
        stats_html = f'<div class="stat-grid">{items}</div>'
    st.markdown(f"""
<div class="info-card">
  <div class="info-card-title">{icon} {title}</div>
  <div class="info-card-subtitle">{subtitle}</div>
  <div class="info-card-body">{body}</div>
  {stats_html}
</div>""", unsafe_allow_html=True)

# -------------------- OVERVIEW --------------------
if section == "Overview":
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.header("🔬 What is an Engine?")
    st.write("""
An engine is a machine that converts energy into mechanical work.

### Energy Transformation:
Chemical → Thermal → Pressure → Mechanical

### Key Laws:
- First Law of Thermodynamics
- Second Law of Thermodynamics

### Core Goal:
Maximize work output, minimize energy loss.
""")
    st.markdown('</div>', unsafe_allow_html=True)

# -------------------- ANCIENT --------------------
elif section == "Ancient Engines":
    st.header("🏺 Ancient Engine Concepts")

    show_local_images(
        "Aeolipile & Early Machines",
        ["aeolipile.png", "waterwheel.png", "windmill.png"],
        captions=["Aeolipile – Hero of Alexandria", "Water Wheel", "Ancient Windmill"]
    )

    with st.expander("Aeolipile (Hero of Alexandria)"):
        st.write("""
- First steam-powered device
- Worked using steam jets
- Based on Newton's Third Law
- No practical use but conceptually revolutionary
""")

    with st.expander("Water Wheels"):
        st.write("""
- Types: Overshot, Undershot
- Efficiency up to 70%
- Used for milling and irrigation
""")

# -------------------- STEAM --------------------
elif section == "Steam Era":
    st.header("⚙️ Steam Engine Revolution")

    show_local_images(
        "Steam Engines",
        ["newcomen_engine.png", "watt_engine.png"],
        captions=["Newcomen Engine (1712)", "James Watt Engine (1769)"]
    )

    with st.expander("Newcomen Engine"):
        st.write("""
- First practical steam engine
- Used atmospheric pressure
- Very inefficient
""")

    with st.expander("James Watt Improvements"):
        st.write("""
- Separate condenser
- Rotary motion
- Industrial Revolution driver
""")

# -------------------- ICE --------------------
elif section == "Internal Combustion":
    st.header("🔥 Internal Combustion Engines")

    show_local_images(
        "Engine Diagrams",
        ["four_stroke_engine.png"],
        captions=["4-Stroke Otto Cycle Engine"]
    )

    info_card(
        "⛽", "Diesel Engine", "Compression Ignition · Rudolf Diesel · 1897",
        "The diesel engine operates on the principle of <b>compression ignition</b>. Fuel is injected into highly compressed air, igniting spontaneously — no spark plug needed. This results in higher thermal efficiency than petrol engines.",
        stats={"Efficiency": "~45%", "Compression": "14–25:1", "Year Invented": "1897"}
    )

    st.subheader("Otto Cycle (Petrol Engine)")
    st.latex(r"\eta = 1 - \frac{1}{r^{\gamma - 1}}")

    with st.expander("4-Stroke Cycle"):
        st.write("""
1. Intake  
2. Compression  
3. Power  
4. Exhaust  
""")

    with st.expander("Diesel Engine"):
        st.write("""
- Compression ignition
- Higher efficiency
- No spark plug
""")

# -------------------- JET & ROCKET --------------------
elif section == "Jet & Rocket":
    st.header("✈️ Jet & Rocket Engines")

    info_card(
        "✈️", "Turbojet Engine", "Air-Breathing · Frank Whittle · 1930s",
        "A turbojet draws in air, compresses it, mixes it with fuel, burns the mixture, and exhausts the gases to create thrust — a continuous <b>Brayton cycle</b>. Modern turbofans add a bypass fan for greater efficiency at subsonic speeds.",
        stats={"Thrust": "10–100 kN", "Cycle": "Brayton", "BPR (Turbofan)": "5–12"}
    )

    st.latex(r"F = \dot{m}(V_{exit} - V_{inlet})")

    with st.expander("Jet Engine Working"):
        st.write("""
1. Air intake  
2. Compression  
3. Combustion  
4. Exhaust → Thrust  
""")

    info_card(
        "🚀", "Rocket Engine", "Self-Contained · Newton's Third Law",
        "Unlike jet engines, rockets carry both fuel and oxidiser, making them operable in the vacuum of space. They work purely on Newton's Third Law — expelling mass at high velocity produces an equal and opposite thrust force.",
        stats={"Specific Impulse": "300–450 s", "Exhaust Vel.": "3–4.5 km/s", "Oxidiser": "LOX / N₂O₄"}
    )

    with st.expander("Rocket Principle"):
        st.write("""
Based on Newton's Third Law:
Action = Reaction
""")

# -------------------- ELECTRIC --------------------
elif section == "Electric & Future":
    st.header("⚡ Electric & Future Engines")

    info_card(
        "⚡", "Electric Motor", "Electromagnetic Induction · 19th Century",
        "An electric motor converts electrical energy into rotational mechanical energy via <b>electromagnetic induction</b>. With near-zero energy wasted as heat during conversion, it far surpasses combustion engines in efficiency.",
        stats={"Efficiency": "~95%", "Torque": "Instant (0 RPM)", "Emissions": "Zero (at motor)"}
    )

    with st.expander("Electric Motor"):
        st.write("""
- Works on electromagnetic induction
- High efficiency (~90%)
- Used in EVs
""")

    with st.expander("Future Technologies"):
        st.write("""
- Hydrogen fuel cells  
- Ion engines  
- AI-controlled engines  
""")

# -------------------- TIMELINE --------------------
elif section == "Timeline":
    st.header("📊 Engine Evolution Timeline")

    data = pd.DataFrame({
        "Year": [100, 1712, 1769, 1876, 1885, 1897, 1930, 2000],
        "Event": [
            "Aeolipile",
            "Newcomen Engine",
            "Watt Engine",
            "Otto Cycle",
            "Benz Car",
            "Diesel Engine",
            "Jet Engine",
            "Electric Vehicles"
        ]
    })

    fig = px.line(data, x="Year", y=[1]*len(data),
                  text="Event", markers=True)

    fig.update_traces(textposition="top center")
    fig.update_yaxes(visible=False)

    st.plotly_chart(fig, use_container_width=True)

# -------------------- SEARCH --------------------
elif section == "Search Engine Concepts":
    st.header("🔍 Search Concepts")

    concepts = [
        "Thermodynamics",
        "Otto Cycle",
        "Diesel Engine",
        "Jet Engine",
        "Rocket Propulsion",
        "Electric Motor"
    ]

    query = st.text_input("Search topic:")

    for c in concepts:
        if query.lower() in c.lower():
            st.success(c)

# -------------------- FOOTER --------------------
st.write("---")
st.write("⚙️ Developed with Streamlit | Advanced Engineering Explorer")
