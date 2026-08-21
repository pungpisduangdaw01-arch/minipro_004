import base64
from pathlib import Path
import streamlit as st

# ตั้งค่าหน้าเว็บ
st.set_page_config(page_title="ผู้พัฒนา | MiniProject", page_icon="📌", layout="wide")

# 🌸 ตกแต่งธีมสีชมพู (Pink Theme)
st.markdown("""
    <style>
    .stApp { background-color: #FFF5F7; }
    h1, h2, h3, h4, h5, h6 { color: #D81B60 !important; }
    </style>
""", unsafe_allow_html=True)

st.title("📌 ผู้พัฒนาโปรเจกต์")
st.caption("ข้อมูลผู้จัดทำ MiniProject Machine Learning: Student Dropout Prediction")

st.markdown("---")

# ==========================================
# โหลดรูปภาพจาก pages/img/aa.jpg
# ==========================================
photo_b64 = ""

# Path ชี้ตรงไปที่โฟลเดอร์ img ซึ่งอยู่ระดับเดียวกับไฟล์ในโฟลเดอร์ pages
photo_path = Path(__file__).resolve().parent / "img" / "aa.jpg"

if photo_path.exists():
    photo_b64 = base64.b64encode(photo_path.read_bytes()).decode()

# ==========================================
# ส่วนแสดงข้อมูลผู้จัดทำ
# ==========================================
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("👤 ข้อมูลผู้จัดทำ")
    
    if photo_b64:
        st.markdown(
            f'''
            <div style="display: flex; justify-content: center; margin-bottom: 1.5rem;">
                <img src="data:image/jpeg;base64,{photo_b64}" 
                     style="width: 180px; 
                            height: 180px; 
                            border-radius: 50%; 
                            object-fit: cover; 
                            border: 4px solid #FF69B4; 
                            box-shadow: 0px 4px 10px rgba(255,105,180,0.3);">
            </div>
            ''',
            unsafe_allow_html=True
        )
    else:
        st.error(f"❌ ไม่พบรูปภาพที่: {photo_path}")

    st.markdown("""
    - **ชื่อ-นามสกุล:** ชิษณุพงศ์ เกตุพูนทอง
    - **รหัสนักศึกษา:** 664245004
    - **หมู่เรียน:** Sec. 66/43
    """)

with col2:
    st.subheader("🎓 ข้อมูลวิชาและสถาบัน")
    st.markdown("""
    - **รายวิชา:** Mini Project Machine Learning
    - **วัตถุประสงค์:** เพื่อพัฒนา Web Application ในการทำนายความเสี่ยงการพ้นสภาพนักศึกษา โดยประยุกต์ใช้โมเดล Machine Learning ร่วมกับ Streamlit Framework
    """)

st.markdown("---")