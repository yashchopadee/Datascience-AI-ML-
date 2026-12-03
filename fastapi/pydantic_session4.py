# Literal
from typing import Literal
from pydantic import BaseModel, ValidationError

class Student(BaseModel):
    name:str
    mode: Literal["online","offline"]

s1 = Student(name = "Ram", mode = "online")
print(s1)

try:
    Student(name="Ram",mode="xyz")
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'], " --> ",err['msg'])


print("><"*40)

from enum import StrEnum
from pydantic import BaseModel,ValidationError

class FeeStatus(StrEnum):
    PENDING = "pending"
    PAID ="paid"
    FAILED = "failed"

class StudentBWT(BaseModel):
    name: str
    status: FeeStatus

f1 = StudentBWT(name="Ram" , status = FeeStatus.PAID)
print(f1)

f2 = StudentBWT(name = "Ram" , status = "pending")
print(f2)

try:
    StudentBWT(name="Ram",status = "xyz")
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'], " --> ",err['msg'])


print("<>"*30)

#UUID Validation

from pydantic import BaseModel, ValidationError
from uuid import UUID

class User(BaseModel):
    id: UUID
    name: str

u = User(id="c699cc01-7e47-488a-af05-6b0ed7b74337" , name = "yash")
print(u)


#Invalid scenario
try:
    User(name="Ram",id= "xyz")
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'], " --> ",err['msg'])


#Date validation
print(">-<"*30)
from pydantic import BaseModel, ValidationError,PastDate
from datetime import date

class person(BaseModel):
    name: str
    dob: PastDate # futureDate

p = person(name="om", dob="2000-10-20")
print(p)

#Invalid scenario
try:
    person(name="yash",dob = "2100-10-20")# it should be past date
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'], " --> ",err['msg'])


print(">,<"*30)
#AwareDatetime validation

from pydantic import BaseModel, ValidationError ,AwareDatetime

class LoginEvent(BaseModel):
    user: str
    login_time: AwareDatetime

#valid
l = LoginEvent(user="Ram", login_time="2026-11-12T18:00:00+05:30")
print("-"*10,l)

l = LoginEvent(user="Ram", login_time="2026-11-12T18:00:00Z")
print("-"*10,l)

#Invalid scenario
try:
    l = LoginEvent(user="Ram", login_time="2026-11-12T18:00:00")
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'], " --> ",err['msg'])
print(">-<"*30)
#  secretstr
from pydantic import BaseModel , ValidationError,SecretStr

class AppLogin(BaseModel):
    username: str
    password: SecretStr

login = AppLogin(username="bwtuser", password="e_K")
print(login)

print(login.password.get_secret_value())
print("><"*30)
#valid
#HttpUrl
from pydantic import BaseModel, ValidationError , HttpUrl

class website(BaseModel):
    name: str
    url: HttpUrl
w = website(name="google", url="https://www.google.com")

print(w)

#invalid scenario
try:
    website(name="google", url="trgbesrgesr")

except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'], " --> ",err['msg'])


#invalid scenario
try:
    website(name="google", url="google.com")

except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'], " --> ",err['msg'])

print("-<"*30)


# emailstr
from pydantic import BaseModel, ValidationError , EmailStr
class Contact(BaseModel):
    name: str
    email: EmailStr

w = Contact(name="yash", email="yash@gmail.com")
print(w)

# Invalid scenario

try:
    Contact(name="Ram", email="@yashgmail.com")
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'], " --> ",err['msg'])

print("-<"*30)


#EmailStr
from pydantic import BaseModel,ValidationError , EmailStr

class Contact(BaseModel):
    name:str
    email: EmailStr

w = Contact(name="yash" , email="yash@gmail.com")
print(w)

#Invalid scenario
try:
    Contact(name="yash",email="@r.com")
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc']," --> ", err['msg'])
print("-><-"*20)


# EmailStr
from pydantic import BaseModel,ValidationError,FilePath
class DataLoader(BaseModel):
    file:FilePath
l = DataLoader(file=r"C:\github\practice\fastapi\pydantic_session4.py")
print(l)

#try yourself invaild scenario
print("-"*50)

# #ByteSize
from pydantic import BaseModel, ValidationError,ByteSize

class ServerConfig(BaseModel):
    yash: ByteSize

s = ServerConfig(yash="5GB")
print(s)
print(s.yash.human_readable())

print(">.<"*30)

#Json

from pydantic import BaseModel, Json, ValidationError

class Config(BaseModel):
    setting: Json[dict[str, int]]  

val = '{"age":10 , "class":12}'

c = Config(setting=val) 
print(c)
print(" <<< "*30)

