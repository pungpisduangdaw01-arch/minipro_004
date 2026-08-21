import base64
from pathlib import Path
import streamlit as st

# ตั้งค่าหน้าเว็บให้สอดคล้องกับ Source 1 (layout="wide")
st.set_page_config(page_title="ผู้พัฒนา | MiniProject", page_icon="📌", layout="wide")

st.title("📌 ผู้พัฒนาโปรเจกต์")
st.caption("ข้อมูลผู้จัดทำ MiniProject Machine Learning: Student Dropout Prediction")

st.markdown("---")

# โหลดรูปภาพโปรไฟล์
photo_b64 = ""
photo_path = Path(__file__).resolve().parent.parent / "assets" / "2.jpg"
if photo_path.exists():
    photo_b64 = base64.b64encode(photo_path.read_bytes()).decode()

# ==========================================
# ส่วนข้อมูลผู้จัดทำและสถาบัน
# ==========================================
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("👤 ข้อมูลผู้จัดทำ")
    
    # แสดงรูปโปรไฟล์ถ้ามีไฟล์
    if photo_b64:
        st.markdown(
            f'''
            <div style="display: flex; justify-content: center; margin-bottom: 1.5rem;">
                <img src="data:image/jpeg;base64,{photo_b64}" style="width: 180px; height: 180px; border-radius: 50%; object-fit: cover; border: 3px solid #38BDF8;">
            </div>
            ''',
            unsafe_allow_html=True
        )
    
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