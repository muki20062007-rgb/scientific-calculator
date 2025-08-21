import streamlit as st
import math
from math import pi

st.set_page_config(page_title="Scientific Calculator", layout="centered")
st.title("🧪 Scientific Calculator")

# ------------------ Helpers ------------------
def to_rad(x, use_degrees):
    return math.radians(x) if use_degrees else x

def safe_eval(expr: str):
    """
    Evaluate a math expression safely with only math functions/constants.
    Examples allowed:
      2+3*4, sqrt(2), sin(pi/6), log10(1000), e**2, (1+2)**3, abs(-5)
    """
    allowed = {
        # constants
        "pi": math.pi, "e": math.e, "tau": math.tau,
        # common funcs
        "sin": math.sin, "cos": math.cos, "tan": math.tan,
        "asin": math.asin, "acos": math.acos, "atan": math.atan,
        "sinh": math.sinh, "cosh": math.cosh, "tanh": math.tanh,
        "asinh": math.asinh, "acosh": math.acosh, "atanh": math.atanh,
        "sqrt": math.sqrt, "cbrt": lambda x: x ** (1/3),
        "log": math.log,       # natural log
        "ln": math.log,        # alias
        "log10": math.log10, "log2": math.log2,
        "exp": math.exp,
        "deg": math.degrees, "rad": math.radians,
        "abs": abs, "floor": math.floor, "ceil": math.ceil,
        "pow": pow,
        "fact": math.factorial, "factorial": math.factorial,
        "max": max, "min": min,
    }
    # Extremely restricted eval (no builtins, only allowed dict)
    return eval(expr, {"__builtins__": {}}, allowed)

if "history" not in st.session_state:
    st.session_state.history = []

# Degrees/Radians toggle
angle_mode = st.radio("Angle mode for trig functions:", ["Degrees", "Radians"], horizontal=True)

# ------------------ Tabs ------------------
tab1, tab2, tab3 = st.tabs(["Basic", "Scientific", "Expression"])

with tab1:
    st.subheader("Basic Operations")
    a = st.number_input("First number", value=0.0, key="basic_a")
    b = st.number_input("Second number", value=0.0, key="basic_b")
    op = st.selectbox("Operation", ["Add (+)", "Subtract (−)", "Multiply (×)", "Divide (÷)", "Power (a^b)"])
    if st.button("Calculate", key="basic_calc"):
        try:
            if op.startswith("Add"):
                res = a + b
            elif op.startswith("Subtract"):
                res = a - b
            elif op.startswith("Multiply"):
                res = a * b
            elif op.startswith("Divide"):
                res = "Error: division by zero" if b == 0 else a / b
            else:
                res = a ** b
            st.success(f"Result: {res}")
            st.session_state.history.append(f"[Basic] {a} {op.split()[0]} {b} = {res}")
        except Exception as e:
            st.error(f"Error: {e}")

with tab2:
    st.subheader("Scientific Functions")
    func = st.selectbox(
        "Function",
        [
            "sin(x)", "cos(x)", "tan(x)",
            "asin(x)", "acos(x)", "atan(x)",
            "sinh(x)", "cosh(x)", "tanh(x)",
            "sqrt(x)", "cbrt(x)", "exp(x)", "ln(x)", "log10(x)", "log2(x)",
            "abs(x)", "floor(x)", "ceil(x)", "factorial(n)", "pow(x, y)"
        ],
    )

    if func == "pow(x, y)":
        x = st.number_input("x", value=2.0, key="pow_x")
        y = st.number_input("y", value=3.0, key="pow_y")
    elif func == "factorial(n)":
        n = st.number_input("n (integer ≥ 0)", min_value=0, step=1, value=5, key="fact_n")
    else:
        x = st.number_input("x", value=0.0, key="sci_x")

    if st.button("Compute", key="sci_compute"):
        try:
            use_deg = (angle_mode == "Degrees")
            if func == "sin(x)":
                res = math.sin(to_rad(x, use_deg))
            elif func == "cos(x)":
                res = math.cos(to_rad(x, use_deg))
            elif func == "tan(x)":
                res = math.tan(to_rad(x, use_deg))
            elif func == "asin(x)":
                res = math.degrees(math.asin(x)) if use_deg else math.asin(x)
            elif func == "acos(x)":
                res = math.degrees(math.acos(x)) if use_deg else math.acos(x)
            elif func == "atan(x)":
                res = math.degrees(math.atan(x)) if use_deg else math.atan(x)
            elif func == "sinh(x)":
                res = math.sinh(x)
            elif func == "cosh(x)":
                res = math.cosh(x)
            elif func == "tanh(x)":
                res = math.tanh(x)
            elif func == "sqrt(x)":
                res = math.sqrt(x)
            elif func == "cbrt(x)":
                res = x ** (1/3)
            elif func == "exp(x)":
                res = math.exp(x)
            elif func == "ln(x)":
                res = math.log(x)
            elif func == "log10(x)":
                res = math.log10(x)
            elif func == "log2(x)":
                res = math.log2(x)
            elif func == "abs(x)":
                res = abs(x)
            elif func == "floor(x)":
                res = math.floor(x)
            elif func == "ceil(x)":
                res = math.ceil(x)
            elif func == "factorial(n)":
                res = math.factorial(int(n))
            elif func == "pow(x, y)":
                res = math.pow(x, y)
            else:
                res = "Unsupported"
            st.success(f"Result: {res}")
            st.session_state.history.append(f"[Sci] {func} = {res}")
        except ValueError as ve:
            st.error(f"Math domain error: {ve}")
        except Exception as e:
            st.error(f"Error: {e}")

with tab3:
    st.subheader("Type an Expression")
    st.caption("Examples: 2+3*4, sqrt(2), sin(pi/6), log10(1000), e**2, (1+2)**3")
    expr = st.text_input("Expression")
    if st.button("Evaluate", key="expr_eval"):
        try:
            # If user is in degrees, wrap sin/cos/tan of numeric literals automatically (best-effort)
            # Encourage explicit rad()/deg() for clarity.
            res = safe_eval(expr)
            st.success(f"Result: {res}")
            st.session_state.history.append(f"[Expr] {expr} = {res}")
        except NameError:
            st.error("Unknown function or symbol. Allowed: sin, cos, tan, asin, acos, atan, sinh, cosh, tanh, sqrt, cbrt, log/ln, log10, log2, exp, abs, floor, ceil, pow, factorial, pi, e, tau, deg(), rad()")
        except ZeroDivisionError:
            st.error("Division by zero.")
        except ValueError as ve:
            st.error(f"Math domain error: {ve}")
        except Exception as e:
            st.error(f"Error: {e}")

st.divider()
st.subheader("🗒️ History")
if st.session_state.history:
    for item in st.session_state.history[::-1]:
        st.write("•", item)
else:
    st.info("No calculations yet.")
git pull origin main --rebase

