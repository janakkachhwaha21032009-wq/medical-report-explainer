import os
import sys

sys.path.append(os.path.join(os.path.dirname(__file__), "..", "src"))

import streamlit as st
from ocr_reader import read_text
from report_parser import parse_report
from checker import REFERENCE, check_value, is_plausible
from explainer import explain, DISCLAIMER
from tips import render_tips

st.set_page_config(page_title="Medical Report Explainer", page_icon="🩺")
st.title("🩺 Medical Report Explainer")

lang_label = st.sidebar.radio("Language", ["English", "Hinglish"])
lang = "en" if lang_label == "English" else "hi"
sex = st.sidebar.selectbox("Sex", ["Male", "Female"])
age = st.sidebar.number_input("Age", min_value=1, max_value=120, value=30)

st.info(DISCLAIMER[lang])
st.caption("Your report image is processed in memory only and is not saved by this app.")
if age < 18:
    st.warning("The reference ranges in this app are for adults, so results for children may not be correct.")

uploaded = st.file_uploader("Upload a photo or image of your lab report", type=["png", "jpg", "jpeg"])

if uploaded:
    st.image(uploaded, caption="Your report", use_container_width=True)

    with st.spinner("Reading your report..."):
        text = read_text(uploaded)
    parsed = parse_report(text)

    with st.expander("Show text the reader found"):
        st.text(text)

    st.subheader("Step 1: Check what we read")
    st.write("Please correct any value that does not match your report. Leave 0 if a test is not in your report.")

    values = {}
    for test, info in REFERENCE.items():
        found = parsed.get(test)
        if found is not None and not is_plausible(test, found):
            st.warning(f"We read {test} = {found}, which looks wrong. Please type the correct value.")
            found = None
        values[test] = st.number_input(
            f"{test.capitalize()} ({info['unit']})",
            min_value=0.0,
            value=float(found) if found is not None else 0.0,
            step=0.1,
            key=f"{uploaded.name}_{test}",
        )

    if st.button("Step 2: Confirm and explain"):
        shown = 0
        for test, v in values.items():
            if v <= 0:
                continue
            if not is_plausible(test, v):
                st.error(f"{test.capitalize()} = {v} looks impossible. Please check the number.")
                continue
            status = check_value(test, v, sex)
            low, high = REFERENCE[test][sex]
            msg = f"**{test.capitalize()}: {v} {REFERENCE[test]['unit']}**  ({status}, usual range {low} to {high})"
            if status == "NORMAL":
                st.success(msg)
            else:
                st.warning(msg)
            st.write(explain(test, status, lang))
            render_tips(st, test, status, lang)
            shown += 1
        if shown == 0:
            st.write("No values to explain yet.")
        st.caption(DISCLAIMER[lang])
