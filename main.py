import sys
from PySide6.QtWidgets import QApplication
from ui import EditorUI

if __name__ == "__main__":
    # App ka engine create karo
    app = QApplication(sys.argv)
    
    # UI ka window create karo
    window = EditorUI()
    window.show() # Window ko screen par dikhao
    
    # App ko chalte rakhne do jab tak user band na kare
    sys.exit(app.exec())