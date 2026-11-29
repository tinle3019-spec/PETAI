
import streamlit as st
from PIL import Image

# =========================
# PETAI - MAIN APPLICATION
# =========================

st.set_page_config(
    page_title="PETAI - AI Pet Assistant",
    page_icon="🐾",
    layout="wide"
)

# Giao dien
st.markdown("""
<style>
.main {
    background-color: #f7faf7;
}
h1 {
    color: #23845b;
}
.pet-card {
    padding: 20px;
    border-radius: 15px;
    background-color: #edf7f0;
}
</style>
""", unsafe_allow_html=True)

# Tieu de
st.title("🐾 PETAI")
st.subheader("AI nhận diện và tư vấn chăm sóc chó mèo")

st.write(
    "Chào mừng bạn đến với PETAI! "
    "Nền tảng hỗ trợ tìm hiểu, nhận diện và chăm sóc thú cưng."
)

st.divider()

# Gioi thieu
col1, col2 = st.columns(2)

with col1:
    st.markdown("### 🐶 Thế giới chó")
    st.write("Tìm hiểu đặc điểm, tính cách và cách chăm sóc các giống chó.")

with col2:
    st.markdown("### 🐱 Thế giới mèo")
    st.write("Khám phá các giống mèo và kiến thức chăm sóc phù hợp.")

st.divider()

# Tai anh
st.header("📸 Nhận diện thú cưng")

uploaded_file = st.file_uploader(
    "Tải ảnh chó hoặc mèo của bạn lên",
    type=["jpg", "jpeg", "png", "webp"]
)

if uploaded_file is not None:
    try:
        image = Image.open(uploaded_file).convert("RGB")

        st.image(
            image,
            caption="Ảnh thú cưng bạn đã tải lên",
            use_container_width=True
        )

        st.info(
            "Ảnh đã được tải lên thành công. "
            "Mô hình AI nhận diện giống sẽ được tích hợp ở giai đoạn tiếp theo."
        )

    except Exception:
        st.error("Không thể đọc ảnh. Vui lòng thử một ảnh khác.")

st.divider()

# Khu vuc kien thuc
st.header("📚 Khám phá kiến thức thú cưng")

pet_type = st.selectbox(
    "Bạn muốn tìm hiểu về?",
    ["Chọn một loại", "Chó", "Mèo"]
)

if pet_type == "Chó":
    st.write("PETAI sẽ cung cấp thông tin về đặc điểm, tính cách, "
             "dinh dưỡng và chi phí chăm sóc chó.")

elif pet_type == "Mèo":
    st.write("PETAI sẽ cung cấp thông tin về đặc điểm, tính cách, "
             "dinh dưỡng và chi phí chăm sóc mèo.")

# Khu vuc chatbot
st.divider()

st.header("💬 PETAI Chatbot")

question = st.text_input(
    "Bạn muốn hỏi PETAI điều gì?",
    placeholder="Ví dụ: Nuôi chó Poodle cần chuẩn bị những chi phí nào?"
)

if question:
    st.info(
        "Chức năng chatbot AI đang trong giai đoạn tích hợp. "
        "Ở giai đoạn tiếp theo, PETAI sẽ được kết nối với hệ thống "
        "kiến thức và mô hình ngôn ngữ để trả lời câu hỏi."
    )

# Chan trang
st.divider()

st.markdown(
    "<center>🐾 PETAI | AI Pet Identification & Care Assistant</center>",
    unsafe_allow_html=True
)
