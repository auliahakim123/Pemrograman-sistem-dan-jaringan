import streamlit as st

# State untuk menyimpan input user
if "expression" not in st.session_state:
    st.session_state.expression = ""

st.title("Kalkulator Sederhana")

# Grid tombol angka & operasi
buttons = [
    ["7", "8", "9", "÷"],
    ["4", "5", "6", "×"],
    ["1", "2", "3", "-"],  # Pakai "−" (minus unicode)
    ["C", "0", "=", "+"]
]


# Tampilkan input
st.text_input("Input", value=st.session_state.expression, key="display", disabled=True)

# Fungsi untuk meng-handle klik tombol
def handle_click(btn):
    if btn == "=":
        try:
            expr = st.session_state.expression.replace("×", "*").replace("÷", "/")
            st.session_state.expression = str(eval(expr))
        except:
            st.session_state.expression = "Error"
    elif btn == "C":
        st.session_state.expression = ""
    else:
        if btn in "+-×÷":
            # Cek apakah terakhir sudah operator, jika ya ganti
            if st.session_state.expression and st.session_state.expression[-1] in "+-×÷":
                st.session_state.expression = st.session_state.expression[:-1] + btn
            else:
                st.session_state.expression += btn
        else:
            st.session_state.expression += btn

# Buat UI tombol dalam bentuk grid
for row in buttons:
    cols = st.columns(4)
    for i, btn in enumerate(row):
        with cols[i]:
            st.button(btn, on_click=handle_click, args=(btn,))
