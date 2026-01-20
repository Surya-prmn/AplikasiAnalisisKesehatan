import sys
from PyQt6.QtWidgets import QApplication
from models.database import init_db
from models.health_model import HealthModel
from views.main_window import MainWindow
from controllers.main_controller import MainController

def main():
    # Initialize Database
    init_db()

    app = QApplication(sys.argv)

    # Initialize MVC Components
    model = HealthModel()
    view = MainWindow()
    controller = MainController(model, view)

    view.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()