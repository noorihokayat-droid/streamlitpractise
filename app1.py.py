import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Mobile Calculator",
    page_icon="🧮",
    layout="centered"
)

st.markdown("""
<style>
    .stApp {
        background: #000000;
    }

    .block-container {
        padding: 0 !important;
        max-width: 100% !important;
    }

    header, footer, #MainMenu {
        display: none !important;
    }

    iframe {
        border: none !important;
    }
</style>
""", unsafe_allow_html=True)

calculator_html = """
<style>
* {
    box-sizing: border-box;
}

body {
    margin: 0;
    padding: 15px;
    background: #000;
    font-family: Arial, sans-serif;
    display: flex;
    justify-content: center;
}

.calculator {
    width: 100%;
    max-width: 350px;
    background: #000;
    padding: 15px;
    border-radius: 25px;
}

.display {
    width: 100%;
    height: 110px;
    color: white;
    font-size: 55px;
    text-align: right;
    padding: 25px 10px;
    overflow: hidden;
}

.buttons {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 12px;
}

button {
    width: 100%;
    aspect-ratio: 1;
    border: none;
    border-radius: 50%;
    font-size: 27px;
    color: white;
    background: #333333;
    cursor: pointer;
}

button:active {
    opacity: 0.6;
}

.operator {
    background: #ff9500;
}

.special {
    background: #a5a5a5;
    color: black;
}

.zero {
    grid-column: span 2;
    border-radius: 50px;
    aspect-ratio: auto;
    text-align: left;
    padding-left: 28px;
}
</style>

<div class="calculator">

    <div class="display" id="display">0</div>

    <div class="buttons">

        <button class="special" onclick="clearDisplay()">AC</button>
        <button class="special" onclick="toggleSign()">+/-</button>
        <button class="special" onclick="percentage()">%</button>
        <button class="operator" onclick="appendValue('/')">÷</button>

        <button onclick="appendValue('7')">7</button>
        <button onclick="appendValue('8')">8</button>
        <button onclick="appendValue('9')">9</button>
        <button class="operator" onclick="appendValue('*')">×</button>

        <button onclick="appendValue('4')">4</button>
        <button onclick="appendValue('5')">5</button>
        <button onclick="appendValue('6')">6</button>
        <button class="operator" onclick="appendValue('-')">−</button>

        <button onclick="appendValue('1')">1</button>
        <button onclick="appendValue('2')">2</button>
        <button onclick="appendValue('3')">3</button>
        <button class="operator" onclick="appendValue('+')">+</button>

        <button class="zero" onclick="appendValue('0')">0</button>
        <button onclick="appendValue('.')">.</button>
        <button class="operator" onclick="calculate()">=</button>

    </div>
</div>

<script>
let expression = "";

function updateDisplay() {
    document.getElementById("display").innerText =
        expression || "0";
}

function appendValue(value) {
    expression += value;
    updateDisplay();
}

function clearDisplay() {
    expression = "";
    updateDisplay();
}

function calculate() {
    try {
        let result = Function(
            '"use strict"; return (' + expression + ')'
        )();

        if (!Number.isFinite(result)) {
            throw new Error();
        }

        expression = String(result);
        updateDisplay();

    } catch {
        document.getElementById("display").innerText = "Error";
        expression = "";
    }
}

function toggleSign() {
    if (expression) {
        expression = String(-Number(expression));
        updateDisplay();
    }
}

function percentage() {
    if (expression) {
        expression = String(Number(expression) / 100);
        updateDisplay();
    }
}
</script>
"""

components.html(
    calculator_html,
    height=650,
    scrolling=False
)
