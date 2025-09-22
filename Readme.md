أكيد ✅، هذا هو **الملف كامل بصيغة Markdown (`README.md`)** جاهز للنسخ والحفظ:

```markdown
# Nail Disease Detection Project 🧬💅

## 📌 نظرة عامة
هذا المشروع يهدف إلى **تصنيف أمراض الأظافر** باستخدام **التعلم العميق (Deep Learning)** و **شبكات Convolutional Neural Networks (CNN)** مع **EfficientNetB0**.  
كما يتضمن المشروع **API باستخدام FastAPI** وواجهة تفاعلية باستخدام **Streamlit** لتمكين المستخدمين من رفع صور الأظافر والحصول على التشخيص.

---

## 📂 هيكل المشروع

```

nail-disease-detection/
│
├─ data/                   # بيانات التدريب والتحقق
│  ├─ train/
│  └─ validation/
│
├─ notebooks/              # ملفات Jupyter / Colab
│  └─ nail\_data\_training.ipynb
│
├─ models/                 # الموديلات المحفوظة
│  └─ best\_model.h5
│
├─ app/                    # واجهة FastAPI وStreamlit
│  ├─ api.py               # API لتلقي الصور والتنبؤ
│  └─ streamlit\_app.py     # واجهة المستخدم التفاعلية
│
├─ requirements.txt        # جميع المكتبات المطلوبة
├─ README.md               # هذا الملف


````

---

## 🛠️ المتطلبات

- Python 3.8+
- مكتبات Python:
  ```bash
  tensorflow
  opencv-python-headless
  pillow
  matplotlib
  scikit-learn
  kaggle
  fastapi
  uvicorn
  streamlit
````

* Kaggle API لتثبيت البيانات: `kaggle.json`

---

## ⚡ خطوات تشغيل المشروع

### 1️⃣ تحميل البيانات من Kaggle

```bash
# رفع ملف kaggle.json
mkdir ~/.kaggle
cp kaggle.json ~/.kaggle/
chmod 600 ~/.kaggle/kaggle.json

# تحميل البيانات
kaggle datasets download -d nikhilgurav21/nail-disease-detection-dataset

# فك الضغط
unzip nail-disease-detection-dataset.zip -d nail_dataset
```

---

### 2️⃣ التدريب على نموذج CNN / EfficientNetB0

* استخدم **notebook Colab** أو Python لتشغيل الكود في `notebooks/nail_data_training.ipynb`.
* سيتم **توليد الموديل الأفضل** وحفظه بصيغة H5 في `models/best_model.h5`.

---

### 3️⃣ تشغيل واجهة FastAPI

* ملف API موجود في `app/api.py`.
* لتشغيله:

```bash
uvicorn app.api:app --reload
```

* يمكن الوصول إلى واجهة API على: `http://127.0.0.1:8000`

---

### 4️⃣ تشغيل واجهة Streamlit

* واجهة المستخدم موجودة في `app/streamlit_app.py`.
* لتشغيلها:

```bash
streamlit run app/streamlit_app.py
```

* يمكن رفع صور الأظافر مباشرة والحصول على التنبؤ بالفئة.

---

## 📊 الفئات المصنفة

* Blue Finger
* Acral Lentiginous Melanoma
* Pitting
* Onychogryphosis
* Clubbing
* Healthy Nail

---

## 💾 حفظ الموديل

* يتم حفظ الموديل النهائي بصيغة **H5**:

```python
best_model.save("models/best_model.h5")
```

---

## 🧩 ملاحظات

* يفضل استخدام **GPU** لتسريع التدريب (في Google Colab أو جهاز محلي).
* يمكنك تعديل **عدد Epochs** أو **حجم الصورة** لتحسين الدقة.
* يفضل تنظيف البيانات وإزالة الصور التالفة قبل التدريب.

---

## 📚 المصادر

* [Dataset on Kaggle](https://www.kaggle.com/datasets/nikhilgurav21/nail-disease-detection-dataset/data)
* [TensorFlow Documentation](https://www.tensorflow.org/)
* [FastAPI Documentation](https://fastapi.tiangolo.com/)
* [Streamlit Documentation](https://docs.streamlit.io/)

---

## 👨‍💻 المطورون

* الاسماء:
 م/بديع الهجري
 م/رائد الانسي


```

---

إذا أحببت، أقدر أصنع لك **نسخة محسّنة بصور لكل فئة من الأظافر داخل README** لتكون جذابة عند نشر المشروع على GitHub.  

هل تريد أن أفعل ذلك؟
```
