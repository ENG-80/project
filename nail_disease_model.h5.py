# ====================================================
# 📌 الخطوة 1: إعداد Kaggle API وتحميل البيانات
# ====================================================

import os

# رفع مفتاح Kaggle API (لازم ترفع ملف kaggle.json من حسابك Kaggle)
from google.colab import files
files.upload()   # اختار ملف kaggle.json اللي نزلته من حسابك

# إنشاء مجلد لكاجل وتخزين المفتاح
!mkdir -p ~/.kaggle
!cp kaggle.json ~/.kaggle/
!chmod 600 ~/.kaggle/kaggle.json

# تحميل مجموعة بيانات أمراض الأظافر من Kaggle
!kaggle datasets download -d nikhilgurav21/nail-disease-detection-dataset

# فك الضغط
!unzip -q nail-disease-detection-dataset.zip -d nail_dataset

# ====================================================
# 📌 الخطوة 2: استكشاف البيانات
# ====================================================

import os

base_dir = "nail_dataset/data"
classes = os.listdir(base_dir)
print("📂 الفئات:", classes)
for cls in classes:
    print(f"{cls}: {len(os.listdir(os.path.join(base_dir, cls)))} صورة")

# ====================================================
# 📌 الخطوة 3: إعداد بيانات التدريب والتحقق
# ====================================================

from tensorflow.keras.preprocessing.image import ImageDataGenerator

img_size = (224, 224)
batch_size = 32

datagen_train = ImageDataGenerator(
    rescale=1./255,
    validation_split=0.2,
    rotation_range=20,
    zoom_range=0.2,
    horizontal_flip=True,
    shear_range=0.2
)

datagen_val = ImageDataGenerator(
    rescale=1./255,
    validation_split=0.2
)

train_generator = datagen_train.flow_from_directory(
    base_dir,
    target_size=img_size,
    batch_size=batch_size,
    class_mode="categorical",
    subset="training",
    shuffle=True
)

val_generator = datagen_val.flow_from_directory(
    base_dir,
    target_size=img_size,
    batch_size=batch_size,
    class_mode="categorical",
    subset="validation",
    shuffle=False
)

# ====================================================
# 📌 الخطوة 4: بناء النموذج (EfficientNetB0)
# ====================================================

import tensorflow as tf
from tensorflow.keras.applications import EfficientNetB0
from tensorflow.keras import layers, models

base_model = EfficientNetB0(weights="imagenet", include_top=False, input_shape=(224,224,3))
base_model.trainable = False  # تجميد الأوزان المسبقة

model = models.Sequential([
    base_model,
    layers.GlobalAveragePooling2D(),
    layers.Dropout(0.3),
    layers.Dense(128, activation="relu"),
    layers.Dropout(0.3),
    layers.Dense(len(train_generator.class_indices), activation="softmax")
])

model.compile(optimizer="adam", loss="categorical_crossentropy", metrics=["accuracy"])
model.summary()

# ====================================================
# 📌 الخطوة 5: تدريب النموذج
# ====================================================

from tensorflow.keras.callbacks import EarlyStopping, ModelCheckpoint

checkpoint = ModelCheckpoint("best_model.h5", monitor="val_accuracy", save_best_only=True, verbose=1)
earlystop = EarlyStopping(monitor="val_loss", patience=5, restore_best_weights=True)

history = model.fit(
    train_generator,
    epochs=15,
    validation_data=val_generator,
    callbacks=[checkpoint, earlystop]
)

# ====================================================
# 📌 الخطوة 6: تقييم النموذج
# ====================================================

best_model = tf.keras.models.load_model("best_model.h5")
loss, acc = best_model.evaluate(val_generator, verbose=0)
print(f"✅ دقة التحقق النهائية: {acc*100:.2f}%")