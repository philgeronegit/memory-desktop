import sys

import qtawesome as qta
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QAction, QShowEvent
from PyQt6.QtWidgets import (
    QApplication,
    QComboBox,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QRadioButton,
    QStatusBar,
    QTabWidget,
    QToolBar,
    QVBoxLayout,
    QWidget,
)

from memory.entities.user import User
from memory.utils.constants import ALL_USERS, BY_ROLE_USERS
from memory.views.components.clearable_line_edit import ClearableLineEdit
from memory.views.components.custom_table_view import (
    CustomTableView,
    CustomTableViewUser,
)
from memory.views.constants import LIGHT_GREEN_COLOR


class MemoryView(QMainWindow):
    def __init__(self, memory_app=None, debug: bool = False):
        super().__init__()
        icon = qta.icon("fa5s.brain")
        self.setWindowIcon(icon)
        self.setWindowTitle("Memory")

        self.memory_app = memory_app
        self.create_ui()

        self.setMinimumWidth(1024)
        self.setMinimumHeight(768)
        self.resize(1200, 800)

        # Center the window on the screen
        self.center()

        self.debug = debug
        self._first_show = True

    def showEvent(self, event: QShowEvent):
        """Override showEvent to call login on first show"""
        super().showEvent(event)

        # Only call login on the first time the window is shown
        if self._first_show:
            self._first_show = False
            # Use QTimer.singleShot to call login after the UI is fully rendered
            QTimer.singleShot(100, self.login)

    def center(self):
        # Center the window on the screen using QScreen
        screen = QApplication.primaryScreen()
        screen_geometry = screen.availableGeometry()
        window_geometry = self.frameGeometry()
        window_geometry.moveCenter(screen_geometry.center())
        self.move(window_geometry.topLeft())

    def create_ui(self):
        self.menu = self.menuBar()
        self.file_menu = self.menu.addMenu("Fichier")
        self.exit_action = self.file_menu.addAction("Quitter")
        self.exit_action.triggered.connect(self.close)
        self.user_menu = self.menu.addMenu("Utilisateur")
        self.login_action = self.user_menu.addAction("Login")
        self.login_action.triggered.connect(self.login)
        self.logout_action = self.user_menu.addAction("Logout")
        self.logout_action.triggered.connect(self.logout)
        self.logout_action.setEnabled(False)
        self.user_add_action = self.user_menu.addAction("Ajouter")
        self.user_add_action.triggered.connect(self.user_add)

        self.centralWidget = QWidget()

        self.layout = QVBoxLayout()
        self.layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.centralWidget.setLayout(self.layout)

        self.tab = QTabWidget()

        self.users_tab = QWidget()
        self.users_tab_layout = QVBoxLayout()
        self.users_tab_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.users_tab.setLayout(self.users_tab_layout)
        self.tab.addTab(self.users_tab, "Utilisateurs")

        self.roles_tab = QWidget()
        self.roles_tab_layout = QVBoxLayout()
        self.roles_tab_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.roles_tab.setLayout(self.roles_tab_layout)
        self.tab.addTab(self.roles_tab, "Rôles")

        self.skills_tab = QWidget()
        self.skills_tab_layout = QVBoxLayout()
        self.skills_tab_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.skills_tab.setLayout(self.skills_tab_layout)
        self.tab.addTab(self.skills_tab, "Compétences")

        self.notes_tab = QWidget()
        self.notes_tab_layout = QVBoxLayout()
        self.notes_tab_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.notes_tab.setLayout(self.notes_tab_layout)
        self.tab.addTab(self.notes_tab, "Notes")

        self.messages_tab = QWidget()
        self.messages_tab_layout = QVBoxLayout()
        self.messages_tab_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.messages_tab.setLayout(self.messages_tab_layout)
        self.tab.addTab(self.messages_tab, "Messages")

        self.layout.addWidget(self.tab)

        self.search_input = ClearableLineEdit()
        self.search_input.setPlaceholderText("Recherche...")
        self.users_tab_layout.addWidget(self.search_input)

        self.filter_layout = QHBoxLayout()
        self.filter_layout.setAlignment(Qt.AlignmentFlag.AlignLeft)
        self.all_users_radio = QRadioButton("Tous les utilisateurs")
        self.all_users_radio.setProperty("type", ALL_USERS)
        self.all_users_radio.setChecked(True)

        self.by_role_users_radio = QRadioButton("Utilisateurs par rôle")
        self.by_role_users_radio.setProperty("type", BY_ROLE_USERS)

        self.roles_combo_box = QComboBox()
        self.roles_combo_box.setMinimumWidth(200)

        self.filter_layout.addWidget(self.all_users_radio)
        self.filter_layout.addWidget(self.by_role_users_radio)
        self.filter_layout.addWidget(self.roles_combo_box)
        self.users_tab_layout.addLayout(self.filter_layout)

        self.table_views = []

        self.users_table = CustomTableViewUser("users", self.memory_app)
        self.users_table.row_selected.connect(self.on_row_selected)
        self.table_views.append(self.users_table)
        self.users_tab_layout.addWidget(self.users_table)

        self.roles_table = CustomTableView("roles", self.memory_app)
        self.roles_table.row_selected.connect(self.on_row_selected)
        self.table_views.append(self.roles_table)
        self.roles_tab_layout.addWidget(self.roles_table)

        self.skills_table = CustomTableView("skills", self.memory_app)
        self.skills_table.row_selected.connect(self.on_row_selected)
        self.table_views.append(self.skills_table)
        self.skills_tab_layout.addWidget(self.skills_table)

        self.notes_table = CustomTableView("notes", self.memory_app)
        self.notes_table.row_selected.connect(self.on_row_selected)
        self.table_views.append(self.notes_table)
        self.notes_tab_layout.addWidget(self.notes_table)

        self.messages_table = CustomTableView("messages", self.memory_app)
        self.messages_table.row_selected.connect(self.on_row_selected)
        self.table_views.append(self.messages_table)
        self.messages_tab_layout.addWidget(self.messages_table)

        self.setCentralWidget(self.centralWidget)

        self.create_toolbar()

        # Create a QTimer for debouncing
        self.search_timer = QTimer()
        self.search_timer.setSingleShot(True)
        self.search_timer.timeout.connect(self.perform_search)

        # Connect the textChanged signal to restart the timer
        self.search_input.textChanged.connect(self.restart_search_timer)

    def on_row_selected(self, name, row):
        print(f"Table {name} Row {row} selected")
        if name == "users":
            self.memory_app.user_controller.set_selected_user(row)

    def handle_radio_button_toggled(self):
        rbtn = self.sender()
        print(f"Radio button toggled: {rbtn.property('type')}")
        self.memory_app.user_controller.filter_change(rbtn.property("type"))

    def closeEvent(self, event):
        event.accept()
        sys.exit()

    def login(self):
        user, access_token = self.memory_app.login_controller.login(self.debug)
        if access_token:
            self.update_user_actions(user)
            self.memory_app.read_all(access_token)

            rows = self.memory_app.role_controller.roles_model.rowCount(0)

            # Block signals while populating the combo box to prevent unwanted triggering
            self.roles_combo_box.blockSignals(True)
            for row in range(rows):
                id = self.memory_app.role_controller.roles_model.data(
                    self.memory_app.role_controller.roles_model.index(row, 0),
                    Qt.ItemDataRole.DisplayRole,
                )
                name = self.memory_app.role_controller.roles_model.data(
                    self.memory_app.role_controller.roles_model.index(row, 1),
                    Qt.ItemDataRole.DisplayRole,
                )
                self.roles_combo_box.addItem(name, id)
            # Re-enable signals after population is complete
            self.roles_combo_box.blockSignals(False)

    def logout(self):
        self.memory_app.login_controller.logout()

    def user_add(self):
        self.tab.setCurrentIndex(1)
        self.memory_app.user_controller.add()

    def author_add(self):
        self.tab.setCurrentIndex(2)
        self.memory_app.author_controller.add()

    def set_tab_visibility(self, is_visible: bool):
        self.tab.setTabVisible(1, is_visible)
        self.tab.setTabVisible(2, is_visible)
        self.tab.setTabVisible(3, is_visible)
        self.tab.setTabVisible(4, is_visible)

    def update_user_actions(self, user: User = None):
        """Update the actions available to the user"""
        if user is None:
            self.user_add_action.setVisible(False)
            self.login_action.setEnabled(True)
            self.logout_action.setEnabled(False)
            self.set_tab_visibility(False)
            self.add_action.setEnabled(False)
            self.modify_action.setEnabled(False)
            self.delete_action.setEnabled(False)
            for table in self.table_views:
                table.add_action.setEnabled(False)
                table.modify_action.setEnabled(False)
                table.delete_action.setEnabled(False)
                if table.name == "books":
                    table.borrow_action.setEnabled(False)
                    table.restore_action.setEnabled(False)
                    table.reserve_action.setEnabled(False)
            return

        self.login_action.setEnabled(False)
        self.logout_action.setEnabled(True)

        if user.is_admin:
            self.user_menu.setEnabled(True)
            self.user_add_action.setVisible(True)
            self.set_tab_visibility(True)
            self.add_action.setEnabled(True)
            self.modify_action.setEnabled(True)
            self.delete_action.setEnabled(True)
            for table in self.table_views:
                table.add_action.setEnabled(True)
                table.modify_action.setEnabled(True)
                table.delete_action.setEnabled(True)
        else:
            self.user_menu.setEnabled(False)
            self.user_add_action.setVisible(False)
            self.set_tab_visibility(False)
            self.add_action.setEnabled(False)
            self.modify_action.setEnabled(False)
            self.delete_action.setEnabled(False)
            for table in self.table_views:
                table.add_action.setEnabled(False)
                table.modify_action.setEnabled(False)
                table.delete_action.setEnabled(False)

    def create_toolbar(self):
        toolbar = QToolBar("Main Toolbar")
        self.addToolBar(toolbar)

        add_icon = qta.icon("fa5s.user", color=LIGHT_GREEN_COLOR)
        modify_icon = qta.icon("fa5s.edit", color=LIGHT_GREEN_COLOR)
        delete_icon = qta.icon("fa5s.trash", color=LIGHT_GREEN_COLOR)

        self.add_action = QAction(add_icon, "Ajouter utilisateur", self)
        self.add_action.setEnabled(False)
        toolbar.addAction(self.add_action)
        self.modify_action = QAction(modify_icon, "Modifier utilisateur", self)
        self.modify_action.setEnabled(False)
        toolbar.addAction(self.modify_action)
        self.delete_action = QAction(delete_icon, "Supprimer utilisateur", self)
        self.delete_action.setEnabled(False)
        self.delete_action.setShortcut("Ctrl+D")
        toolbar.addAction(self.delete_action)

        self.setStatusBar(QStatusBar(self))

    def connect_signals(self):
        self.all_users_radio.toggled.connect(self.handle_radio_button_toggled)
        self.by_role_users_radio.toggled.connect(self.handle_radio_button_toggled)
        self.add_action.triggered.connect(self.memory_app.user_controller.add)
        self.modify_action.triggered.connect(self.memory_app.user_controller.modify)
        self.delete_action.triggered.connect(self.memory_app.user_controller.delete)
        self.roles_combo_box.currentIndexChanged.connect(
            self.memory_app.user_controller.roles_combo_box_changed
        )
        for table in self.table_views:
            table.connect_signals()

    #############################
    # Debounce search functions #
    #############################
    def restart_search_timer(self):
        """Restart the search timer"""
        self.search_timer.start(500)

    def perform_search(self):
        """Perform a search when the timer times out"""
        search_text = self.search_input.text().strip()
        print(f"Searching for: {search_text}")
        self.memory_app.user_controller.perform_search(search_text)
