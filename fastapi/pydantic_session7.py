"""
#Custom Validators

1. Input Gate - check and clean massy or wrong data coming in 
2. OutPut formatter - format clean data going out


5 stage in lifecycle

1. @model_validatro(mode ='before')
2. @field_validator(mode = 'before') "$45.50" 45.50
3. core type & field(..)
4. @field_validator(mode='after')
5. @model_validator(mode='after)
"""
from pydantic import BaseModel,field_validator,ValidationError
from typing import Any
print("><"*30)


#1. @model_validatro(mode ='before')

class SimpleStudent(BaseModel):
    name:str

    @field_validator("name")
    @classmethod
    def clean_name(cls,v: str) -> str:
        v = v.strip().title()
        if not v:
            raise ValueError("Name can not be empty")
        return v

s = SimpleStudent(name = "Yash Patil")
print(s)

try:
    SimpleStudent(name=" ")
except ValidationError as e:
    print(e.errors()[0]["msg"])

#Multi-field validator
print("*>"*30)


from pydantic import BaseModel, field_validator, ValidationError


class CompanyDate(BaseModel):
    name: str
    email: str

    @field_validator("name")
    @classmethod
    def clean_name(cls, v: str) -> str:
        v = v.strip().title()

        if not v:
            raise ValueError("Name can not be empty")

        return v

    @field_validator("email")
    @classmethod
    def check_company_domain(cls, v: str) -> str:
        v = v.strip().lower()

        if not v.endswith("@company.com"):
            raise ValueError("Must have company.com domain")

        return v


# Valid scenario
c = CompanyDate(name=" yash", email="abc@company.com")
print(c)
print(">*<"*20)

# Invalid scenario
try:
    CompanyDate(name=" yash", email="abc@gmail.com")

except ValidationError as e:
    print(e.errors()[0]["msg"])

print("<*>"*20)

# forget above return v

class CompanyDate(BaseModel):
    name: str
    email: str

    @field_validator("name")
    @classmethod
    def clean_name(cls, v: str) -> str:
        v = v.strip().title()

        if not v:
            raise ValueError("Name can not be empty")

        #return v    # not return the value to get none data

c = CompanyDate(name=" om", email="abc@company.com")
print(c)

print("-><-"*10)

"""
mode = "before"
mode = "after"
mode = "wrap"

"""

print(">-)"*15)


from typing import Any
from pydantic import BaseModel, field_validator


class Item(BaseModel):
    price: float

    @field_validator("price", mode="before")
    @classmethod
    def format_price(cls, v: Any) -> Any:

        if isinstance(v, str):
            v = v.replace("$", "").replace(",", "").strip()

        return v


p = Item(price="$1,455.50")

print(p)
print(p.price)
print(type(p.price))

#mode = "wrap"

class safestudent(BaseModel):
    age: int

    @field_validator("age", mode="wrap")
    @classmethod
    def safe_age(cls,v: Any, handler) -> int:
        print("  1. BEFORE handler:", repr(v))
        try:
            result = handler(v)
        except ValidationError:
            print("  -> Handler failed! Using fallback 18.")
            return 18
        print(" 2. AFTER handler:",result)
        return result

s = safestudent(age=21)
print(s)

s1 = safestudent(age='unknown')
print(s1)  
