import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image

# Load trained model
model = load_model("models/kidney_mobilenet_ann.keras")

IMG_SIZE = (224, 224)

def predict_image(img_path):

    img = image.load_img(img_path, target_size=IMG_SIZE)

    img = image.img_to_array(img)

    img = np.expand_dims(img, axis=0)

    img = img / 255.0

    prediction = model.predict(img, verbose=0)[0][0]

    if prediction >= 0.5:
        return "Tumor", prediction
    else:
        return "Normal", 1 - prediction