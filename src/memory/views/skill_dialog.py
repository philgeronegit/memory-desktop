import qtawesome as qta
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QKeyEvent
from PyQt6.QtWidgets import (
    QCheckBox,
    QComboBox,
    QDialog,
    QFormLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
)

from memory.entities.skill import Skill
from memory.views.table_model import TableModel
from memory.views.utils import input_factory


class SkillDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Compétences techniques")
        self.setFixedSize(400, 200)
        self.setWindowIcon(qta.icon("fa.list"))

        self.skill = None

        self.layout = QVBoxLayout()

        self.form_layout = QFormLayout()
        self.layout.addLayout(self.form_layout)

        label, self.name_input = input_factory("Nom :")
        self.form_layout.addRow(label, self.name_input)

        self.button_layout = QHBoxLayout()
        self.cancel_button = QPushButton("Annuler")
        self.cancel_button.clicked.connect(self.reject)
        self.add_button = QPushButton("Ok")
        self.add_button.clicked.connect(self.accept)
        self.button_layout.addWidget(self.cancel_button)
        self.button_layout.addWidget(self.add_button)

        self.layout.addLayout(self.button_layout)
        self.setLayout(self.layout)

        # Connect textChanged signals to the validation method
        self.name_input.textChanged.connect(self.validate_inputs)

    def keyPressEvent(self, event: QKeyEvent):
        if event.key() == Qt.Key.Key_Return or event.key() == Qt.Key.Key_Enter:
            if self.add_button.isEnabled():
                self.accept()
            else:
                event.ignore()
        else:
            super().keyPressEvent(event)

    def get_data(self) -> dict:
        id_technical_skill = None
        if hasattr(self, "skill") and self.skill is not None:
            id_technical_skill = self.skill.id_technical_skill
        return {"name": self.name_input.text().strip(), "id_skill": id_technical_skill}

    def validate_inputs(self) -> None:
        # Validates the inputs and enables the Add button
        name = self.name_input.text().strip()

        # Enable the Add button only if all fields are not empty and valid
        if name:
            self.add_button.setEnabled(True)
        else:
            self.add_button.setEnabled(False)

    def populate_fields(self, skill: Skill):
        if skill is not None:
            self.skill = skill
            self.name_input.setText(skill.name)

        self.validate_inputs()

        if skill is not None:
            self.setWindowTitle("Modifier compétence technique")
            self.add_button.setText("Modifier")

    def populate_combobox(
        self, combo_box: QComboBox, text: str, model: TableModel, fn: callable = None
    ):
        rows = model.rowCount(0)
        for row in range(rows):
            value = (
                fn(row, model)
                if fn is not None
                else model.data(model.index(row, 0), Qt.ItemDataRole.DisplayRole)
            )
            combo_box.addItem(
                value, model.data(model.index(row, 0), Qt.ItemDataRole.DisplayRole)
            )
        if text is None:
            return
        index = combo_box.findText(text)
        combo_box.setCurrentIndex(index)

    def get_role_from_model(self, row: int, model: TableModel):
        return model.data(model.index(row, 1), Qt.ItemDataRole.DisplayRole)
