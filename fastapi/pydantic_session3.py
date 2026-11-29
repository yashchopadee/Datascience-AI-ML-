#Numeric constraints

from pydantic import BaseModel, Field,ValidationError
from decimal import Decimal


class TrainingPydantic(BaseModel):
    id: int = Field(gt=0, le=1000)
    batch_size: int = Field(gt = 0, multiple_of=8)
    learning_rate: float = Field(gt = 0.0, lt=1.0, allow_inf_nan=False)
    budget_used: Decimal = Field(gt= 0, max_digits=8, decimal_places=2)

#valid
t = TrainingPydantic(id=10, batch_size=32, learning_rate=0.001, budget_used = 150.50)
print(t)

#Invalid
try:
    TrainingPydantic(id=10,batch_size=15,learning_rate=2.001,budget_used=150.50)
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'], " --> ", err['msg'])

print("_"*50)

#String constraint 

from typing import Annotated
from pydantic import BaseModel, Field, ValidationError, StringConstraints

CleanStringConstraint = Annotated[str, StringConstraints (strip_whitespace =True, min_length=1)]

class BWTClass(BaseModel):
    name: CleanStringConstraint
    roll_no: str

# Valid senario
b= BWTClass(name = "  Ramanshu  ", roll_no = "ABC")
print(b)

print("-"*50)


from typing import Annotated
from pydantic import BaseModel, Field, ValidationError, StringConstraints

CleanStringContraing = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
RollNumberVal = Annotated[str, StringConstraints(strip_whitespace=True,to_upper=True, pattern=r"^[aA-Za-z]{2,5}-\d{3}$")]

#AB-102
class BWTClass(BaseModel):
    name: CleanStringContraing
    roll_no: RollNumberVal

#valid senario
b = BWTClass(name=" Ram ", roll_no=" ab-123")
print(b)

#invalid scenario
try:
    BWTClass(name="  ", roll_no="xyzlksajflksj")
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'], " --> ", err['msg'])

print("-"*50)

#LIST constraints 

from typing import Annotated
from pydantic import BaseModel, Field, ValidationError, PositiveInt

probVal = Annotated[float, Field(ge=0.0, le=1.0, allow_inf_nan=False)]

class NewClass(BaseModel):
    request_id: PositiveInt
    class_prob: list[probVal]= Field(min_length=2, max_length=10)
    embedding: list[probVal] = Field(min_length=3, max_length = 6, repr=False)

n = NewClass(request_id=101, class_prob=[0.5,0.8],embedding=[0.12,0.44,0.44])
print(n)
print(n.embedding)

c=n
print(c)
print(c.embedding)

print("-"*45)

#Invalid
try:
    NewClass(request_id=-1101, class_prob=[1.5,0.8],embedding = [0.12,0.44])
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'], " --> ", err['msg'])


print("<->"*50)

#strict and frozen
from pydantic import BaseModel, Field, ValidationError

class StrictUser(BaseModel):
    user_id: int = Field(strict=True, frozen=True)
    val:int
u = StrictUser(user_id=10,val="10")
print(u)


print("><"*50)

#strict(No type conversion. "123" is rejected for an int field.) 
#Frozen(The object is immutable after creation. Assigning to a field raises an error.)
#strict and frozen 
from pydantic import BaseModel, Field, ValidationError

class Session(BaseModel):
    username: str
    api_key: str = Field(exclude=True) # to stop the model is converted to a dict or JSON to use of exclude

s = Session(username="ram",api_key="bacdad")
print(s)
print(s.api_key)
print(s.model_dump())#exclude=True only protects serialization it will be show in dict format in json format