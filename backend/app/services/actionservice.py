from ..repositories import Cactionrepository
from typing import Dict, Any, List
from fastapi import HTTPException

class Cactionservice():

    def __init__(self, db):
        self.db = db 
        self.repository = Cactionrepository(db)

    @staticmethod
    def public(db_action):
        return {
            "id": db_action.действие_id,
            "action": db_action.действие
        }

    def Sget_all(self):
        return [self.public(act) for act in self.repository.get_all_action()]

    def Sget_by_id(self, действие_id: int):
        db_action = self.repository.get_action_by_id(действие_id)
        return self.public(db_action)

    def Screate_action(self, actiondata: Dict[str, Any]) -> Dict[str, Any]:
        
        db_action_data = {
            "action": actiondata["действие"]
        } 

        db_action = self.repository.create_action(db_action_data)

        return { 
            "message": "Действие успешно создано",
            "action": self.public(db_action)
        }

    def Sdelete_action(self, действие_id: int):

        self.repository.delete_action(действие_id)

        return {
            "message": "Удалено"
        }