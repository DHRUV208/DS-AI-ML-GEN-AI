# Q11. Serialization, Enum vs. StrEnum in model_dump(), & Export Filters (Industry-Ready — 9 Points — Step 5)
# A teammate asks why json.dumps(model.model_dump()) crashes on one Enum model but succeeds on another. Build a model to prove and control all export behaviors:



# Tasks:

# Define:
# Plain class PlanEnum(Enum): FREE = "free"; PRO = "pro"

from enum import Enum, StrEnum
from pydantic import BaseModel, ValidationError, ConfigDict
from uuid import UUID
import json

class PlanEnum(Enum):
    FREE = "free"
    PRO= "pro"


# class RoleStrEnum(StrEnum): STUDENT = "student"; MENTOR = "mentor"
class RoleStrEnum(StrEnum):
    STUDENT="student"
    MENTOR="mentor"


# Also create a second tiny model PlainEnumUser(BaseModel) with model_config = ConfigDict(use_enum_values=True) and plan: PlanEnum to show model_dump() emitting "pro" directly as a str.
class PlainEnumUser(BaseModel):
    model_config= ConfigDict(use_enum_values=True)
    plan: PlanEnum



# class UserAccount(BaseModel) with id: UUID, name: str, plan: PlanEnum, role: RoleStrEnum, bio: str | None = None, country: str = "India".
class UserAccount(BaseModel):
    id: UUID
    name: str
    plan: PlanEnum
    plan2: PlainEnumUser
    role: RoleStrEnum
    bio: str | None = None
    country:  str = "India"
    




# Instantiate u = UserAccount(id="d15782d9-3d8f-4624-a88b-c8e836569df8", name="Ram", plan="pro", role="mentor", bio=None).


try:
    u = UserAccount(
        id="d15782d9-3d8f-4624-a88b-c8e836569df8",
        name="Ram",
        plan="pro",
        plan2={"plan": "pro"},
        role="mentor",
        bio=None
    )
    print(u)
    print("-"*50)
    print(u.model_dump())
    # res=json.dumps(u.model_dump())
    res2 = json.dumps(u.model_dump(mode="json"))
    res3 = u.model_dump_json(indent=2)
    print("-"*50)
    print(res2)
    print("-"*50)
    print(res3)
    res4 = u.model_dump(exclude_none=True)
    res5 = u.model_dump(exclude_unset=True)
    print("-"*50)
    print(res4)
    print("-"*50)
    print(res5)


except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(f"{err['loc']}, {err['type']}, {err['msg']}")    
# Prove & Print:
# What u.model_dump() produces (notice plan and role remain Enum instances).
# That json.dumps(u.model_dump()) fails with TypeError (catch it in try / except TypeError), whereas json.dumps(u.model_dump(mode="json")) succeeds.
# What u.model_dump_json(indent=2) produces.
# The difference between u.model_dump(exclude_none=True) and u.model_dump(exclude_unset=True) (notice what happens to bio vs. country!).
# Also create a second tiny model PlainEnumUser(BaseModel) with model_config = ConfigDict(use_enum_values=True) and plan: PlanEnum to show model_dump() emitting "pro" directly as a str.