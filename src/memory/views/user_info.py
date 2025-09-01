import qtawesome as qta
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QComboBox,
    QDialog,
    QFormLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QVBoxLayout,
)

from memory.entities.skill import Skill
from memory.entities.user import User
from memory.views.table_model import TableModel
from memory.views.utils import input_factory


class UserInfo(QDialog):
    def __init__(self, roles: TableModel, skills: TableModel):
        super().__init__()
        self.setWindowTitle("Informations utilisateur")
        self.setFixedSize(400, 400)
        self.setWindowIcon(qta.icon("fa5s.user"))

        self.roles = roles
        self.skills = skills

        self.user = None

        self.layout = QVBoxLayout()

        self.form_layout = QFormLayout()
        self.layout.addLayout(self.form_layout)

        label, self.name_input = input_factory("Nom :")
        self.name_input.setEnabled(False)
        self.form_layout.addRow(label, self.name_input)

        label = QLabel("Compétences :")
        self.skill_combo_box = QComboBox()
        self.skills_layout = QVBoxLayout()
        self.skill_combo_box.setEnabled(False)
        self.skills_layout.addWidget(self.skill_combo_box)
        self.form_layout.addRow(label, self.skills_layout)

        label = QLabel("Rôle :")
        self.role_combo_box = QComboBox()
        self.role_combo_box.setEnabled(False)
        self.form_layout.addRow(label, self.role_combo_box)

        label, self.creation_date_input = input_factory("Date création :")
        self.creation_date_input.setEnabled(False)
        self.form_layout.addRow(label, self.creation_date_input)

        self.button_layout = QHBoxLayout()
        self.ok_button = QPushButton("Ok")
        self.ok_button.clicked.connect(self.accept)
        self.button_layout.addWidget(self.ok_button)

        self.layout.addLayout(self.button_layout)
        self.setLayout(self.layout)

        self.skill_comboboxes = [self.skill_combo_box]

    def populate_fields(self, user: User):
        if user is not None:
            self.user = user
            self.name_input.setText(user.username)
            self.creation_date_input.setText(user.created_at)

        # role_name = None
        # if user is not None and len(user.skills) > 0:
        #     role_name = user.skills[0].fullname
        role = None
        if user is not None:
            role = user.role_name
        # self.populate_combobox(
        #     self.skill_combo_box,
        #     role_name,
        #     self.skills,
        #     self.get_skill_from_model,
        # )
        # if user is not None and len(user.skills) > 1:
        #     for skill in user.skills[1:]:
        #         self.add_skill_combobox(skill)
        self.populate_combobox(
            self.role_combo_box,
            role,
            self.roles,
            self.get_role_from_model,
        )

    def add_skill_combobox(self, skill: Skill = None):
        # Add a new skill combobox
        skill_combo_box = QComboBox()
        self.populate_combobox(
            skill_combo_box,
            None,
            self.skills,
            self.get_skill_from_model,
        )

        skills_layout_toolbar = QHBoxLayout()

        skills_layout_toolbar.addWidget(skill_combo_box)

        self.skills_layout.addLayout(skills_layout_toolbar)

        # Ensure the layout and the parent widget update correctly
        self.skills_layout.invalidate()  # Recalculate layout
        self.skills_layout.parentWidget().adjustSize()  # Resize the dialog to fit the new content

        # Update the geometry of the parent widget if necessary
        self.skills_layout.parentWidget().updateGeometry()

        self.skill_comboboxes.append(skill_combo_box)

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

    def get_skill_from_model(self, row: int, model: TableModel):
        return (
            model.data(model.index(row, 2), Qt.ItemDataRole.DisplayRole)
            + " "
            + model.data(model.index(row, 1), Qt.ItemDataRole.DisplayRole)
        )
