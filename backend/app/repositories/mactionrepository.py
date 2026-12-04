from typing import Dict, Any, Optional, List
from sqlalchemy.orm import Session
from fastapi import HTTPException
from ..models import ЖурналДействийM, ПользователиM, ДействияM

class Cmactionrepository():

    def __init__(self, db: Session):
        self.db = db

    def get_maction_all(self) -> List[ЖурналДействийM]:
        try:
            return self.db.query(ЖурналДействийM).all()
        except HTTPException:
            self.db.rollback()
            raise

    def get_maction_by_id(self, действие_id: int) -> Optional[ЖурналДействийM]:
        try:
            return self.db.query(ЖурналДействийM).filter(ЖурналДействийM.действие_id == действие_id).first()
        except HTTPException:
            self.db.rollback()
            raise

    def get_maction_by_user_id(self, пользователь: int):
        try:
            return self.db.query(ПользователиM).filter(ПользователиM.пользователь_id == пользователь).first()
        except HTTPException:
            self.db.rollback()
            raise

    def get_action_by_id(self,  действие: int) -> Optional[ДействияM]:
        try:
            return self.db.query(ДействияM).filter(ДействияM.действие_id == действие).first()
        except HTTPException:
            self.db.rollback()
            raise

    def create_maction(self, mactiondata: Dict[str, Any]) -> ЖурналДействийM:
        try:
            maction_db = ЖурналДействийM(
                пользователь=mactiondata["user"],
                действие=mactiondata["action"],
                что_изменилось=mactiondata["what_changed"],
                дата_изменения=mactiondata["date_changed"]
            )

            self.db.add(maction_db)

            self.db.commit()

            self.db.refresh(maction_db)

            return maction_db
        
        except HTTPException:
            self.db.rollback()
            raise

    def delete_maction(self, действие_id: int) -> bool:
        try:
            maction_db = self.get_maction_by_id(действие_id)

            if maction_db is None:
                return False
            
            self.db.delete(maction_db)

            return True
        except HTTPException:
            self.db.rollback()
            raise