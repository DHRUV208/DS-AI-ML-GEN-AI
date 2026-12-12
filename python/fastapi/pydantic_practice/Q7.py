# Q7. Numeric Constraints, Boundaries, & Blocking NaN/inf (Medium — 9 Points — Step 3)
# Create MLTrainingConfig(BaseModel) with:
from pydantic import BaseModel, ValidationError, Field

class MLTrainingConfig(BaseModel):
    epochs: int = Field(ge=1, le=500)
    batch_size: int = Field(gt=0, le=256, multiple_of=8, default=32) 
    learning_rate: float = Field(gt=0.0, lt=1.0,allow_inf_nan=False )
    dropout: float = Field(ge=0.0, le=0.5, allow_inf_nan=False, default=0.1)


try:
    t1 = MLTrainingConfig(epochs=1, learning_rate=0.001, dropout=0.0 )
    t2 = MLTrainingConfig(epochs=0, batch_size=7,learning_rat=float("nan"),dropout=float("inf"))
    print(t1)
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(f"{err['loc']}, {err['type']}, {err['msg']}")
    




# epochs: int strictly >= 1 and <= 500
# batch_size: int strictly > 0, <= 256, and a multiple of 8 (default 32)
# learning_rate: float strictly > 0.0 and < 1.0, blocking NaN and inf (allow_inf_nan=False)
# dropout: float >= 0.0 and <= 0.5, blocking NaN and inf (default 0.1)
# Tasks:

# Verify boundary case epochs=1, learning_rate=0.001, dropout=0.0 passes.
# Inside separate try / except ValidationError blocks (or a loop over bad cases), verify all 4 invalid inputs fail:
# epochs=0
# batch_size=15 (not a multiple of 8)
# learning_rate=float("nan")
# dropout=float("inf")



