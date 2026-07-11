import cv2
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                               QHBoxLayout, QPushButton, QLabel, QFileDialog)
from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap, QImage
import editor

class EditorUI(QMainWindow):
    def __init__(self):
        super().__init__()
        self.current_image = None # Yeh variable uploaded image ko memory mein rakhega
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("iPhone 15 Pro Style Photo Editor")
        self.resize(800, 600)

        # Main Widget aur Layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)

        # Image Display Area (Label ka use karke image dikhayenge)
        self.image_label = QLabel("Yahan Photo Aayegi")
        self.image_label.setAlignment(Qt.AlignCenter)
        self.image_label.setStyleSheet("background-color: #f0f0f0; border: 2px dashed #ccc;")
        self.image_label.setMinimumSize(600, 400)
        main_layout.addWidget(self.image_label)

        # Buttons Area
        btn_layout = QHBoxLayout()
        
        self.btn_upload = QPushButton("Upload Photo")
        self.btn_edit = QPushButton("Apply iPhone Filter")
        self.btn_save = QPushButton("Save Photo")
        
        # Buttons ko click karne par functions call karne ka setup
        self.btn_upload.clicked.connect(self.upload_photo)
        self.btn_edit.clicked.connect(self.apply_effect)
        self.btn_save.clicked.connect(self.save_photo)
        
        # Disable buttons initially (jab tak photo upload na ho)
        self.btn_edit.setEnabled(False)
        self.btn_save.setEnabled(False)

        btn_layout.addWidget(self.btn_upload)
        btn_layout.addWidget(self.btn_edit)
        btn_layout.addWidget(self.btn_save)
        
        main_layout.addLayout(btn_layout)

    def upload_photo(self):
        # File picker kholega (sirf images hi khulein)
        file_path, _ = QFileDialog.getOpenFileName(self, "Photo Select Karo", "", "Images (*.png *.jpg *.jpeg *.bmp)")
        if file_path:
            # Editor se image load karo
            self.current_image = editor.load_image(file_path)
            self.display_image(self.current_image)
            
            # Ab edit aur save buttons enable karo
            self.btn_edit.setEnabled(True)
            self.btn_save.setEnabled(False) # Edit hone tak save nahi hoga

    def apply_effect(self):
        if self.current_image is not None:
            # Editor se image process karwao
            self.current_image = editor.process_image(self.current_image)
            self.display_image(self.current_image)
            self.btn_save.setEnabled(True) # Ab save kar sakte hain

    def save_photo(self):
        if self.current_image is not None:
            # Save file picker kholega
            save_path, _ = QFileDialog.getSaveFileName(self, "Photo Save Karo", "edited_photo.jpg", "Images (*.jpg *.jpeg *.png)")
            if save_path:
                editor.save_image(self.current_image, save_path)
                self.image_label.setText("Photo Save Ho Gayi! ✅")

    def display_image(self, cv_image):
        # OpenCV (BGR) ko PySide6 (RGB) mein convert karna ZAROORI hai warnay colors uljte hain
        rgb_image = cv2.cvtColor(cv_image, cv2.COLOR_BGR2RGB)
        
        # Numpy array ko Qt ke QImage mein convert karna
        h, w, ch = rgb_image.shape
        bytes_per_line = ch * w
        qt_image = QImage(rgb_image.data, w, h, bytes_per_line, QImage.Format.Format_RGB888)
        
        # Image ko label par fit karke dikhana
        pixmap = QPixmap.fromImage(qt_image)
        scaled_pixmap = pixmap.scaled(self.image_label.size(), Qt.KeepAspectRatio, Qt.SmoothTransformation)
        self.image_label.setPixmap(scaled_pixmap)