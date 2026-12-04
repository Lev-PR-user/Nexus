from ..repositories import Cmactionrepository
from ..validator import Cmactionvalidator
from typing import Dict, Any, List, Optional
from fastapi import HTTPException

class Cmactionservice():

    def __init__(self, db):
        self.db = db
        self.repository = Cmactionrepository(db)
        self.validator = Cmactionvalidator(self.repository)

    @staticmethod
    def _public(db_maction):
        return {
            "id": db_maction.действие_id,
            "user": db_maction.пользователь,
            "action": db_maction.действие,
            "what_changed": db_maction.что_изменилось,
            "date_changed": db_maction.дата_изменения,
        }

    def Sget_all(self):
        return [self._public(mact) for mact in self.repository.get_maction_all()]
    
    def Sget_by_id(self, действие_id: int):

        db_maction = self.repository.get_maction_by_id(действие_id)

        return self._public(db_maction)

    def Screate_maction(self, mactiondata: Dict[str, Any]) -> Dict[str, Any]:

        self.validator.validate_create_action(mactiondata)

        db_maction_data = {
            "user": mactiondata["пользователь"],
            "action": mactiondata["действие"],
            "what_changed": mactiondata["что_изменилось"],
            "date_changed": mactiondata["дата_изменения"]
            }

        db_maction = self.repository.create_maction(db_maction_data)

        return {
            "message": "Действие создано",
            "action": self._public(db_maction)
        }

    def Sdelete_maction(self, действие_id: int) -> Dict[str, Any]:
        
        self.repository.delete_maction(действие_id)

        return {
            "message": "Действие удалено"
            }