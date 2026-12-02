from typing import Literal
from pydantic import BaseModel, ValidationError

class Student(BaseModel):
    name: str
    mode: Literal["Online", "Offline"]

s1 = Student(name = "Dhruv", mode = "Online")
print(s1)
try:
    Student(
        name="Ram",
        mode="xyz"
    )
except ValidationError as e:
    for er in e.errors():
        print(er["msg"])
    

print("-"*50)

from enum import StrEnum
from pydantic import BaseModel, ValidationError

class FeeStatus(StrEnum):
    PENDING ="pending"
    PAID = "paid"
    FAILED = "failed"

class Student(BaseModel):
    name: str
    status: FeeStatus

f1 = Student(name="Dhruv", status=FeeStatus.PAID)
print(f1)


# UUID VALIDATION
from pydantic import BaseModel, ValidationError
from uuid import UUID

class User(BaseModel):
    id: UUID
    name: str

u = User(
    id= "7ebc6d53-cb98-43e0-9c08-4ebe0c32235c",
    name="Dhruv"
)

print(u)

try:
    User(
        id = "xyzzz",
        name="Dhruv"
    )
except ValidationError as e:
    print(e.error_count())
    for er in e.errors():
        print(er['loc'], " -> ", er['msg'])



from pydantic import BaseModel, ValidationError, PastDate, FutureDate
from datetime import date



class User(BaseModel):
    name: str
    dob: PastDate
    retirement_date: FutureDate

u = User(
    name="Dhruv",
    dob = "2025-12-20",
    retirement_date= "2027-12-20"

)
print(u)

# Date Validation

try:
    User(
        name = "Dhruv",
        dob = "2027-12-20",
        retirement_date = "2025-12-20"
    )
except ValidationError as e:
    for er in e.errors():
        print(er['msg'])

# Aware Datetime
from pydantic import BaseModel, ValidationError, AwareDatetime

class LoginEvent(BaseModel):
    user: str
    login_time: AwareDatetime

l = LoginEvent(
    user = "Dhruv",
    login_time="2025-04-04T18:00:00+05:30"
)
print(l)
print(l.login_time.tzinfo)

l = LoginEvent(
    user = "Dhruv",
    login_time="2025-04-09T18:00:00Z"
)

print(l)
print(l.login_time.tzinfo)

try:
    LoginEvent(
        user="Ram",
        login_time="2025-04-09T18:00:00"
    )
except ValidationError as e:
    print(e.errors()[0]['msg'])   


# secret str
from pydantic import BaseModel, ValidationError, SecretStr

class AppLogin(BaseModel):
    username: str
    password: SecretStr

login = AppLogin(username="bwtuser",
password="my_password")
print(login)
print(login.password.get_secret_value())

# http url
from pydantic import BaseModel, ValidationError, HttpUrl

class Website(BaseModel):
    name: str
    url: HttpUrl

w = Website(
    name = "Google",
    url = "https://google.com"
)

print(w)

try:
    Website(
        name = "Google",
        url = "ahaldld"
    )
except ValidationError as e:
    print(e.error_count())
    for er in e.errors():
        print(er['loc'], " --> ", er['msg'])

# File Path
from pydantic import BaseModel, ValidationError, FilePath

class DataLoader(BaseModel):
    file: FilePath

l = DataLoader(file=r"/Users/dhruvmehta/Developer/code/DS-AI-ML-GEN-AI/python/fastapi/campusX/pydantic_sess_4.py")
print(l)


#  Bytesize
from pydantic import BaseModel, ValidationError, ByteSize

class ServerConfig(BaseModel):
    ram: ByteSize

s = ServerConfig(ram="100GB")
print(s)
print(s.ram.human_readable())
print(s.ram.human_readable(decimal=True))

from pydantic import BaseModel, ValidationError, Json

class Config(BaseModel):
    settings: Json[dict[str, int]]


val = '{"age": 10, "class": 12 }'

c = Config(settings=val)
print(c)