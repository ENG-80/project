import streamlit as st
import requests
import numpy as np
from PIL import Image
import io

# عنوان واجهة
st.title("🧑‍⚕️ تطبيق تشخيص أمراض الأظافر بالذكاء الاصطناعي")

# رفع صورة
uploaded_file = st.file_uploader("📤 ارفع صورة ظفر للفحص", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    # عرض الصورة
    image = Image.open(uploaded_file)
    st.image(image, caption="📸 الصورة المرفوعة", use_column_width=True)

    if st.button("🔍 تشخيص"):
        # تجهيز الصورة للإرسال
        img_bytes = io.BytesIO()
        image.save(img_bytes, format="JPEG")
        img_bytes = img_bytes.getvalue()

        # إرسال الصورة إلى API
        response = requests.post(
            "http://127.0.0.1:8000/predict/",
            files={"file": ("image.jpg", img_bytes, "image/jpeg")}
        )

        if response.status_code == 200:
            result = response.json()
            st.success(f"✅ النتيجة: {result['class_name']} (الدقة: {result['confidence']:.2f}%)")
        else:
            st.error("⚠️ حدث خطأ في الاتصال مع API")
