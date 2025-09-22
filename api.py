from fastapi import FastAPI, UploadFile, File
import uvicorn
import numpy as np
import tensorflow as tf
from PIL import Image
import io

# تحميل الموديل
MODEL_PATH = "nail_disease_model.h5"
model = tf.keras.models.load_model(MODEL_PATH)

# أسماء الفئات (غيرها حسب dataset)
CLASS_NAMES = ['blue_finger', 'Acral_Lentiginous_Melanoma', 'pitting',
               'Onychogryphosis', 'clubbing', 'Healthy_Nail']

app = FastAPI(title="Nail Disease Detection API")

def preprocess_image(image_bytes):
    """معالجة الصورة قبل إدخالها للموديل"""
    img = Image.open(io.BytesIO(image_bytes)).convert("RGB")
    img = img.resize((224, 224))
    img_array = np.array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)  # (1, 224, 224, 3)
    return img_array

@app.post("/predict/")
async def predict(file: UploadFile = File(...)):
    image_bytes = await file.read()
    img_array = preprocess_image(image_bytes)

    preds = model.predict(img_array)
    class_idx = np.argmax(preds[0])
    confidence = float(np.max(preds[0]) * 100)

    return {
        "class_name": CLASS_NAMES[class_idx],
        "confidence": confidence
    }

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
