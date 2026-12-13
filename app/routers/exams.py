from fastapi import APIRouter, HTTPException, Path

router=APIRouter(prefix="/exams",tags=["Exams"])


exams=[
        {"id":1,"name":"AFCAT"},
        {"id":2,"name":"CDS"},
        {"id":3,"name":"NDA"}
    ]
# tags = to organize related endpoints in swagger UI

# prefix - common url path to every endpoint registered with this router

# @router.get("/") - effective router path - /exams/
# @router.get("/{id}") - /exams/{id}
@router.get("/")
def get_exams():
    return exams

@router.get("/stats")
def get_stats():
    return {"total_exams":3}

@router.get("/{exam_id}")
def get_exam(exam_id:int)->dict:
    for exam in exams:
        if(exam["id"]==exam_id):
            return exam
    raise HTTPException(status_code=404,detail="Exam category not found")





    
# Path - FastAPI Utility
# exam_id:int=Path(...)

# components-> Meaning , exam_id- parameter, int- expected_type, gt=0 -> greater than zero , description = Information displayed in API documentation , ge=0 -> greater than or equal to x>=0 , le=0 -> less than and equal to 0 x<=0, lt=0 ->less than to 0 x<0