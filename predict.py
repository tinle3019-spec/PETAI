
import tensorflow as tf
import numpy as np

from PIL import Image

MODEL_PATH = "best_petai.keras"

CLASS_NAMES = [
    "Abyssinian", "Bengal", "Birman", "Bombay",
    "British_Shorthair", "Egyptian_Mau", "Maine_Coon",
    "Persian", "Ragdoll", "Siamese",
    "beagle", "boxer", "chihuahua", "german_shorthaired",
    "great_pyrenees", "pomeranian", "pug", "samoyed",
    "shiba_inu", "yorkshire_terrier"
]

model = tf.keras.models.load_model(MODEL_PATH)

def predict_pet(image):
    image = image.convert("RGB")
    image = image.resize((224, 224))

    image_array = np.array(image, dtype=np.float32)
    image_array = np.expand_dims(image_array, axis=0)

    predictions = model.predict(image_array, verbose=0)[0]

    index = np.argmax(predictions)

    return {
        "breed": CLASS_NAMES[index],
        "confidence": float(predictions[index]) * 100
    }
