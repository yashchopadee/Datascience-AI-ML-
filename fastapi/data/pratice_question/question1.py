
print("_"*60)
#Q1 Raw Student record cleaner


raw_records = [
    {"name": "  ram patil  ", "score": 82},
    {"name": "SHYAM JOSHI ", "score": 45},
    {"name": "  geeta rao", "score": 91},
    {"name": "arjun ", "score": 59},
]


#Using a list comprehension (or dictionary comprehension inside a list comprehension), build passed_students containing only students with score >= 60, where each "name" is stripped of extra whitespace and converted to Title Case ("Ram Patil"). -->

passed_students = [
    {"name": r["name"].strip().title(), "score": r["score"]}
    for r in raw_records
    if r["score"] >= 60
]

print(passed_students)

#Write a function average_score(records: list[dict])  float that returns the average score of a list of records, and safely handles an empty list [] using try / except ZeroDivisionError (returning 0.0). -->

def average_score(records: list[dict]) -> float:
    try:
        return sum(r["score"] for r in records) / len(records)
    except ZeroDivisionError:
        return 0.0



print(average_score(passed_students))
print(average_score([]))



#Print passed_students, average_score(passed_students), and average_score([]). -->

print("Passed Students:", passed_students)
print("Average Score of Passed Students:", average_score(passed_students))
print("Average Score of Empty List:", average_score([]))
print("<<-"*20)

# Q2. OOP Bank Account with Guardrails (Easy — 7 Points)
# Build a plain Python class BankAccount (no Pydantic yet):

# Requirements:

# __init__(self, owner: str, balance: float = 0.0) stores owner and balance. Raise ValueError if the initial balance < 0.
# deposit(self, amount: float) -> float: adds amount to balance and returns the new balance. Raise ValueError if amount <= 0.
# withdraw(self, amount: float) -> float: subtracts amount from balance and returns the new balance. Raise ValueError if amount <= 0 or if amount > self.balance ("Insufficient funds").
# __str__(self) -> str: returns a clean readable summary like "BankAccount(owner='Ram', balance=1500.00)".
# Verification Checks:

# Create an account for "Ram" with 1000.0, deposit 500.0, withdraw 300.0, and print the account.
# Prove via try / except ValueError that withdrawing 5000.0 and depositing -100.0 both raise ValueError.
class InsufficientBalanceError(Exception):
    pass

class BankAccount:
    def __init__(self, owner: str, balance: float = 0.0):
        self.own = owner
        if balance <= 0:
            raise ValueError("Initial balance can't be 0")
        else:
            self.bal = balance

    def deposite(self, amount: float):
        if amount <= 0:
            raise ValueError('Amount must be graeter than 0')
        else:
            self.bal += amount
            return self.bal

    def withdraw(self, amount: float):
        if amount <= 0:
            raise ValueError('Amount must be graeter than 0')
        elif amount > self.bal:
            raise InsufficientBalanceError('Insufficient Balance')
        else:
            self.bal -= amount
            return self.bal

    def __str__(self) -> str:
        return f'BankAccount(owner={self.own}, balance={self.bal})'

# Verification Checks:
# Create an account for "Ram" with 1000.0, deposit 500.0, withdraw 300.0, and print the account.
# Prove via try / except ValueError that withdrawing 5000.0 and depositing -100.0 both raise ValueError.

try: 
    b = BankAccount(owner='Ram', balance=1000.0)
    print(b.deposite(amount=500.0))
    print(b.withdraw(amount=300.0))
    print(b.__str__())
    print(str(b))
    #print(b.withdraw(amount=5000.0))
    #print(b.deposite(amount=-100.0))

except ValueError as e:
    print(e)
except InsufficientBalanceError as e:
    print(e)

print('<<<'*20)


# Q3. OOP Inheritance & Polymorphism (BaseProcessor) (Medium — 7 Points)
# You are building a lightweight text preprocessing pipeline in pure Python OOP:

# Requirements:

# Create a parent class BaseProcessor:
# __init__(self, name: str) stores self.name.
# process(self, text: str) raises NotImplementedError("Subclasses must implement process()").
# Create child class TextCleaner(BaseProcessor) that overrides process(self, text: str) -> str to strip leading/trailing spaces and convert the text to lowercase.
# Create child class WordCounter(BaseProcessor) that overrides process(self, text: str) -> int to return the number of words in the cleaned text.
# Put instances of both subclasses into a processors list, loop over them on "   Hello AI Engineers   ", and print f"{p.name} -> {p.process(sample)}".

class BaseProcessor:
    def __init__(self, name: str):
        self.name = name

    def process(self, text: str):
        raise NotImplementedError('Subclasses must implement process()')

class TextCleaner(BaseProcessor):
    def process(self, text: str) -> str:
        return text.strip().lower()

class WordCounter(BaseProcessor):
    def process(self, text: str) -> int:
        l = text.split()
        return int(len(l))


try: 
    processorlist = [ TextCleaner('Cleaner'), WordCounter('Counter')]
    sample = "   Hello AI Engineers   "

    for p in processorlist:
        print(f'{p.name} --> {p.process(sample)}')
except NotImplemented as e:
    print(e)


print('<< <<'*20)






# Q4. Type-Annotated Functions, Literal, & StrEnum (Easy — 8 Points)
# Write clean Python type hints (no Pydantic yet) for the following:
# Requirements:
# Define a StrEnum named LogLevel with INFO = "info", WARNING = "warning", ERROR = "error".

from enum import StrEnum
from typing import Literal
class LogLevel(StrEnum):
    INFO = "info"
    WARNING = "warning"
    ERROR = "error"

print(LogLevel.INFO)
print(LogLevel.ERROR == "error")
# Write a function format_metric(name: ..., value: ..., unit: ... = None) -> str:
# name is a str
# value can be an int or float
# unit is optional (str | None = None)
# Returns "accuracy = 0.94" (when unit is None) or "latency = 120 ms" (when unit="ms").
def format_metric(name: str, value: int | float, unit: str | None = None) -> str:
    if unit is None:
        return f"{name} = {value}"
    return f"{name} = {value} {unit}"

print(format_metric("accuracy (when unit s none)", 0.94))

# Write a function log_alert(message: str, priority: Literal["low", "medium", "high"], level: LogLevel = LogLevel.INFO) -> str that returns a formatted alert string.
def log_alert(
    message: str,
    priority: Literal["low", "medium", "high"],
    level: LogLevel = LogLevel.INFO,
    )-> str:
        return f"[{level.upper()}] ({priority}) {message}"



# Write a function count_labels(labels: list[str]) -> dict[str, int] that returns a frequency dictionary of each label.

def count_labels(labels: list[str]) -> dict[str, int]:
    counts: dict[str, int] = {}
    for label in labels:
        counts[label] = counts.get(label, 0) + 1
    return counts


print(count_labels(["apple", "mango", "apple", "apple", "mango", "apple"]))

print(count_labels([]))

# Runtime Proof: Demonstrate in 2 lines why plain Python type hints are passive (e.g., passing "not_a_number" or "critical" still executes without raising a runtime TypeError).


print(format_metric("accuracy", "not_a_number"))       
print(log_alert("Disk full", "critical", LogLevel.ERROR)) 
print("<->"*30)
# Q5. Product Model, Lax Coercion, & Multi-Error Inspection (Easy — 8 Points — Step 1)
# Create a Pydantic BaseModel named Product with fields:

# product_id: int
# name: str
# price: float
# in_stock: bool
# Tasks:

# Valid Coerced Path: Validate {"product_id": "50", "name": "Mechanical Keyboard","price": "199.99", "in_stock": "yes"}, 
# print the model, and print type(...) for all 4 attributes to prove coercion happened.
# Broken Input Path (All-at-Once Errors): Inside try / except ValidationError as e:, 
# test an invalid payload with at least 3 simultaneous errors 
# (for example: product_id=12.7 [lossy float],name=101 [int passed to str in v2], and missing price).Print e.error_count() 
# and loop over e.errors() printing err["loc"], err["type"], and err["msg"].

from pydantic import BaseModel,ValidationError
class product(BaseModel):
    product_id : int
    name : str
    price : float
    in_stock : bool

data = {"product_id": "50", "name": "Mechanical Keyboard","price": "199.99", "in_stock": "yes"}
p = product.model_validate(data) 
print(p)
print(type(p.product_id))
print(type(p.name))
print(type(p.price))
print(type(p.in_stock))

bad_data = {
    "product_id": 12.7,   
    "name": 101
}

try:
    product.model_validate(bad_data)
except ValidationError as e:
    print("Error count:", e.error_count())
    for err in e.errors():
        print(err["loc"], err["type"], "->", err["msg"])

# Q6. Required vs. Nullable vs. Optional, default_factory, & model_fields_set (Medium — 9 Points — Step 2)
# Create an ML experiment tracking model ExperimentLog(BaseModel) with exact field rules:

# run_id: auto-generated fresh UUID for every instance (Field(default_factory=...))
# created_at: auto-generated fresh UTC datetime for every instance (Field(default_factory=...))
# experiment_name: required, non-nullable str
# parent_run_id: required key, nullable (str | None)
# learning_rate: optional, non-nullable float defaulting to 0.001
# notes: optional, nullable str | None = None
# tags: fresh empty list[str] by default (Field(default_factory=list))
# Tasks:

# Create two separate instances:
# log1 = ExperimentLog(experiment_name="baseline_v1", parent_run_id=None)
# log2 = ExperimentLog(experiment_name="tuned_v2", parent_run_id="run-001", notes="Best run")
# Assert/prove log1.run_id != log2.run_id and log1.tags is not log2.tags.
# Print log1.model_fields_set and log2.model_fields_set — notice which fields appear and which defaults do not.
# Test inside try / except ValidationError: omitting parent_run_id completely fails, and passing learning_rate=None fails.
from pydantic import BaseModel,ValidationError,Field
from uuid import UUID,uuid4
from datetime import datetime,UTC

class ExperimentLog(BaseModel):
    run_id: UUID = Field(default_factory = uuid4)
    created_at: datetime = Field(default_factory = lambda: datetime.now(UTC))
    experiment_name: str
    parent_run_id: str | None
    learning_rate: float = 0.001 
    notes : str | None = None
    tags : list[str] = Field(default_factory=list)


log1 = ExperimentLog(experiment_name="baseline_v1", parent_run_id=None)
log2 = ExperimentLog(experiment_name="tuned_v2", parent_run_id="run-001", notes="Best run")
print("_"*30)
print(log1.run_id != log2.run_id)
print(log1.tags is not log2.tags)
print("-"*30)
print("log1:",log1.model_fields_set)
print("log2:",log2.model_fields_set)
print("-"*40)
try: 
    ExperimentLog(experiment_name="baseline_v1")
except ValidationError as e:
    print("Error count:", e.error_count())
    for err in e.errors():
        print(err["loc"], err["type"], "->", err["msg"])

print("_"*40)

try:
    ExperimentLog(experiment_name="tuned_v2", parent_run_id="run-001",learning_rate =  None)
except ValidationError as e:
    print("Error count:", e.error_count())
    for err in e.errors():
        print(err["loc"], err["type"], "->", err["msg"])

print("_>>"*25)
"""Q7. Numeric Constraints, Boundaries, & Blocking NaN/inf (Medium — 9 Points — Step 3)
Create MLTrainingConfig(BaseModel) with:

epochs: int strictly >= 1 and <= 500
batch_size: int strictly > 0, <= 256, and a multiple of 8 (default 32)
learning_rate: float strictly > 0.0 and < 1.0, blocking NaN and inf (allow_inf_nan=False)
dropout: float >= 0.0 and <= 0.5, blocking NaN and inf (default 0.1)
Tasks:

Verify boundary case epochs=1, learning_rate=0.001, dropout=0.0 passes.
Inside separate try / except ValidationError blocks (or a loop over bad cases), verify all 4 invalid inputs fail:
epochs=0
batch_size=15 (not a multiple of 8)
learning_rate=float("nan")
dropout=float("inf")"""

class MLTrainingConfig(BaseModel):
    epochs: int =Field(ge=1,le=500)
    batch_size: int = Field(gt= 0 ,le = 256 , multiple_of= 8, default=32)
    learning_rate: float = Field(gt= 0.0 , lt= 1.0,allow_inf_nan=False)
    dropout: float = Field (ge = 0.0 , le= 0.5 ,allow_inf_nan=False, default= 0.1)

d = MLTrainingConfig(epochs = 1,learning_rate=0.001,dropout=0.0)
print(d)
print(">_>"*20)

#invalid case1 : epoche = 0
try: 
    MLTrainingConfig(epochs = 0,learning_rate=0.001)
except ValidationError as e:
    print("Error count:", e.error_count())
    for err in e.errors():
        print(err["loc"], err["type"], "->", err["msg"])

print(">_>"*20)
#invalid case2: batch =15
try: 
    MLTrainingConfig(epochs =1 ,learning_rate=0.001,batch_size=15)
except ValidationError as e:
    print("Error count:", e.error_count())
    for err in e.errors():
        print(err["loc"], err["type"], "->", err["msg"])
print(">_>"*20)

#invalid case3: learning_rate = Nan
try: 
    MLTrainingConfig(epochs = 1,learning_rate=float("nan"))
except ValidationError as e:
    print("Error count:", e.error_count())
    for err in e.errors():
        print(err["loc"], err["type"], "->", err["msg"])

print(">_>"*20)
#invalid case4: dropout=inf
try: 
    MLTrainingConfig(epochs = 1,learning_rate=0.001,dropout=float("inf"))
except ValidationError as e:
    print("Error count:", e.error_count())
    for err in e.errors():
        print(err["loc"], err["type"], "->", err["msg"])

print(">_>"*20)

"""Q8. Reusable Annotated Types, StringConstraints, & List Element Bounds (Industry-Ready — 10 Points — Step 3)
You are building a grading & embedding submission validator.

Tasks:

Define 3 reusable Annotated custom types:
CleanName: stripped non-empty string with min_length=2 using StringConstraints.
CourseCode: stripped, auto-uppercased string matching 2–4 letters, a hyphen, and 3 digits (e.g., " ai-101 " → "AI-101"). (Remember the StringConstraints execution order when writing your pattern!)
Probability: float between 0.0 and 1.0 inclusive, with allow_inf_nan=False.
Create EvalSubmission(BaseModel) using those custom types:
student_name: CleanName
course_code: CourseCode
scores: list[Probability] = Field(min_length=1, max_length=5)
embedding: list[float] = Field(min_length=3, max_length=3, repr=False)
Valid Check: Create a submission with student_name="  ram patil  ", course_code="  ml-204 ", scores=[0.85, 0.92], embedding=[0.1, -0.4, 0.7]. Print the object and verify course_code == "ML-204" and embedding is hidden from print().
Negative Checks: Test via try / except ValidationError that:
student_name="   " (whitespace-only) is rejected.
scores=[0.8, 1.25] (element inside list > 1.0) is rejected, and print err["loc"] to show the exact failing list index."""

from typing import Annotated
from pydantic import BaseModel,ValidationError,StringConstraints,PastDate

CleanName = Annotated[str, StringConstraints(strip_whitespace= True , min_length=2)]
CourseCode = Annotated[str, StringConstraints(strip_whitespace=True,to_upper=True, pattern=r"^[aA-Za-z]{2,5}-\d{3}$")]
Probability =  Annotated[float,Field(gt=0.0,lt=1.0,allow_inf_nan=False)]

class EvalSubmission(BaseModel):
    student_name: CleanName
    course_code: CourseCode
    scores: list[Probability]= Field(min_length=1, max_length=5)
    embedding: list[float] = Field(min_length=3, max_length=3, repr=False)

e = EvalSubmission(
    student_name="  yash chopade  ",
    course_code="  ml-204 ",
    scores=[0.85, 0.92],
     embedding=[0.1, -0.4, 0.7]
    )
print(e)

print("><"*30)
# Negative check 1: whitespace-only name
try:
    EvalSubmission(
        student_name="   ",
        course_code="ml-204",
        scores=[0.5],
        embedding=[0.1, 0.2, 0.3],
    )
except ValidationError as e:
    print("Error count:", e.error_count())
    for err in e.errors():
        print(err["loc"], err["type"], "->", err["msg"])   

print(">1<"*20)
# Negative check 2 : elemaent out of range

try:
    EvalSubmission(
        student_name="yash chopade",
        course_code="ml-204",
        scores=[0.8, 1.25],
        embedding=[0.1, 0.2, 0.3],
    )
except ValidationError as e:
    print("Error count:", e.error_count())
    for err in e.errors():
        print(err["loc"], err["type"], "->", err["msg"]) 


print("--"*20)
"""Q9. Controlled Vocabularies, Dates & Timezones (Medium — 9 Points — Step 4)
Create StudentEnrollment(BaseModel) with:

enrollment_id: UUID
student_name: str
dob: PastDate
department: Department — a StrEnum with CS = "Computer Science", AI = "Artificial Intelligence", DS = "Data Science"
study_mode: Literal["online", "offline", "hybrid"]
enrolled_at: AwareDatetime
Tasks:

Validate a valid record using raw JSON-style strings:
enrollment_id="d15782d9-3d8f-4624-a88b-c8e836569df8"
dob="2001-08-15"
department="Artificial Intelligence"
study_mode="hybrid"
enrolled_at="2026-12-05T10:30:00+05:30"
Print type(enrollment_id), type(dob), and check department == "Artificial Intelligence".
Inside try / except ValidationError, verify that all 3 fail together: future dob="2099-01-01", invalid study_mode="weekend",
and naive enrolled_at="2026-12-05T10:30:00" (missing timezone)."""
from typing import Annotated
from pydantic import BaseModel,ValidationError,StringConstraints,PastDate,AwareDatetime
from enum import StrEnum
from typing import Literal
from uuid import UUID

class Department(StrEnum):
    CS = "Computer Science",
    AI = "Artificial Intelligence",
    DS = "Data Science"

class StudentEnrollment(BaseModel):
    enrollment_id: UUID
    student_name: str
    dob: PastDate
    department: Department
    study_mode: Literal["online", "offline", "hybrid"]
    enrolled_at: AwareDatetime


# raw = '''{
#     "enrollment_id":"d15782d9-3d8f-4624-a88b-c8e836569df8",
#     "student_name":"Yash",  
#     "dob": "2001-08-15",
#     "department": "Artificial Intelligence",
#     "study_mode": "hybrid",
#     "enrolled_at": "2026-12-05T10:30:00+05:30",
# }'''
raw_json='''{
    "enrollment_id":"d15782d9-3d8f-4624-a88b-c8e836569df8",
    "student_name":"sham",
    "dob":"2001-08-15",
    "department":"Artificial Intelligence",
    "study_mode":"hybrid",
    "enrolled_at":"2026-12-05T10:30:00+05:30"}'''

record = StudentEnrollment.model_validate_json(raw_json)

print(record)


print(type(record.enrollment_id))
print("-"*40)

print(type(record.dob)) 
print("-"*40)            
print(record.department) 
print("-"*40)           
print(record.enrolled_at.tzinfo) 
print(">1<"*40)  
try:
    StudentEnrollment(
        enrollment_id="d15782d9-3d8f-4624-a88b-c8e836569df8",
        student_name="Yash",
        dob="2099-01-01",                   
        department="Artificial Intelligence",
        study_mode="weekend",               
        enrolled_at="2026-12-05T10:30:00", 
    )  
except ValidationError as e:
    print("Error count:", e.error_count())
    for err in e.errors():
        print(err["loc"], err["type"], "->", err["msg"]) 
print(">10<"*15)
"""Q10. SecretStr, HttpUrl, ByteSize, & Json[T] (Medium — 9 Points — Step 4)
Create AIProviderConfig(BaseModel) with:

endpoint: HttpUrl
api_key: SecretStr
max_memory: ByteSize
model_params: Json[dict[str, float]]
Tasks:

Instantiate AIProviderConfig with:
endpoint="https://api.example.com/v1/generate"
api_key="sk-prod-very-secret-9876"
max_memory="8GB"
model_params='{"temperature": 0.2, "top_p": 0.95}'
Print the config object and confirm api_key is masked (**********).
Print cfg.api_key.get_secret_value(), str(cfg.endpoint), cfg.max_memory.human_readable(), 
and type(cfg.model_params) (dict).
Inside try / except ValidationError, verify invalid endpoint="not-a-url" and 
invalid JSON string model_params="{bad json}" are rejected."""

from typing import Annotated
from pydantic import BaseModel,ValidationError,StringConstraints,PastDate,AwareDatetime,HttpUrl,SecretStr,ByteSize,json,Json
from enum import StrEnum
from typing import Literal
from uuid import UUID

class AIProviderConfig(BaseModel):
    endpoint: HttpUrl
    api_key: SecretStr
    max_memory: ByteSize
    model_params: Json[dict[str, float]]

a = AIProviderConfig(endpoint="https://api.example.com/v1/generate",
                     api_key="sk-prod-very-secret-9876",
                     max_memory="8GB",
                     model_params='{"temperature": 0.2, "top_p": 0.95}')
print(a)
print("-"*30)
print(a.api_key.get_secret_value())
print("-"*30)
print(a.endpoint)
print("-"*30)
print(a.max_memory.human_readable())
print("-"*30)
print(type(a.model_params))
print("-"*60)

#invalid case
try:
    AIProviderConfig(endpoint="not-a-url",
    api_key="sk-prod-very-secret-9876",
    max_memory="8GB",
    model_params={"bad model"})
except ValidationError as e:
    print("Error count:", e.error_count())
    for err in e.errors():
        print(err["loc"], err["type"], "->", err["msg"]) 

print(">11<"*30)

# Q11. Serialization, Enum vs. StrEnum in model_dump(), & Export Filters (Industry-Ready — 9 Points — Step 5)
# A teammate asks why json.dumps(model.model_dump()) crashes on one Enum model but succeeds on another. 
# Build a model to prove and control all export behaviors:

# Tasks:

# Define:
# Plain class PlanEnum(Enum): FREE = "free"; PRO = "pro"
# class RoleStrEnum(StrEnum): STUDENT = "student"; MENTOR = "mentor"
# class UserAccount(BaseModel) with id: UUID, name: str, plan: PlanEnum, 
# role: RoleStrEnum, bio: str | None = None, country: str = "India".
# Instantiate u = UserAccount(id="d15782d9-3d8f-4624-a88b-c8e836569df8", name="Ram", plan="pro", role="mentor", bio=None).
# Prove & Print:
# What u.model_dump() produces (notice plan and role remain Enum instances).
# That json.dumps(u.model_dump()) fails with TypeError (catch it in try / except TypeError), 
# whereas json.dumps(u.model_dump(mode="json")) succeeds.
# What u.model_dump_json(indent=2) produces.
# The difference between u.model_dump(exclude_none=True) and u.model_dump(exclude_unset=True)
#  (notice what happens to bio vs. country!).
# Also create a second tiny model PlainEnumUser(BaseModel) with model_config = ConfigDict(use_enum_values=True)
# and plan: PlanEnum to show model_dump() emitting "pro" directly as a str.

print(">11<"*30)

import json
from enum import Enum, StrEnum
from uuid import UUID

from pydantic import BaseModel, ConfigDict,TypeAdapter


class PlanEnum(Enum):
    FREE = "free"
    PRO = "pro"


class RoleStrEnum(StrEnum):
    STUDENT = "student"
    MENTOR = "mentor"


class UserAccount(BaseModel):
    id: UUID
    name: str
    plan: PlanEnum
    role: RoleStrEnum
    bio: str | None = None
    country: str = "India"


u = UserAccount(
    id="d15782d9-3d8f-4624-a88b-c8e836569df8",
    name="Ram",
    plan="pro",
    role="mentor",
    bio=None,
)

# 1. model_dump()
d = u.model_dump()
print(d)
print(type(d["plan"]), type(d["role"]))
print("#" * 70)

# 2. json.dumps on python-mode dump fails
try:
    json.dumps(d)
except TypeError as e:
    print("TypeError:", e)   


# mode="json" converts everything to JSON- types
print(json.dumps(u.model_dump(mode="json")))
print("@" * 70)

# 3. model_dump_json
print(u.model_dump_json(indent=2))
print("%" * 70)


# 4. exclude_none vs exclude_unset
print(u.model_dump(exclude_none=True))
print(u.model_dump(exclude_unset=True))
print("*" * 70)


# 5. use_enum_values
class PlainEnumUser(BaseModel):
    model_config = ConfigDict(use_enum_values=True)
    plan: PlanEnum


p = PlainEnumUser(plan="pro")
print(p.model_dump())               
print(type(p.model_dump()["plan"])) 



"""Q12. TypeAdapter on Raw JSON Arrays & In-Memory Python Lists (Industry-Ready — 9 Points — Step 5)
You are given this raw JSON array string representing 3 student records:"""

raw_students_json = """
[
    {
        "id": "d15782d9-3d8f-4624-a88b-c8e836569df8",
        "name": "Eric Travis",
        "date_of_birth": "1995-05-25",
        "GPA": "3.0",
        "course": "Computer Science",
        "fees_paid": false
    },
    {
        "id": "4c7b4c43-c863-4855-abc0-3657c078ce23",
        "name": "Mark Smith",
        "date_of_birth": "1996-02-10",
        "GPA": "2.5",
        "course": null,
        "fees_paid": true
    },
    {
        "id": "5cd9ad59-fcf1-462c-8863-282a9fb693e4",
        "name": "Marissa Barker",
        "date_of_birth": "1996-10-01",
        "GPA": "3.5",
        "course": "Biology",
        "fees_paid": false
    }
]
"""
"""Tasks:

1.Create a StudentRecord(BaseModel) matching all 6 fields (id: UUID, name: str, date_of_birth: date, GPA: float with ge=0.0, le=4.0, 
course: str | None = None, fees_paid: bool).
2.Create adapter = TypeAdapter(list[StudentRecord]) once, and parse raw_students_json using adapter.validate_json(raw_students_json).
3.Verify len(students) == 3 and print each student's name and GPA.
4.Export "Mark Smith" (whose course is None) using model_dump(mode="json", exclude_none=True) and verify "course" is removed from the dictionary.
5.Export the entire students list back into a formatted JSON string using adapter.dump_json(students, indent=2).decode().
6.In-Memory Python List Check: Pass a Python list[dict] (not a JSON string!) with 1 valid student and 1 invalid student (GPA=4.8) to adapter.validate_python(...) inside try / except ValidationError as e: and print the exact failing err["loc"] index."""
#1 create class
print(">12<"*20)
