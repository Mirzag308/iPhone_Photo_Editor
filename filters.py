import cv2
import numpy as np

def apply_iphone_effect(image):
    # 1. Colors ko thora bright aur contrasty banate hain
    # alpha = contrast (1.2 means 20% zyada), beta = brightness (10 means thora bright)
    enhanced = cv2.convertScaleAbs(image, alpha=1.2, beta=10)
    
    # 2. iPhone wali Sharpness (Unsharp Masking)
    # Pehle image ko blur karte hain
    blurred = cv2.GaussianBlur(enhanced, (0, 0), sigmaX=3)
    # Asli image se blur image minus karte hain taake edges nikal aayein
    sharpened = cv2.addWeighted(enhanced, 1.5, blurred, -0.5, 0)
    
    # 3. Vibrance/Saturation badhana (Colors ko punchy banana)
    # OpenCV default BGR mein load karta hai, isko HSV (Hue, Saturation, Value) mein convert karte hain
    hsv = cv2.cvtColor(sharpened, cv2.COLOR_BGR2HSV).astype(np.float32)
    # Saturation ko 20% badhate hain
    hsv[:, :, 1] = hsv[:, :, 1] * 1.2
    # Wapas BGR mein convert karte hain
    vivid_color = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)
    
    return vivid_color
