import streamlit as st
from PIL import Image
from predict import predict_pet

st.set_page_config(
    page_title="PETAI - AI Pet Recognition",
    page_icon="🐾",
    layout="centered"
)

st.title("🐾 PETAI")
st.subheader("AI nhận diện giống chó và mèo")

st.write(
    "Tải ảnh thú cưng lên để PETAI phân tích và nhận diện giống."
)

uploaded_file = st.file_uploader(
    "Chọn hình ảnh thú cưng",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file:
    image = Image.open(uploaded_file).convert("RGB")

    st.image(
        image,
        caption="Hình ảnh thú cưng của bạn",
        use_container_width=True
    )

    if st.button("🔍 NHẬN DIỆN NGAY", use_container_width=True):
        try:
            with st.spinner("PETAI đang phân tích hình ảnh..."):
                result = predict_pet(image)

            st.success("Đã hoàn thành nhận diện!")

            st.markdown("### 🐾 KẾT QUẢ")

            st.write("**Giống thú cưng:**", result["breed"])
            st.write(
                f"**Độ tin cậy:** {result['confidence']:.2f}%"
            )

            if result["confidence"] < 60:
                st.warning(
                    "PETAI chưa thực sự chắc chắn về kết quả nhận diện."
                )

        except Exception as e:
            st.error("Không thể nhận diện ảnh.")
            st.exception(e)

st.markdown(
    "<center>🐾 PETAI | AI Pet Identification & Care Assistant</center>",
    unsafe_allow_html=True
)
