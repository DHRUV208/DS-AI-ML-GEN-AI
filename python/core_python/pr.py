from pydantic import BaseModel, ValidationError, Field, field_validator, computed_field, ConfigDict


class Student(BaseModel):
    # model_config = ConfigDict(validate_assignment=True)
    name: str = Field(min_length=2,ConfigDict=)
    age: int = Field(gt=15, lt=35, strict=True)
    course: list[str]
    course_marks: int = Field(ge=0, le=100, strict=True)

    @computed_field
    @property
    def marksToGrade(self)->str:
        if self.course_marks>80:
            return "grade A"
        elif self.course_marks>60:
            return "grade B"
        else:
            return "fail"

        


    
s1 = Student(
    name= "Dhruv",
    age=19,
    course = ["Eng", "hindi", "gen ai"],
    course_marks= 75
    )
s1.name=123
print(s1)
# try:
#     # s1 =Student(
#     # name= "Dhruv",
#     # age=19,
#     # course = ["Eng", "hindi", "gen ai"],
#     # course_marks= 75
#     # )
#     print(s1)
# except ValidationError as er:
#     print(er.errors()[0]['msg'])

