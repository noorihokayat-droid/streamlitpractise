import streamlit as st
import ast
import operator

# Page configuration
st.set_page_config(
    page_title="Smart Calculator",
    page_icon="🧮",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Mobile-friendly CSS
st.markdown("""
<style>
    #MainMenu, footer, header {
        visibility: hidden;
    }

    .stApp {
        background: linear-gradient(145deg, #0f172a, #1e293b);
    }

    .block-container {
        max-width: 420px;
        padding: 25px 12px 30px;
        margin: auto;
    }

    h1 {
        text-align: center;
        color: #ffffff !important;
        font-size: 28px !important;
        margin-bottom: 25px;
    }

    div[data-testid="stTextInput"] input {
        background: #020617 !important;
        color: #38bdf8 !important;
        border: 2px solid #334155;
        border-radius: 18px;
        height: 85px;
        font-size: 32px !important;
        text-align: right;
        padding: 15px;
        -webkit-text-fill-color: #38bdf8;
        opacity: 1;
    }

    .stButton > button {
        width: 100%;
        height: 70px;
        border-radius: 18px;
        background: #334155;
        color: white;
        border: 1px solid #475569;
        font-size: 24px;
        font-weight: bold;
        transition: 0.2s;
    }

    .stButton > button:hover {
        background: #0284c7;
        color: white;
        border-color: #38bdf8;
    }

    .stButton > button:active {
        background: #0369a1;
    }

    div[data-testid="stHorizontalBlock"] {
        gap: 8px;
    }

    @media (max-width: 480px) {
        .block-container {
            padding: 15px 8px;
        }

        h1 {
            font-size: 24px !important;
        }

        .stButton > button {
            height: 65px;
            font-size: 22px;
            border-radius: 14px;
        }

        div[data-testid="stTextInput"] input {
            height: 75px;
            font-size: 27px !important;
        }
    }
</style>
""", unsafe_allow_html=True)

st.title("🧮 Smart Calculator")

# Initialize session state
if "expression" not in st.session_state:
    st.session_state.expression = ""

# Safe calculation without eval()
operations = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos
}

def safe_calculate(expression):
    def solve(node):
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value

        if isinstance(node, ast.BinOp) and type(node.op) in operations:
            return operations[type(node.op)](
                solve(node.left),
                solve(node.right)
            )

        if isinstance(node, ast.UnaryOp) and type(node.op) in operations:
            return operations[type(node.op)](solve(node.operand))

        raise ValueError("Invalid expression")

    return solve(ast.parse(expression, mode="eval").body)

# Button functionality
def calculate(value):
    expression = st.session_state.expression

    if value == "C":
        st.session_state.expression = ""

    elif value == "⌫":
        st.session_state.expression = expression[:-1]

    elif value == "=":
        try:
            result = safe_calculate(expression)

            if abs(result) > 1e100:
                raise ValueError("Number too large")

            if isinstance(result, float) and result.is_integer():
                result = int(result)

            st.session_state.expression = str(result)

        except ZeroDivisionError:
            st.session_state.expression = "Cannot divide by zero"

        except Exception:
            st.session_state.expression = "Error"

    else:
        if expression in ["Error", "Cannot divide by zero"]:
            expression = ""

        st.session_state.expression = expression + value

# Calculator display
st.text_input(
    "Display",
    value=st.session_state.expression or "0",
    disabled=True,
    label_visibility="collapsed"
)

st.write("")

# Calculator button layout
buttons = [
    ["C", "⌫", "/", "*"],
    ["7", "8", "9", "-"],
    ["4", "5", "6", "+"],
    ["1", "2", "3", "="],
    ["0", ".", "00", "C"]
]

for row_index, row in enumerate(buttons):
    cols = st.columns(4)

    for i, btn in enumerate(row):
        with cols[i]:
            st.button(
                btn,
                key=f"btn_{row_index}_{i}",
                on_click=calculate,
                args=(btn,),
                use_container_width=True
            )

st.markdown(
    "<p style='text-align:center;color:#94a3b8;'>"
    "Made with ❤️ using Streamlit"
    "</p>",
    unsafe_allow_html=True
)
            
