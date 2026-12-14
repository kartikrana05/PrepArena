from pydantic import BaseModel,Field, field_validator,model_validator, ConfigDict
from typing import Optional
from app.enums.test import Difficulty,TestType

from datetime import date





class TestBase(BaseModel):

    model_config=ConfigDict(str_strip_whitespace=True)

    exam_id:int= Field(gt=0,description="Examination ID")
    title:str=Field(min_length=2,max_length=150,description="Title of the test")
    test_type:TestType
    difficulty: Difficulty
    year:Optional[int]=Field(default=None, ge=2000)

    @field_validator("year")
    @classmethod
    def validate_year(cls,value:Optional[int])->Optional[int]:

        if value is not None and value> date.today().year:
            raise ValueError("Year cannot be in the future")
        
        return value


    @model_validator(mode="after")
    def validate_test_year(self):
        if self.test_type==TestType.PYQ and  self.year is None:
            raise ValueError("Year is required for PYQ")

        if self.test_type==TestType.MOCK and self.year is not None:
            raise ValueError("Mock tests cannot have an Exam year")

        return self










# TestCreate currently inherits everything from TestBase.
class TestCreate(TestBase):
    model_config=ConfigDict(extra="forbid")
    pass

class TestResponse(TestBase):
    id:int=Field(gt=0)








"""

pass -> python statement that performs on no operation 

Python requires an indented class body.


This is invalid- 
class TestCreate(TestBase):

This is valid- 

class TestCreate(TestBase):
    pass




"""