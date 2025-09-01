from PyQt6.QtCore import Qt

from memory.entities.skill import Skill
from memory.managers.skill_manager import SkillManager
from memory.utils.selection import get_selected_indexes
from memory.utils.viewport import update_viewport
from memory.views.table_model import TableModel


class SkillController:
    def __init__(self, view, dialog_manager):
        self.skills_model = None
        self.skill_manager = SkillManager()
        self.view = view
        self.dialog_manager = dialog_manager

    def set_access_token(self, access_token: str):
        """Set the access token for authenticated requests"""
        self.skill_manager.skill_repository.set_access_token(access_token)

    def read_all(self):
        df = self.skill_manager.read_all()
        self.skills_model = TableModel(df)
        self.update_viewport_skills()

    def add(self):
        """Add a new skill to the list"""
        new_skill = self.dialog_manager.add_skill()
        if new_skill is None:
            return
        self.skill_manager.insert(new_skill)
        self.read_all()

    def modify(self):
        """Modify a skill from the list"""
        skill = self.get_selected_skill()
        if skill is None:
            return

        existing_skill = self.dialog_manager.modify_skill(skill)
        if existing_skill is None:
            return
        self.skill_manager.modify(existing_skill)
        self.read_all()

    def delete(self):
        """Delete a skill from the list"""
        skill = self.get_selected_skill()
        if skill is None:
            return

        to_delete = self.dialog_manager.delete_skill(skill)
        if not to_delete:
            return
        self.skill_manager.delete(skill.id)
        self.read_all()

    def find_skill(self, id: int) -> Skill | None:
        """Find a skill by id"""
        role_df = self.skills_model.raw_data[
            self.skills_model.raw_data["id_technical_skill"] == id
        ]
        if role_df.empty:
            return None
        skill = Skill(
            role_df["nom"].values[0],
            id,
        )
        return skill

    def get_selected_skill(self) -> dict:
        """Get the selected skill from the table"""
        indexes = get_selected_indexes(self.view.skills_table)
        if indexes is None:
            return None

        selected_skill = None

        for index in indexes:
            if index.isValid():
                row = index.row()
                skill = Qt.ItemDataRole.DisplayRole

                id = self.skills_model.data(self.skills_model.index(row, 0), skill)
                nom = self.skills_model.data(self.skills_model.index(row, 1), skill)
                selected_skill = Skill(nom, id)
                break

        return selected_skill

    def update_viewport_skills(self):
        update_viewport(self.view.skills_table, self.skills_model)
