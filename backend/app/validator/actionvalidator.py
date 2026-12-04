from typing import Dict, Any
from fastapi import HTTPException
from ..repositories import Cmactionrepository

class Cmactionvalidator:
    def __init__(self, repository: Cmactionrepository):
        self.repository = repository

    def validate_create_action(self,  mactiondata: Dict[str, Any]):

        required_fields = ["пользователь",  "действие", "что_изменилось", "дата_изменения"]

        for field in required_fields:
            if field not in mactiondata or not mactiondata[field]:
                raise HTTPException(status_code=400, detail=f"Поле '{field}' обязательно для заполнения")

        user = mactiondata["пользователь"]

        existing_user = self.repository.get_maction_by_user_id(user)

        if existing_user is None:
            raise HTTPException(status_code=400, detail=f"Такого пользователя нет")

        action = mactiondata["действие"]

        existing_action = self.repository.get_maction_by_id(action)

        if existing_action is None:
            raise HTTPException(status_code=400, detail=f"Такого '{existing_action}' действия нет")
