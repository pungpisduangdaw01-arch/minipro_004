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
# โหลดรูปภาพจากโฟลเดอร์ img/aa.*
# ==========================================
photo_b64 = ""
img_mime = "jpeg" # Default MIME type

# ชี้ Path ไปที่โฟลเดอร์ img ด้านนอก
base_dir = Path(__file__).resolve().parent.parent / "img"

# ค้นหาไฟล์ชื่อ aa ไม่ว่าจะนามสกุล .jpg, .jpeg, หรือ .png
for ext in [".jpg", ".jpeg", ".png", ".JPG", ".PNG"]:
    photo_path = base_dir / f"aa{ext}"
    if photo_path.exists():
        photo_b64 = base64.b64encode(photo_path.read_bytes()).decode()
        img_mime = "png" if ext.lower() == ".png" else "jpeg"
        break

# ==========================================
# ส่วนแสดงข้อมูลผู้จัดทำ
# ==========================================
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("👤 ข้อมูลผู้จัดทำ")
    
    if photo_b64:
        # กำหนดรูปแบบ Data URI สำหรับ Base64 ให้ถูกต้อง
        img_src = f"data:image/{img_mime};base64,{photo_b64}"
        
        st.markdown(
            f'''
            <div style="display: flex; justify-content: center; margin-bottom: 1.5rem;">
                <img src="{img_src}" 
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
        st.warning("⚠️ ไม่พบรูปภาพ `aa` ในโฟลเดอร์ `img` กรุณาเช็กชื่อและตำแหน่งไฟล์")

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