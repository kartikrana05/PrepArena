from fastapi import APIRouter,Path,HTTPException , Query
from typing import Optional
from datetime import date
from app.enums.test import Difficulty,TestType

from app.schemas.test import TestResponse



router=APIRouter(prefix="/tests",tags=["tests"])

current_year=date.today().year

tests = [
    # AFCAT (exam_id = 1)
    {"id": 1, "exam_id": 1, "title": "AFCAT Mock Test 01", "test_type": "MOCK", "difficulty": "EASY"},
    {"id": 2, "exam_id": 1, "title": "AFCAT PYQ 2025", "test_type": "PYQ", "difficulty": "MEDIUM", "year": 2025},
    {"id": 3, "exam_id": 1, "title": "AFCAT Mock Test 02", "test_type": "MOCK", "difficulty": "HARD"},
    {"id": 4, "exam_id": 1, "title": "AFCAT PYQ 2024", "test_type": "PYQ", "difficulty": "MEDIUM", "year": 2024},
    {"id": 5, "exam_id": 1, "title": "AFCAT General Awareness Practice", "test_type": "MOCK", "difficulty": "EASY"},
    {"id": 6, "exam_id": 1, "title": "AFCAT Reasoning Challenge", "test_type": "MOCK", "difficulty": "HARD"},
    {"id": 7, "exam_id": 1, "title": "AFCAT PYQ 2023", "test_type": "PYQ", "difficulty": "EASY", "year": 2023},
    {"id": 8, "exam_id": 1, "title": "AFCAT Full Length Mock 03", "test_type": "MOCK", "difficulty": "MEDIUM", "year": None},

    # # CDS (exam_id = 2)
    {"id": 9, "exam_id": 2, "title": "CDS Mock Test 01", "test_type": "MOCK", "difficulty": "EASY", "year": 2026},
    # {"id": 10, "exam_id": 2, "title": "CDS PYQ 2025", "test_type": "PYQ", "difficulty": "HARD", "year": 2025},
    # {"id": 11, "exam_id": 2, "title": "CDS English Practice Test", "test_type": "MOCK", "difficulty": "MEDIUM", "year": 2026},
    # {"id": 12, "exam_id": 2, "title": "CDS Mathematics PYQ 2024", "test_type": "PYQ", "difficulty": "HARD", "year": 2024},
    # {"id": 13, "exam_id": 2, "title": "CDS General Knowledge Mock", "test_type": "MOCK", "difficulty": "MEDIUM", "year": 2025},
    # {"id": 14, "exam_id": 2, "title": "CDS PYQ 2023", "test_type": "PYQ", "difficulty": "EASY", "year": 2023},
    # {"id": 15, "exam_id": 2, "title": "CDS Mathematics Challenge", "test_type": "MOCK", "difficulty": "HARD", "year": 2026},
    # {"id": 16, "exam_id": 2, "title": "CDS Full Length Mock 02", "test_type": "MOCK", "difficulty": "MEDIUM", "year": 2026},

    # # NDA (exam_id = 3)
    # {"id": 17, "exam_id": 3, "title": "NDA Mock Test 01", "test_type": "MOCK", "difficulty": "EASY", "year": 2026},
    # {"id": 18, "exam_id": 3, "title": "NDA PYQ 2026", "test_type": "PYQ", "difficulty": "MEDIUM", "year": 2026},
    # {"id": 19, "exam_id": 3, "title": "NDA Mathematics Mock", "test_type": "MOCK", "difficulty": "HARD", "year": 2025},
    # {"id": 20, "exam_id": 3, "title": "NDA GAT Practice Test", "test_type": "MOCK", "difficulty": "MEDIUM", "year": 2026},
    # {"id": 21, "exam_id": 3, "title": "NDA PYQ 2025", "test_type": "PYQ", "difficulty": "EASY", "year": 2025},
    # {"id": 22, "exam_id": 3, "title": "NDA English Practice Test", "test_type": "MOCK", "difficulty": "EASY", "year": 2026},
    # {"id": 23, "exam_id": 3, "title": "NDA PYQ 2024", "test_type": "PYQ", "difficulty": "HARD", "year": 2024},
    # {"id": 24, "exam_id": 3, "title": "NDA Full Length Mock 02", "test_type": "MOCK", "difficulty": "MEDIUM", "year": 2026},
    # {"id": 25, "exam_id": 3, "title": "NDA Advanced Mathematics Test", "test_type": "MOCK", "difficulty": "HARD", "year": 2025}
]

@router.get("/",response_model=list[TestResponse])
def get_tests(search:Optional[str]=Query(default=None,min_length=2,max_length=100),year:Optional[int]=Query(default=None,ge=2000,le=current_year),test_type:Optional[TestType]= None,exam_id:Optional[int]=Query(default=None,gt=0,le=20,description="Filter tests by Examintion ID"),difficulty:Optional[Difficulty]=Query(default=None)):
    res=[];

    for test in tests:
            if exam_id is not None and test["exam_id"]!=exam_id:
                continue
            if test_type is not None and test["test_type"]!=test_type:
                 continue
            if difficulty is not None and test["difficulty"]!=difficulty:
                continue
            if year is not None and test["year"]!=year:
                 continue
            if search is not None and search.lower()  not in (test["title"]).lower():
                 continue
            
            res.append(test)
    return res



@router.get("/stats")
def get_stats() -> dict:

    mock_count = 0
    pyq_count = 0

    for test in tests:

        if test["test_type"] == TestType.MOCK:
            mock_count += 1

        elif test["test_type"] == TestType.PYQ:
            pyq_count += 1

    return {
        "total_tests": len(tests),
        "mock_tests": mock_count,
        "pyq_tests": pyq_count
    }

@router.get("/{test_id}",response_model=TestResponse)
def get_test(test_id:int=Path(...,ge=0,lt=344)):
    for test in tests:
        if(test["id"]==test_id):
            return test
    raise  HTTPException(status_code=404,detail="Tests not found")








# Enum (Enumeration ) is used when you want to restrict a variable to a predefined set of allowed values


#  ENUM -> Create fixed collection of Values
# str-> Make enum values behave like strings
# ExamType -> Your custom enum type



# Query() is used for query parameter validation