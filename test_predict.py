from predict import predict_image

image_path = "dataset/test/Normal"

import os

filename = os.listdir(image_path)[0]

result, confidence = predict_image(
    os.path.join(image_path, filename)
)

print("Prediction :", result)
print("Confidence :", confidence)