from fastapi import APIRouter,Path,HTTPException


router=APIRouter(prefix="/tests",tags=["tests"])

tests = [
        {"id":1,"exam_id":1,"title":"Afcat Mock Test 01", "test_type":"MOCK"},
        {"id":2,"exam_id":1,"title":"Afcat Pyq 2025", "test_type":"PYQ"},
        {"id":3,"exam_id":2,"title":"Cds Mock test 01","test_type":"MOCK"},
        {"id":4,"exam_id":3,"title":"NDA Pyq 2026","test_type":"PYQ"},
        {"id":5,"exam_id":3,"title":"NDA Mock  Test","test_type":"MOCK"}
    ]


@router.get("/")
def get_tests():
    return tests



@router.get("/stats")
def get_stats():
    return {
    "total_tests": 4,
    "mock_tests": 2,
    "pyq_tests": 2
}

@router.get("/{test_id}")
def get_test(test_id:int=Path(...,ge=0,lt=344)):
    for test in tests:
        if(test["id"]==test_id):
            return test
    raise  HTTPException(status_code=404,detail="Tests not found")
