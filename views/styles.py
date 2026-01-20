# Modern Dark Theme Stylesheet for Health Tracker

DARK_THEME = """
QMainWindow {
    background-color: #1e1e2e;
}

QWidget {
    background-color: #1e1e2e;
    color: #cdd6f4;
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 14px;
}

QLabel {
    color: #cdd6f4;
    font-weight: bold;
    padding: 5px 0px;
}

QLineEdit {
    background-color: #313244;
    border: 2px solid #45475a;
    border-radius: 8px;
    padding: 10px;
    color: #cdd6f4;
    font-size: 14px;
}

QLineEdit:focus {
    border: 2px solid #89b4fa;
}

QPushButton {
    background-color: #89b4fa;
    color: #1e1e2e;
    border: none;
    border-radius: 8px;
    padding: 12px 20px;
    font-weight: bold;
    font-size: 14px;
}

QPushButton:hover {
    background-color: #b4befe;
}

QPushButton:pressed {
    background-color: #74c7ec;
}

QPushButton#save_btn {
    background-color: #a6e3a1;
}

QPushButton#save_btn:hover {
    background-color: #94e2d5;
}

QPushButton#bmi_btn {
    background-color: #89b4fa;
}

QPushButton#bmi_btn:hover {
    background-color: #b4befe;
}

QPushButton#delete_btn {
    background-color: #f38ba8;
}

QPushButton#delete_btn:hover {
    background-color: #eba0ac;
}

QTableWidget {
    background-color: #313244;
    alternate-background-color: #45475a;
    border: 2px solid #45475a;
    border-radius: 8px;
    gridline-color: #585b70;
    color: #cdd6f4;
}

QTableWidget::item {
    padding: 8px;
}

QTableWidget::item:selected {
    background-color: #89b4fa;
    color: #1e1e2e;
}

QHeaderView::section {
    background-color: #585b70;
    color: #cdd6f4;
    padding: 10px;
    border: none;
    font-weight: bold;
}

QMessageBox {
    background-color: #1e1e2e;
}

QMessageBox QLabel {
    color: #cdd6f4;
}

QMessageBox QPushButton {
    min-width: 80px;
}

QComboBox {
    background-color: #313244;
    border: 2px solid #45475a;
    border-radius: 8px;
    padding: 10px;
    color: #cdd6f4;
    font-size: 14px;
}

QComboBox:focus {
    border: 2px solid #89b4fa;
}

QComboBox::drop-down {
    border: none;
    padding-right: 10px;
}

QComboBox QAbstractItemView {
    background-color: #313244;
    color: #cdd6f4;
    selection-background-color: #89b4fa;
    selection-color: #1e1e2e;
}

QSpinBox {
    background-color: #313244;
    border: 2px solid #45475a;
    border-radius: 8px;
    padding: 10px;
    color: #cdd6f4;
    font-size: 14px;
}

QSpinBox:focus {
    border: 2px solid #89b4fa;
}

QSpinBox::up-button, QSpinBox::down-button {
    background-color: #45475a;
    border-radius: 4px;
    width: 20px;
}

QSpinBox::up-button:hover, QSpinBox::down-button:hover {
    background-color: #89b4fa;
}

QDateEdit {
    background-color: #313244;
    border: 2px solid #45475a;
    border-radius: 8px;
    padding: 10px;
    color: #cdd6f4;
    font-size: 14px;
}

QDateEdit:focus {
    border: 2px solid #89b4fa;
}

QDateEdit::drop-down {
    border: none;
    padding-right: 10px;
}

QCalendarWidget {
    background-color: #313244;
    color: #cdd6f4;
}

QCalendarWidget QToolButton {
    background-color: #45475a;
    color: #cdd6f4;
    border-radius: 4px;
    padding: 5px;
}

QCalendarWidget QToolButton:hover {
    background-color: #89b4fa;
    color: #1e1e2e;
}
"""
