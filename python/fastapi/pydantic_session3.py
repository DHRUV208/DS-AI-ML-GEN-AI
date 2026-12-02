# # NUmeric contraints

# from pydantic import BaseModel, Field, ValidationError
# from decimal import Decimal
# class TrainingPydantic(BaseModel):
#     id: int = Field(gt=0, le = 1000)
#     batch_size: int = Field(gt=0, multiple_of=8)
#     learning_rate: float = Field(gt=0.0, lt=1.0, allow_inf_nan=False)
#     budget_used: Decimal = Field(gt=0, max_digits=8, decimal_places=2)


# # valid
# t = TrainingPydantic(
#     id=10,
#     batch_size=32,
#     learning_rate=0.001,
#     budget_used=150.50

# )

# print(t)

# # invalid 
# try:
#     TrainingPydantic(
#         id = 100000,
#         batch_size=10,
#         learning_rate =1.8,
#         budget_used = 150.505
#     )
# except ValidationError as e:
#     print(e.error_count())
#     for err in e.errors():
#         print(f"Fields: {err['loc']}, Type: {err['type']}, message: {err['msg']}")
        
        # print(f"loc -> {err['loc']}, Type -> {err['type']}, Msg -> {e['msg']}")
print("-"*50)

# string constraint

from typing import Annotated
from pydantic import BaseModel, Field, ValidationError, StringConstraints

CleanStringContraint = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
RollNoValidator = Annotated[str, StringConstraints(
    strip_whitespace=True,
    to_upper=True,
    pattern = r"^[A-Za-z]{2,5}-\d{3}$"
)]
class BWTClass(BaseModel):
    name: CleanStringContraint
    roll_no: RollNoValidator

# valid
b = BWTClass(name="  Dhruv   ", roll_no="  ab-123 ")
print(b)


# invalid
try:
    BWTClass(
        name="     ",
        roll_no = "xyzpkfd"
    )
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(f"Fields: {err['loc']}, Type: {err['type']}, message: {err['msg']}")
print("-"*50)

# List Constraint

from typing import Annotated
from pydantic import BaseModel, Field, ValidationError, PositiveInt


ProbVal = Annotated[float, Field(ge=0.0, le=1.0, allow_inf_nan=False)]

class NewClass(BaseModel):
    request_id: PositiveInt
    class_prob: list[ProbVal] = Field(min_length=2, max_length=10)
    embedding: list[ProbVal] = Field(min_length=3, max_length=6, repr=False)


n = NewClass(request_id=101, class_prob = [0.5, 0.8], embedding=[0.12,0.44,0.44])

print(n)
print(n.embedding)

#  invlid
try:
    NewClass(
        request_id=-101
        ,
        class_prob=[1.5,0.8],
        embedding=[1.5,0.8,0.5,0.3,-2]
         )
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(f"fields: {err['loc']}, Type: {err['type']}, msg: {err['msg']}")

# strict & FRozen
from pydantic import BaseModel, Field, ValidationError

class StrictUser(BaseModel, frozen=True):
    user_id:int = Field(strict=True, frozen=True)
    val: int

u = StrictUser(user_id=10, val="10")
print(u)

v = StrictUser(user_id=12, val="10")

# v.user_id = 13
print(v)

from pydantic import BaseModel, Field, ValidationError

class Session(BaseModel):
    username: str
    api_key: str = Field(exclude=True)


s = Session(username="ram", api_key="bacacad")
print(s)
print(type(s))
print(s.api_key)
print(s.model_dump())

print(type(s)) 