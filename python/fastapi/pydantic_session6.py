from pydantic import BaseModel, ValidationError, Field
from datetime import datetime, UTC
from uuid import UUID, uuid4
from typing import Literal

class BaseRecord(BaseModel):
    id: UUID = Field(default_factory = uuid4)
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    status: str = "active"

class DataSet(BaseRecord):
    name: str
    rows: int
    status: str = "ready"



class TrainedModel(BaseRecord):
    model_name: str
    accuracy: float

try:
    d1 = DataSet(
        id="71a1060b-0ad4-425f-bf69-5ad717fe98f3",
        name="training_data.csv",
        rows=500000
    )
    t1 = TrainedModel(
        id="71a1060b-0ad4-425f-bf69-5ad717fe98f3",
        model_name="test_model", accuracy=93.75)
    print(d1)
    print("-"*50)
    print(t1)
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(f"{err['loc']}, {err['type']}, {err['msg']}")

# GENERIC 
from typing import TypeVar, Generic
T = TypeVar("T")
X = TypeVar("X")

class SimpleStudent(BaseModel):
    name: str
    gpa: float

class yz(BaseModel):
    status: str = "OK"


class Response(BaseModel, Generic[T,X]):
    success: bool
    message: str
    data: T
    data2:X

try:

    r_stud = Response[yz, yz](
    success=True,
    message="Test message",
    data= {"status": "not okay"},
    data2={}

   
)

    r_stud_2 = Response[yz, SimpleStudent](
        success=True,
        message="Test message 2",
        data={"status": "all okay"},
        data2={"name": "Piyush", "gpa": 4.9}
    )

    print(f"Name: {r_stud_2.data2.name}")
    print(r_stud)
    print(r_stud_2)
except ValidationError as e:
    for err in e.errors():
        print(f"{err['loc']}, {err['type']}, {err['msg']}")


class Product(BaseModel):
    p_name: str
    price: int

p_resp = Response[Product, yz](
    success= True,
    message="abcde",
    data={"p_name": "laptop", "price": 2121},
    data2={}

)

print(p_resp)


class BatchResult(BaseModel, Generic[T]):
    total: int
    items: list[T]

InputT = TypeVar("Input")
OutputT = TypeVar("OutputT")

class EvalRecord(BaseModel, Generic[InputT, OutputT]):
    input_data : InputT
    output_data : OutputT

class Prompt(BaseModel):
    text: str

class Answer(BaseModel):
    response: str
    confidence: float

try:
    ev = EvalRecord[Prompt, Answer](
        input_data = {"text": "Hi"},
        output_data={"response": "Hello!!", "confidence": 0.99}
    
    )
    print(ev)
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(f"{err['loc']}, {err['type']}, {err['msg']}")

print("-"*50)

try:
    class TestDemo(BaseModel):
        title: str
        subtask: list["TestDemo"] = Field(default_factory = list)

except NameError as e:
    print(e)

print("-"*50)
class AgentTask(BaseModel):
    title: str
    completed: bool = False
    subtask: list["AgentTask"] = Field(default_factory = list)

AgentTask.model_rebuild()

p1 = AgentTask(
    title = "Build Resume",
    subtask=[
        {"title": "Extract Info","completed": True},
        {"title": "education score",
        "subtask": [
            {"title": "school"},
            {"title": "certificates"}
        ]
        }
    ]
)
print(p1.model_dump_json(indent=2))

#  mutual recursion

class Author(BaseModel):
    name: str
    books: list["Book"] = Field(default_factory=list)

class Book(BaseModel):
    title: str
    co_authors: list["Author"]  =Field(default_factory = list)

Author.model_rebuild()
Book.model_rebuild()

author = Author(
    name="Dhruv",
    books = [
        {"title": "Python", "co_authors": [{"name": "Piyush"}]}
    ]
)

print(author.model_dump_json(indent = 2))