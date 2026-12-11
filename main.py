import sys
from PyQt6.QtWidgets import QApplication
from controller import VotingController


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = VotingController()
    window.show()
    sys.exit(app.exec())