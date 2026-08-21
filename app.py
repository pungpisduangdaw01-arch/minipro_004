import streamlit as st
import pandas as pd
import numpy as np
import joblib

st.set_page_config(
    page_title="Student Dropout Prediction",
    page_icon="🎓",
    layout="wide"
)

# ==========================================
# 🌸 เพิ่ม CSS แต่งสไตล์ธีมสีชมพู (Pink Theme)
# ==========================================
st.markdown("""
    <style>
    /* พื้นหลังหลักของแอป */
    .stApp {
        background-color: #FFF5F7;
    }
    
    /* ตัวหนังสือหัวข้อ */
    h1, h2, h3, h4, h5, h6 {
        color: #D81B60 !important;
    }
    
    /* ปุ่มกดประมวลผล */
    div.stButton > button {
        background-color: #FF69B4 !important;
        color: white !important;
        border-radius: 12px !important;
        border: none !important;
        font-weight: bold !important;
        box-shadow: 0px 4px 10px rgba(255, 105, 180, 0.3) !important;
    }
    div.stButton > button:hover {
        background-color: #FF1493 !important;
        color: white !important;
    }

    /* ตกแต่งแถบ Slider และ Number Input */
    div[data-baseweb="slider"] div {
        color: #FF69B4 !important;
    }
    .stNumberInput input {
        border-color: #FFB6C1 !important;
    }
    .stNumberInput input:focus {
        border-color: #FF69B4 !important;
        box-shadow: 0 0 5px rgba(255, 105, 180, 0.5) !important;
    }

    /* การ์ดสถิติ Metric */
    div[data-testid="stMetricValue"] {
        color: #C2185B !important;
        font-size: 2.2rem !important;
        font-weight: bold !important;
    }
    </style>
""", unsafe_allow_html=True)

# ==========================================
# ส่วนของระบบเดิม
# ==========================================
@st.cache_resource
def load_model_data():
    return joblib.load('model.pkl')

try:
    artifacts = load_model_data()
    model = artifacts['model']
    label_encoders = artifacts['label_encoders']
    feature_names = artifacts['feature_names']
except Exception as e:
    st.error("❌ ไม่พบไฟล์ model.pkl กรุณาแนบไฟล์ model.pkl เข้ามาใน Repository ด้วย")
    st.stop()

st.title("🎓 ระบบทำนายความเสี่ยงการลาออกของนักศึกษา")
st.write("ป้อนข้อมูลนักศึกษาเพื่อวิเคราะห์โอกาสการพ้นสภาพ")
st.markdown("---")

col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("📋 ข้อมูลนักศึกษา")
    gpa = st.number_input("GPA ปัจจุบัน", min_value=0.0, max_value=4.0, value=2.5, step=0.01)
    cgpa = st.number_input("CGPA สะสม", min_value=0.0, max_value=4.0, value=2.6, step=0.01)
    attendance = st.slider("อัตราการเข้าเรียน (%)", 0, 100, 75)
    stress_index = st.slider("ระดับความเครียด (1-10)", 1, 10, 5)
    study_hours = st.number_input("เวลาอ่านหนังสือ/วัน (ชม.)", 0.0, 15.0, 2.5)

    btn_predict = st.button("🚀 ประมวลผล", type="primary", use_container_width=True)

with col2:
    st.subheader("📊 ผลการวิเคราะห์")
    if btn_predict:
        input_data = {
            'Age': 20,
            'Gender': 'Female',
            'Family_Income': 30000,
            'Internet_Access': 'Yes',
            'Study_Hours_per_Day': study_hours,
            'Attendance_Rate': attendance,
            'Assignment_Delay_Days': 1,
            'Travel_Time_Minutes': 30,
            'Part_Time_Job': 'No',
            'Scholarship': 'No',
            'Stress_Index': stress_index,
            'GPA': gpa,
            'Semester_GPA': gpa,
            'CGPA': cgpa,
            'Semester': 2,
            'Department': 'CS'
        }

        input_df = pd.DataFrame([input_data])

        for col, le in label_encoders.items():
            if col in input_df.columns:
                val = str(input_df[col].values[0])
                input_df[col] = le.transform([val])[0] if val in le.classes_ else 0

        input_df = input_df.reindex(columns=feature_names, fill_value=0)

        prob = model.predict_proba(input_df)[0][1]
        risk_score = round(prob * 100, 2)

        st.metric(label="ความเสี่ยงการลาออก", value=f"{risk_score}%")

        if risk_score >= 60:
            st.error("⚠️ **ความเสี่ยงสูง**")
        elif risk_score >= 30:
            st.warning("⚡ **ความเสี่ยงปานกลาง**")
        else:
            st.success("✅ **ความเสี่ยงต่ำ**")