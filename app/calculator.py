from app.schemas.test import TestCreate


test = TestCreate(
    exam_id=1,
    title="AFCAT Mock Test 01",
    test_type="MOCK",
    difficulty="EASY"
)

print(type(test))

print(test.title)
print(test.exam_id)
json_data = test.model_dump_json()


data = test.model_dump(mode="json")

print(data)

print(json_data)