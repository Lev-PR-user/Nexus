from typing import Dict, Any, Optional, List
from ..models import ДействияM
from sqlalchemy.orm import Session
from fastapi import HTTPException

class Cactionrepository():
    def __init__(self, db: Session):
        self.db = db
    
    def get_action_by_id(self,  действие_id: int) -> Optional[ДействияM]:
        try:
            return self.db.query(ДействияM).filter(ДействияM.действие_id == действие_id).first()
        except HTTPException:
            self.db.rollback()
            raise

    def get_all_action(self) -> List[ДействияM]:
        try:
            return self.db.query(ДействияM).all()
        except HTTPException:
            self.db.rollback()
            raise

    def create_action(self, actiondata: Dict[str, Any]) -> Optional[ДействияM]:
        try:
            action_db = ДействияM(
                действие=actiondata["action"]
            )

            self.db.add(action_db)

            self.db.commit()

            self.db.refresh(action_db)

            return action_db
        except HTTPException:
            self.db.rollback()
            raise

    def delete_action(self, действие_id: int) -> bool:
        try:
            action_db = self.get_action_by_id(действие_id)

            if action_db is None:
                return False
            
            self.db.delete(action_db)

            return True
        except HTTPException:
            self.db.rollback()
            raise