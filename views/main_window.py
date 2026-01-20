from PyQt6.QtWidgets import (
    QMainWindow, QWidget,
    QLabel, QLineEdit, QPushButton,
    QVBoxLayout, QHBoxLayout,
    QTableWidget, QTableWidgetItem,
    QMessageBox, QDialog, QTextEdit,
    QComboBox, QSpinBox, QDateEdit
)
from PyQt6.QtCore import Qt, QDate
from .styles import DARK_THEME

class ResultDialog(QDialog):
    """Custom dialog for showing health analysis results with scroll"""
    def __init__(self, parent, title, message):
        super().__init__(parent)
        self.setWindowTitle(title)
        self.setMinimumSize(450, 400)
        self.setMaximumSize(600, 600)
        self.resize(500, 500)
        self.setStyleSheet(DARK_THEME)
        
        layout = QVBoxLayout()
        layout.setContentsMargins(15, 15, 15, 15)
        
        # Text area with scroll
        self.text_area = QTextEdit()
        self.text_area.setReadOnly(True)
        self.text_area.setText(message)
        self.text_area.setStyleSheet("""
            QTextEdit {
                background-color: #313244;
                border: 2px solid #45475a;
                border-radius: 8px;
                padding: 10px;
                color: #cdd6f4;
                font-family: 'Consolas', 'Courier New', monospace;
                font-size: 13px;
            }
        """)
        
        layout.addWidget(self.text_area)
        
        # Close button
        close_btn = QPushButton("✓ Tutup")
        close_btn.setObjectName("save_btn")
        close_btn.clicked.connect(self.accept)
        layout.addWidget(close_btn)
        
        self.setLayout(layout)

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Simple Health Tracker")
        self.setGeometry(200, 200, 750, 500)
        self.setStyleSheet(DARK_THEME)
        self.initUI()

    def initUI(self):
        central = QWidget()
        self.setCentralWidget(central)

        layout = QVBoxLayout()
        layout.setSpacing(8)
        layout.setContentsMargins(15, 15, 15, 15)

        # ========== ROW 1: Date, Gender, Age (horizontal) ==========
        row1 = QHBoxLayout()
        row1.setSpacing(10)
        
        # QDateEdit
        date_layout = QVBoxLayout()
        date_layout.addWidget(QLabel("📅 Tanggal"))
        self.tanggal_input = QDateEdit()
        self.tanggal_input.setDate(QDate.currentDate())
        self.tanggal_input.setCalendarPopup(True)
        self.tanggal_input.setDisplayFormat("dd/MM/yyyy")
        date_layout.addWidget(self.tanggal_input)
        row1.addLayout(date_layout)
        
        # QComboBox
        gender_layout = QVBoxLayout()
        gender_layout.addWidget(QLabel("👤 Jenis Kelamin"))
        self.gender_input = QComboBox()
        self.gender_input.addItems(["Pilih", "Laki-laki", "Perempuan"])
        gender_layout.addWidget(self.gender_input)
        row1.addLayout(gender_layout)
        
        # QSpinBox
        age_layout = QVBoxLayout()
        age_layout.addWidget(QLabel("🎂 Usia"))
        self.usia_input = QSpinBox()
        self.usia_input.setRange(1, 120)
        self.usia_input.setValue(25)
        self.usia_input.setSuffix(" thn")
        age_layout.addWidget(self.usia_input)
        row1.addLayout(age_layout)
        
        layout.addLayout(row1)

        # ========== ROW 2: Berat & Tinggi (horizontal) ==========
        row2 = QHBoxLayout()
        row2.setSpacing(10)
        
        berat_layout = QVBoxLayout()
        berat_layout.addWidget(QLabel("⚖️ Berat (kg)"))
        self.berat_input = QLineEdit()
        self.berat_input.setPlaceholderText("Berat badan...")
        berat_layout.addWidget(self.berat_input)
        row2.addLayout(berat_layout)
        
        tinggi_layout = QVBoxLayout()
        tinggi_layout.addWidget(QLabel("📏 Tinggi (cm)"))
        self.tinggi_input = QLineEdit()
        self.tinggi_input.setPlaceholderText("Tinggi badan...")
        tinggi_layout.addWidget(self.tinggi_input)
        row2.addLayout(tinggi_layout)
        
        layout.addLayout(row2)

        # ========== ROW 3: Tekanan & Catatan (horizontal) ==========
        row3 = QHBoxLayout()
        row3.setSpacing(10)
        
        tekanan_layout = QVBoxLayout()
        tekanan_layout.addWidget(QLabel("❤️ Tekanan Darah"))
        self.tekanan_input = QLineEdit()
        self.tekanan_input.setPlaceholderText("120/80")
        tekanan_layout.addWidget(self.tekanan_input)
        row3.addLayout(tekanan_layout)
        
        catatan_layout = QVBoxLayout()
        catatan_layout.addWidget(QLabel("📝 Catatan"))
        self.catatan_input = QLineEdit()
        self.catatan_input.setPlaceholderText("Catatan...")
        catatan_layout.addWidget(self.catatan_input)
        row3.addLayout(catatan_layout)
        
        layout.addLayout(row3)

        # Buttons
        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(10)
        
        self.save_btn = QPushButton("💾 Simpan Data")
        self.save_btn.setObjectName("save_btn")
        
        self.bmi_btn = QPushButton("📊 Hitung BMI")
        self.bmi_btn.setObjectName("bmi_btn")
        
        self.delete_btn = QPushButton("🗑️ Hapus Data")
        self.delete_btn.setObjectName("delete_btn")

        btn_layout.addWidget(self.save_btn)
        btn_layout.addWidget(self.bmi_btn)
        btn_layout.addWidget(self.delete_btn)

        layout.addLayout(btn_layout)

        # Table
        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(
            ["ID", "Berat", "Tinggi", "Tekanan", "Catatan"]
        )
        self.table.setColumnHidden(0, True)  # Hide ID column
        self.table.setAlternatingRowColors(True)
        self.table.horizontalHeader().setStretchLastSection(True)

        layout.addWidget(self.table)
        central.setLayout(layout)

    def get_inputs(self):
        return {
            "berat": self.berat_input.text(),
            "tinggi": self.tinggi_input.text(),
            "tekanan": self.tekanan_input.text(),
            "catatan": self.catatan_input.text(),
            "tanggal": self.tanggal_input.date().toString("dd/MM/yyyy"),
            "gender": self.gender_input.currentText(),
            "usia": self.usia_input.value()
        }
    
    def clear_inputs(self):
        self.berat_input.clear()
        self.tinggi_input.clear()
        self.tekanan_input.clear()
        self.catatan_input.clear()
        self.tanggal_input.setDate(QDate.currentDate())
        self.gender_input.setCurrentIndex(0)
        self.usia_input.setValue(25)

    def set_table_data(self, data):
        self.table.setRowCount(0)
        for row_data in data:
            row = self.table.rowCount()
            self.table.insertRow(row)
            for col, item in enumerate(row_data):
                self.table.setItem(row, col, QTableWidgetItem(str(item)))

    def get_selected_row_id(self):
        selected_row = self.table.currentRow()
        if selected_row < 0:
            return None
        id_item = self.table.item(selected_row, 0)
        return id_item.text() if id_item else None

    def show_message(self, title, message):
        QMessageBox.information(self, title, message)

    def show_result_dialog(self, title, message):
        """Show results in a custom scrollable dialog"""
        dialog = ResultDialog(self, title, message)
        dialog.exec()

    def show_error(self, title, message):
        QMessageBox.warning(self, title, message)

    def show_confirm(self, title, message):
        reply = QMessageBox.question(
            self, title, message,
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        return reply == QMessageBox.StandardButton.Yes


