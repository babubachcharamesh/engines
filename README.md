# ⚙️ Engine Evolution Explorer

> An interactive, visually immersive Streamlit web app tracing the history of engines — from Hero of Alexandria's Aeolipile to modern electric motors and beyond.

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://streamlit.io/cloud)
![Python](https://img.shields.io/badge/Python-3.12%2B-blue?logo=python)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 🚀 Live Demo

Deploy this app instantly on [Streamlit Cloud](https://streamlit.io/cloud) — see the **Deployment** section below.

---

## 📖 About

**Engine Evolution Explorer** is an educational, interactive web application that takes you on a deep journey through the history and science of engines. Each era of engine technology is presented with premium visuals, interactive expandable sections, physics formulas, and data visualisations.

### What's Inside

| Section | Content |
|---|---|
| 🔬 **Overview** | What is an engine? Laws of thermodynamics, energy transformation |
| 🏺 **Ancient Engines** | Aeolipile, Water Wheels, Ancient Windmills — with AI-generated images |
| ⚙️ **Steam Era** | Newcomen Engine, James Watt's improvements — with AI-generated images |
| 🔥 **Internal Combustion** | 4-Stroke Otto Cycle, Diesel Engine, efficiency formula |
| ✈️ **Jet & Rocket** | Turbojet, Turbofan, Rocket engines with thrust formula |
| ⚡ **Electric & Future** | Electric motors, hydrogen fuel cells, ion engines |
| 📊 **Timeline** | Interactive Plotly chart of 2000 years of engine history |
| 🔍 **Search** | Search engine concepts by keyword |

---

## ✨ Features

- **Premium dark-mode UI** with glassmorphism cards and gradient headings
- **AI-generated educational images** served locally (no external image dependencies)
- **Styled info cards** with key stats (efficiency, compression ratio, specific impulse, etc.)
- **LaTeX physics formulae** rendered inline (Otto efficiency, thrust equation)
- **Interactive Plotly timeline** spanning from 100 AD to 2000
- **Keyword search** across engine concepts
- **Fully responsive** — works on desktop and mobile

---

## 🗂️ Project Structure

```
Engines/
├── main.py                   # Main Streamlit application
├── requirements.txt          # Python dependencies
├── pyproject.toml            # Project metadata (uv)
├── assets/
│   └── images/
│       ├── aeolipile.png
│       ├── waterwheel.png
│       ├── windmill.png
│       ├── newcomen_engine.png
│       ├── watt_engine.png
│       └── four_stroke_engine.png
└── README.md
```

---

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| [Streamlit](https://streamlit.io) | Web framework |
| [Plotly](https://plotly.com/python/) | Interactive charts |
| [Pandas](https://pandas.pydata.org/) | Data handling |
| [Pillow](https://pillow.readthedocs.io/) | Image processing |
| [Python 3.12+](https://python.python.org) | Language runtime |

---

## 💻 Run Locally

### Prerequisites
- Python 3.12+
- [uv](https://github.com/astral-sh/uv) (recommended) or pip

### With uv (recommended)
```bash
git clone https://github.com/your-username/engines.git
cd engines
uv run streamlit run main.py
```

### With pip
```bash
git clone https://github.com/your-username/engines.git
cd engines
pip install -r requirements.txt
streamlit run main.py
```

The app will open at `http://localhost:8501`.

---

## ☁️ Deploy to Streamlit Cloud

1. **Push your code to GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin https://github.com/your-username/engines.git
   git push -u origin main
   ```

2. **Go to [share.streamlit.io](https://share.streamlit.io)**

3. **Click "New app"**
   - Repository: `your-username/engines`
   - Branch: `main`
   - Main file path: `main.py`

4. **Click "Deploy!"** — Streamlit Cloud will install dependencies from `requirements.txt` automatically.

> **Note:** The `assets/images/` folder **must be committed to Git** for images to appear in the deployed app.

---

## 📦 Dependencies

```
streamlit>=1.55.0
pandas>=2.3.3
plotly>=6.6.0
pillow>=12.1.1
```

---

## 🔒 License

This project is licensed under the **MIT License** — feel free to use, modify, and distribute.

---

## 🙌 Acknowledgements

- Physics content sourced from standard engineering textbooks
- Images generated with Google Gemini (Imagen)
- Built with ❤️ using [Streamlit](https://streamlit.io)
