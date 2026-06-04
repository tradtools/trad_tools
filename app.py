import streamlit as st
import json

# 1. Page Configuration
st.set_page_config(page_title="Trad Tools",  layout="wide")

# حماية العنوان الرئيسي (اسمك) من الترجمة التلقائية نهائياً
st.markdown('<h1 class="notranslate" style="text-align: left;"> Trad Tools</h1>', unsafe_allow_html=True)

# حماية الوصف والبيو العربي من التلاعب
header_html = """
<div class="notranslate" style="direction: rtl; text-align: right; margin-bottom: 20px;">
    <h3 style="margin-bottom: 5px;">منصتك الهندسية لربط العتاد وتوليد الأكواد فوراً</h3>
    <p style="font-size: 16px; color: #b0b3b8;">أداة عملية مصممة لمهندسي وطلاب السيطرة والنظم لتوفير وقت البحث في الـ Data Sheets.</p>
</div>
"""
st.markdown(header_html, unsafe_allow_html=True)

st.markdown("---")

# 2. Dynamic Data Loading from JSON
try:
    with open("database.json", "r") as file:
        database = json.load(file)
except FileNotFoundError:
    st.error("Error: database.json file not found!")
    database = {}

# 3. User Interface Logic (Only runs if database is not empty)
if database:
    mcu_list = list(database.keys())
    selected_mcu = st.selectbox("Select Microcontroller (MCU):", mcu_list)

    component_list = list(database[selected_mcu].keys())
    selected_component = st.selectbox("Select Component / Sensor:", component_list)

    # Fetch data based on selection
    data = database[selected_mcu][selected_component]

    # Display Results
    st.subheader(f"📌 Pin Connection Guide ({selected_component})")
    st.table(data["pins"])

    st.subheader(f"💻 Arduino Code (C++)")
    st.code(data["code"], language="cpp")