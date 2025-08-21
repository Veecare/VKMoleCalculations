import streamlit as st
import random

st.set_page_config(page_title="IB Chemistry Mole Practice", layout="wide")

st.title("⚛️ IB DP Chemistry HL – Adaptive Mole Practice")
st.markdown("Answer mole calculation questions that adapt in difficulty. Includes step-by-step worked solutions and concept prompts.")

# Define question bank
questions = {
    "Medium": [
        {
            "q": "18 mL of HCl is neutralised by 26 mL of 0.63 mol L⁻¹ NaOH. Find the concentration of HCl.",
            "topic": "Titration",
            "concept": "Neutralisation involves acid + base → salt + water. Use moles = concentration × volume.",
            "solution": """
            **Step 1:** Reaction equation: HCl + NaOH → NaCl + H₂O (1:1)

            **Step 2:** Moles of NaOH = c × V = 0.63 × 0.026 = 0.01638 mol

            **Step 3:** Moles of HCl = 0.01638 mol (1:1 ratio)

            **Step 4:** Concentration of HCl = n / V = 0.01638 / 0.018 = **0.91 mol L⁻¹**
            """
        },
        {
            "q": "Dissolving 1.72 g NaCl (M = 58.44) and making up to 744 mL. Find concentration.",
            "topic": "Concentration",
            "concept": "Concentration is moles per liter of solution.",
            "solution": """
            **Step 1:** Moles NaCl = m / M = 1.72 / 58.44 = 0.0294 mol

            **Step 2:** Volume = 0.744 L

            **Step 3:** Concentration = n / V = 0.0294 / 0.744 = **0.0395 mol L⁻¹**
            """
        },
        {
            "q": "Calculate moles in 22.7 g of CaCO₃. (M = 100.09 g mol⁻¹)",
            "topic": "Moles",
            "concept": "Moles = mass ÷ molar mass.",
            "solution": """
            **Step 1:** Moles = mass / molar mass

            **Step 2:** n = 22.7 / 100.09 = **0.227 mol**
            """
        }
    ],
    "Difficult": [
        {
            "q": "10 g of CaCO₃ is decomposed by heating. Calculate the volume of CO₂ produced at 298 K and 100 kPa.",
            "topic": "Gas Law",
            "concept": "Use PV = nRT. Always convert pressure to Pa, volume to m³, and temperature to K.",
            "solution": """
            **Step 1:** Equation: CaCO₃ → CaO + CO₂

            **Step 2:** Moles CaCO₃ = 10 / 100.09 = 0.0999 mol

            **Step 3:** Moles CO₂ = 0.0999 mol (1:1)

            **Step 4:** Use PV = nRT
            - n = 0.0999 mol
            - R = 8.314 J mol⁻¹ K⁻¹
            - T = 298 K
            - P = 100 kPa = 100000 Pa

            V = (nRT) / P = (0.0999 × 8.314 × 298) / 100000 = **0.0248 m³ = 24.8 L**
            """
        },
        {
            "q": "A hydrocarbon (CxHy) has 1.20 g that produces 3.52 g CO₂ and 1.44 g H₂O on combustion. Determine its empirical formula.",
            "topic": "Empirical Formula",
            "concept": "Empirical formula is the simplest whole-number ratio of atoms.",
            "solution": """
            **Step 1:** Moles of C from CO₂ = 3.52 / 44.01 = 0.0800 mol

            **Step 2:** Moles of H from H₂O = (1.44 / 18.02) × 2 = 0.160 mol

            **Step 3:** Moles ratio C:H = 0.0800 : 0.160 = 1 : 2

            **Step 4:** Empirical formula = **CH₂**
            """
        }
    ]
}

# Session state for adaptive difficulty
if "score" not in st.session_state:
    st.session_state.score = 0
if "rounds" not in st.session_state:
    st.session_state.rounds = 0
if "difficulty" not in st.session_state:
    st.session_state.difficulty = "Medium"

# Select a question
selected_q = random.choice(questions[st.session_state.difficulty])

st.subheader(f"Question: {selected_q['q']}")
st.caption(f"Topic: {selected_q['topic']} | Difficulty: {st.session_state.difficulty}")

if st.checkbox("Show Concept Prompt"):
    st.info(selected_q["concept"])

if st.button("Show Solution"):
    st.markdown(selected_q["solution"])

    # Update adaptive logic
    st.session_state.rounds += 1
    st.session_state.score += 1  # Assume correct if viewed

    if st.session_state.rounds % 3 == 0:  # every 3 questions adapt difficulty
        if st.session_state.score / st.session_state.rounds > 0.7:
            st.session_state.difficulty = "Difficult"
        else:
            st.session_state.difficulty = "Medium"

st.sidebar.header("Progress")
st.sidebar.write(f"Questions attempted: {st.session_state.rounds}")
st.sidebar.write(f"Score (assumed correct if solution viewed): {st.session_state.score}")
st.sidebar.write(f"Current difficulty: {st.session_state.difficulty}")
