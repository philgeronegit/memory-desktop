import argparse
import sys

# from qt_material import apply_stylesheet
from PyQt6.QtWidgets import QApplication

from memory.memory_app import MemoryApp


def main():
    parser = argparse.ArgumentParser(
        description="Run LibraryApp with a specified role."
    )
    parser.add_argument(
        "--debug",
        choices=["", "true"],
        default="",
        help="Enable debug mode.",
    )
    args = parser.parse_args()

    app = QApplication(sys.argv)
    # apply_stylesheet(app, theme="dark_teal.xml")

    library_app = MemoryApp(debug=bool(args.debug))
    library_app.run()

    app.exec()


if __name__ == "__main__":
    main()
