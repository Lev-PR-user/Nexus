from typing import Dict, Any, Optional
from fastapi import Depends, HTTPException, APIRouter
from sqlalchemy.orm import Session
from ..db import get_db
from ..services import Cactionservice, require_roles, get_current_user

ARoute = APIRouter(
    prefix="/action", 
    tags=["/action"],
    dependencies=[Depends(require_roles(["админ"]))]
    )

@ARoute.get("/get_all")
def get_all(db: Session = Depends(get_db)):
    try:
        service = Cactionservice(db)
        return service.Sget_all()
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ошибка при получении действия: {str(e)}")

@ARoute.get("/get")
def get_action(действие_id: int, db: Session = Depends(get_db)):
    try:
        service = Cactionservice(db)
        return service.Sget_by_id(действие_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ошибка при получении действия: {str(e)}")
    
@ARoute.post("/create_action")
def create_action(actiondata: Dict[str, Any], db: Session = Depends(get_db)):
    try:
        service = Cactionservice(db)
        return service.Screate_action(actiondata)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ошибка при получении действия: {str(e)}")

@ARoute.delete("/action_delete")
def delete_action(действие_id: int, db: Session = Depends(get_db)):
    try:
        service = Cactionservice(db)
        return service.Sdelete_action(действие_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ошибка при получении действия: {str(e)}")