import sys
from PyQt5.QtWidgets import QApplication, QLabel

app = QApplication(sys.argv)
w = QLabel("PyQt está funcionando")
w.resize(240, 60)
w.show()
sys.exit(app.exec_())