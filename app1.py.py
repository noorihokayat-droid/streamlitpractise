import streamlit as st

st.set_page_config(
    page_title="Calculator App",
    page_icon="🧮",
    layout="centered"
)

# CSS Styling
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #141e30, #243b55);
}

h1 {
    text-align: center;
    color: white !important;
}

.stButton > button {
    width: 100%;
    height: 65px;
    font-size: 25px;
    font-weight: bold;
    border-radius: 15px;
    background-color: #34495e;
    color: white;
    border: none;
}

.stButton > button:hover {
    background-color: #00c6ff;
    color: white;
}

div[data-testid="stTextInput"] input {
    text-align: right;
    font-size: 30px;
    background-color: #ecf0f1;
    color: black;
}
</style>
""", unsafe_allow_html=True)

st.title("🧮 My Calculator")

# Session State
if "expression" not in st.session_state:
    st.session_state.expression = ""

# Calculator buttons
buttons = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["C", "0", "=", "+"]
]

# Button click function
def calculate(value):
    if value == "C":
        st.session_state.expression = ""

    elif value == "=":
        try:
            result = eval(st.session_state.expression)
            st.session_state.expression = str(result)
        except ZeroDivisionError:
            st.session_state.expression = "Cannot divide by zero"
        except Exception:
            st.session_state.expression = "Error"

    else:
        if st.session_state.expression in ["Error", "Cannot divide by zero"]:
            st.session_state.expression = ""
        st.session_state.expression += value

# Display
st.text_input(
    "Display",
    value=st.session_state.expression,
    disabled=True
)

# Create calculator buttons
for row in buttons:
    cols = st.columns(4)

    for i, btn in enumerate(row):
        with cols[i]:
            st.button(
                btn,
                key=f"{row[0]}_{btn}",
                on_click=calculate,
                args=(btn,),
                use_container_width=True
            )