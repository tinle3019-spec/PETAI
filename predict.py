import os
import numpy as np
import tensorflow as tf
import gdown
from PIL import Image

MODEL_ID = "1o2kwwsThlOnlGN15L9qwjKmvhS3XRED2"
MODEL_PATH = os.path.join(os.path.dirname(__file__), "best_petai.keras")

CLASS_NAMES = [
    "Abyssinian", "Bengal", "Birman", "Bombay",
    "British_Shorthair", "Egyptian_Mau", "Maine_Coon",
    "Persian", "Ragdoll", "Siamese", "beagle", "boxer",
    "chihuahua", "german_shorthaired", "great_pyrenees",
    "pomeranian", "pug", "samoyed", "shiba_inu",
    "yorkshire_terrier"
]

def load_pet_model():
    if not os.path.exists(MODEL_PATH):
        gdown.download(
            id=MODEL_ID,
            output=MODEL_PATH,
            quiet=False
        )

    if not os.path.exists(MODEL_PATH) or os.path.getsize(MODEL_PATH) == 0:
        raise RuntimeError("Không tải được mô hình PETAI từ Google Drive.")

    return tf.keras.models.load_model(MODEL_PATH, compile=False)

model = None

def predict_pet(image):
    global model

    if model is None:
        model = load_pet_model()

    image = image.convert("RGB").resize((224, 224))
    image_array = np.array(image, dtype=np.float32)
    image_array = np.expand_dims(image_array, axis=0)

    predictions = model.predict(image_array, verbose=0)[0]

    index = int(np.argmax(predictions))

    return {
        "breed": CLASS_NAMES[index],
        "confidence": float(predictions[index] * 100)
    }

    return {
        "breed": CLASS_NAMES[index],
        "confidence": float(predictions[index]) * 100
    }
