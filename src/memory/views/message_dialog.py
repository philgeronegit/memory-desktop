import qtawesome as qta
from PyQt6.QtCore import QDateTime, Qt
from PyQt6.QtGui import QKeyEvent
from PyQt6.QtWidgets import (
    QCheckBox,
    QDialog,
    QFormLayout,
    QHBoxLayout,
    QListWidget,
    QListWidgetItem,
    QPushButton,
    QVBoxLayout,
)

from memory.entities.message import Message
from memory.views.table_model import TableModel
from memory.views.utils import input_factory


class MessageDialog(QDialog):
    def __init__(self, users: TableModel):
        super().__init__()
        self.setWindowTitle("Modifier message")
        self.setFixedSize(400, 250)
        self.setWindowIcon(qta.icon("fa5.envelope"))

        self.message = None
        self.users = users

        self.layout = QVBoxLayout()

        self.form_layout = QFormLayout()
        self.layout.addLayout(self.form_layout)

        label, self.text_input = input_factory("Texte :")
        self.form_layout.addRow(label, self.text_input)

        # Read at date/time input
        label, self.read_at_input = input_factory("Lu le :")
        self.form_layout.addRow(label, self.read_at_input)

        # self.read_at_label = QLabel("Lu le :")
        # self.read_at_input = QDateTimeEdit()
        # self.read_at_input.setCalendarPopup(True)
        # self.read_at_input.setDateTime(QDateTime.currentDateTime())
        # self.form_layout.addRow(self.read_at_label, self.read_at_input)

        # Checkbox to mark if message is read
        self.is_read_checkbox = QCheckBox("Marquer comme lu")
        self.is_read_checkbox.stateChanged.connect(self.on_read_state_changed)
        self.form_layout.addRow(self.is_read_checkbox)

        # ===== Lists =====
        self.available_list = QListWidget()
        # available_users = [
        #     "User 1",
        #     "User 2",
        #     "User 3",
        # ]
        # self.available_list.addItems(available_users)

        self.selected_list = QListWidget()

        # ===== Buttons between lists =====
        self.to_right_btn = QPushButton("▶")
        self.to_left_btn = QPushButton("◀")
        self.to_right_btn.clicked.connect(self.move_to_selected)
        self.to_left_btn.clicked.connect(self.move_to_available)

        buttons_layout = QVBoxLayout()
        buttons_layout.addStretch()
        buttons_layout.addWidget(self.to_right_btn)
        buttons_layout.addWidget(self.to_left_btn)
        buttons_layout.addStretch()

        # ===== Layout for lists + buttons =====
        lists_layout = QHBoxLayout()
        lists_layout.addWidget(self.available_list)
        lists_layout.addLayout(buttons_layout)
        lists_layout.addWidget(self.selected_list)

        self.layout.addLayout(lists_layout)

        self.button_layout = QHBoxLayout()
        self.cancel_button = QPushButton("Annuler")
        self.cancel_button.clicked.connect(self.reject)
        self.add_button = QPushButton("Ok")
        self.add_button.clicked.connect(self.accept)
        self.button_layout.addWidget(self.cancel_button)
        self.button_layout.addWidget(self.add_button)

        self.layout.addLayout(self.button_layout)
        self.setLayout(self.layout)

        # Initially disable read_at input
        self.read_at_input.setEnabled(False)

        # Connect textChanged signals to the validation method
        self.text_input.textChanged.connect(self.validate_inputs)

    def move_to_selected(self):
        for item in self.available_list.selectedItems():
            # Create new item with both text and UserRole data
            new_item = QListWidgetItem(item.text())
            new_item.setData(
                Qt.ItemDataRole.UserRole, item.data(Qt.ItemDataRole.UserRole)
            )
            self.selected_list.addItem(new_item)
            # Remove the original item from available list
            self.available_list.takeItem(self.available_list.row(item))

    def move_to_available(self):
        for item in self.selected_list.selectedItems():
            # Create new item with both text and UserRole data
            new_item = QListWidgetItem(item.text())
            new_item.setData(
                Qt.ItemDataRole.UserRole, item.data(Qt.ItemDataRole.UserRole)
            )
            self.available_list.addItem(new_item)
            # Remove the original item from selected list
            self.selected_list.takeItem(self.selected_list.row(item))

    def on_read_state_changed(self, state):
        """Enable/disable read_at input based on checkbox state"""
        self.read_at_input.setEnabled(state == Qt.CheckState.Checked.value)

    def keyPressEvent(self, event: QKeyEvent):
        if event.key() == Qt.Key.Key_Return or event.key() == Qt.Key.Key_Enter:
            if self.add_button.isEnabled():
                self.accept()
            else:
                event.ignore()
        elif event.key() == Qt.Key.Key_Escape:
            self.reject()
        else:
            super().keyPressEvent(event)

    def get_data(self) -> dict:
        id_message = None
        if hasattr(self, "message") and self.message is not None:
            id_message = self.message.id_message

        read_at = None
        if self.is_read_checkbox.isChecked():
            qt_datetime = self.read_at_input.dateTime()
            read_at = qt_datetime.toPython()
        users = [
            self.selected_list.item(i).text() for i in range(self.selected_list.count())
        ]
        user_ids = [
            self.selected_list.item(i).data(Qt.ItemDataRole.UserRole)
            for i in range(self.selected_list.count())
        ]
        print(f"Users selected: {users}, User IDs: {user_ids}")

        return {
            "text": self.text_input.text().strip(),
            "read_at": read_at,
            "id_message": id_message,
            "users": users,
            "user_ids": user_ids,
        }

    def validate_inputs(self) -> None:
        # Validates the inputs and enables the Add button
        text = self.text_input.text().strip()

        # Enable the Add button only if text field is not empty
        if text:
            self.add_button.setEnabled(True)
        else:
            self.add_button.setEnabled(False)

    def populate_fields(self, message: Message):
        if message is not None:
            self.message = message
            self.text_input.setText(message.text)
            self.read_at_input.setText(message.read_at)

            if message.read_at:
                self.is_read_checkbox.setChecked(True)
            else:
                self.is_read_checkbox.setChecked(False)

        model = self.users
        rows = model.rowCount(0)
        for row in range(rows):
            id = model.data(model.index(row, 0), Qt.ItemDataRole.DisplayRole)
            value = model.data(model.index(row, 1), Qt.ItemDataRole.DisplayRole)
            print(f"Adding user {value} with ID {id} to available list")
            item = QListWidgetItem(value)
            item.setData(Qt.ItemDataRole.UserRole, id)
            self.available_list.addItem(item)

        self.validate_inputs()

        if message is not None:
            self.setWindowTitle("Modifier message")
            self.add_button.setText("Modifier")

    def accept(self):
        """Validate and close dialog"""
        text = self.text_input.text().strip()
        if not text:
            return

        super().accept()

    def load_message(self, message: Message):
        """Load message data into the dialog for editing"""
        self.message = message
        self.text_input.setText(message.text)

        if message.read_at:
            self.is_read_checkbox.setChecked(True)
            qt_datetime = QDateTime.fromSecsSinceEpoch(int(message.read_at.timestamp()))
            self.read_at_input.setDateTime(qt_datetime)
        else:
            self.is_read_checkbox.setChecked(False)

    def get_message(self) -> Message:
        """Return the message object"""
        return self.message
