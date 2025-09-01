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

from memory.entities.user import User
from memory.views.table_model import TableModel
from memory.views.utils import input_factory


class UserDialog(QDialog):
    def __init__(self, roles: TableModel):
        super().__init__()
        self.setWindowTitle("Utilisateur")
        self.setFixedSize(400, 200)
        self.setWindowIcon(qta.icon("fa5s.user"))

        self.user = None
        self.roles = roles

        self.layout = QVBoxLayout()

        self.form_layout = QFormLayout()
        self.layout.addLayout(self.form_layout)

        label, self.name_input = input_factory("Nom :")
        self.form_layout.addRow(label, self.name_input)

        label, self.email_input = input_factory("Email :")
        self.form_layout.addRow(label, self.email_input)

        label, self.avatar_input = input_factory("Avatar URL :")
        self.form_layout.addRow(label, self.avatar_input)

        label = QLabel("Role :")
        self.role_combo_box = QComboBox()
        self.form_layout.addRow(label, self.role_combo_box)

        label, self.password_input = input_factory("Mot de passe ")
        self.password_label = label
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.form_layout.addRow(label, self.password_input)

        self.is_admin_checkbox = QCheckBox("Administrateur")
        self.is_admin_checkbox.setToolTip(
            "Cochez cette case si l'utilisateur est un administrateur."
        )
        self.form_layout.addRow("", self.is_admin_checkbox)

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
        self.email_input.textChanged.connect(self.validate_inputs)

    def keyPressEvent(self, event: QKeyEvent):
        if event.key() == Qt.Key.Key_Return or event.key() == Qt.Key.Key_Enter:
            if self.add_button.isEnabled():
                self.accept()
            else:
                event.ignore()
        else:
            super().keyPressEvent(event)

    def get_data(self) -> dict:
        id_user = None
        if hasattr(self, "user") and self.user is not None:
            id_user = self.user.id_user
        return {
            "name": self.name_input.text().strip(),
            "email": self.email_input.text().strip(),
            "avatar_url": self.avatar_input.text().strip(),
            "role_name": self.role_combo_box.currentText(),
            "role_id": self.role_combo_box.currentData(),
            "password": self.password_input.text().strip(),
            "id_user": id_user,
            "is_admin": self.is_admin_checkbox.isChecked(),
        }

    def validate_inputs(self) -> None:
        # Validates the inputs and enables the Add button
        name = self.name_input.text().strip()
        email = self.email_input.text().strip()
        is_email = "@" in email and "." in email
        is_password = True
        if self.user is not None:
            is_password = len(self.password_input.text().strip()) >= 3

        # Enable the Add button only if all fields are not empty and valid
        if name and is_email:
            self.add_button.setEnabled(True)
        else:
            self.add_button.setEnabled(False)

    def populate_fields(self, user: User):
        role = None
        if user is not None:
            self.user = user
            self.name_input.setText(user.username)
            self.email_input.setText(user.email)
            self.avatar_input.setText(user.avatar_url or "")
            role = user.role_name
            self.role_combo_box.setCurrentText(role)
            self.is_admin_checkbox.setChecked(
                True
            ) if user.is_admin else self.is_admin_checkbox.setChecked(False)
        self.populate_combobox(
            self.role_combo_box,
            role,
            self.roles,
            self.get_role_from_model,
        )

        self.validate_inputs()

        if user is not None:
            self.setWindowTitle("Modifier utilisateur")
            self.add_button.setText("Modifier")
            self.password_label.setVisible(False)
            self.password_input.setVisible(False)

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
