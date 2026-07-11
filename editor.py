import cv2
from filters import apply_iphone_effect

def load_image(file_path):
    # Image ko read karna (OpenCV isko BGR format mein read karta hai)
    image = cv2.imread(file_path)
    if image is None:
        raise ValueError("Image load nahi ho saki. Galat path hai ya format support nahi karta.")
    return image

def process_image(image):
    # iPhone filter lagana
    edited_image = apply_iphone_effect(image)
    return edited_image

def save_image(image, save_path):
    # Edited image ko hard drive par save karna
    cv2.imwrite(save_path, image)