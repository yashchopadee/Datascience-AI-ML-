from datetime import date
from uuid import UUID
from pydantic import BaseModel

class Student(BaseModel):
    name: str
    id: UUID
    dob: date
    gpa: float


raw_dict = {
   "id": "c699cc01-7e47-488a-af05-6b0ed7b74337",
   "name": "Ram",
   "dob": "2000-10-12",
    "gpa": "3.8"

}

s1 = Student.model_validate(raw_dict)
print(s1)
print(type(s1))
print(">-<"*20)
# input as json

raw_json = '{"id":"c699cc01-7e47-488a-af05-6b0ed7b74337","name":"Ram","dob":"2000-10-12","gpa": "3.8"}'
s2 = Student.model_validate_json(raw_json)
print(s2)
print(type(s2))

print("<_>"*20)

#Exoprtion data from LLM

py_dict = s1.model_dump()
print(py_dict)
print(type(s1))
print(type(py_dict))
print(py_dict["dob"])
print(type(py_dict["dob"]))

print(">_>"*20)

json_safe_dict = s1.model_dump(mode="json")
print(json_safe_dict)
print(type(json_safe_dict["dob"]))

print("<+>"*20)

json_text = s1.model_dump_json()
print(json_text)


json_text = s1.model_dump_json(indent=2)
print(json_text)

print("<=>"*20)

# Filtering Exports
class userprofile(BaseModel):
    username: str
    email: str
    role: str = "student"
    bio: str | None = None
    phone: str | None = None


u = userprofile(
    username = "yash",
    email = "yash@gmail.com",
    bio ="xyz",
  
)

print(u)
print("-"*20)

print(u.model_dump())
print("-"*20)
print(u.model_dump(include={"username","role"}))
print("-"*20)
print(u.model_dump(exclude={"email"}))
print("-"*20)
print(u.model_dump(exclude_none=True))
print("-"*20)
print(u.model_dump(exclude_defaults=True))
print("-"*20)
print(u.model_dump(exclude_unset= True))

print(">_<"*20)

# Reading Json file
from datetime import date
from  pydantic import BaseModel,TypeAdapter
from uuid import UUID
from pathlib import Path

class StudentRecord(BaseModel):
    id: UUID
    name: str
    date_of_birth: date
    gpa: float
    course: str
    department : str
    fees_paid: bool


# Reading data file
r_json = Path(r"C:\github\practice\fastapi\data\students.json").read_text()
print(r_json)

stud_adapter = TypeAdapter(list[StudentRecord])
Student = stud_adapter.validate_json(r_json)

print(Student)
print("<_>"*20)# u can use for loop and run above data
for s in Student:
    print(f"name: {s.name}, course: {s.course}")



print("<_>"*20)

# Nested model
from pydantic import BaseModel

class address(BaseModel):
    city: str
    pincode: str
class student(BaseModel):
    name:str
    Address: address

s6 = student (name="yash",Address={"city":"pune","pincode":"411111"})
print(s6)
print("<?>"*20)
print(s6.Address.city)

print(s6.model_dump())
print(s6.model_dump(exclude={"address":{"pincode"}}))

print("-"*20)

class orderitems(BaseModel):
    name: str
    price: float
    internal_cost: float

class Order(BaseModel):
    customer: str
    items:list[orderitems]

o = Order(
    customer="yash",
    items = [
        {"name":"book","price":500,
         "internal_cost":200},
         {"name":"pen","price":100,
          "internal_cost":50}
    ]
)

print(o)
print("-"*10)
print(o.model_dump())
print("-"*10)
print(o.model_dump(exclude={"items":{"__all__":{"internal_cost"}}}))
print("-"*10)