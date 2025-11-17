import cv2
import numpy as np

def load_image(image_path):
    image = cv2.imread(image_path)
    if image is None:
        raise ValueError("Image not found or unable to load.")
    return image

def preprocess_image(image, target_size=(224, 224)):
    image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    image = cv2.resize(image, target_size)
    image = image.astype('float32') / 255.0
    image = np.expand_dims(image, axis=-1)  # Add channel dimension
    return image

def preprocess_images(image_paths):
    preprocessed_images = []
    for path in image_paths:
        image = load_image(path)
        preprocessed_image = preprocess_image(image)
        preprocessed_images.append(preprocessed_image)
    return np.array(preprocessed_images)