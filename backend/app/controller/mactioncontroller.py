from typing import Dict, Any, Optional
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..db import get_db
from ..services import Cmactionservice, require_roles


AMRoute = APIRouter(
    prefix="/maction", 
    tags=["/maction"],
    dependencies=[Depends(require_roles(["админ"]))]
    )

@AMRoute.get("/get_all")
def get_all_maction(db: Session = Depends(get_db)):
    try:
        service = Cmactionservice(db)
        return service.Sget_all()
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ошибка при получении действий {str(e)}")

@AMRoute.get("/get_by_id")
def get_all_maction_by_id(действие_id: int, db: Session = Depends(get_db)):
    try: 
        service = Cmactionservice(db)
        return service.Sget_by_id(действие_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ошибка при получении действий {str(e)}")

@AMRoute.post("/create")
def create_maction(mactiondata: Dict[str, Any], db: Session = Depends(get_db)):
    try: 
        service = Cmactionservice(db)
        return service.Screate_maction(mactiondata)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ошибка при получении действий {str(e)}")

@AMRoute.delete("/delete")
def delete_maction(действие_id: int, db: Session = Depends(get_db)):
    try: 
        service = Cmactionservice(db)
        return service.Sdelete_maction(действие_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ошибка при получении действий {str(e)}")
