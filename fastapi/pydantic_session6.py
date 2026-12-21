from pydantic import BaseModel,Field,ValidationError
from uuid import UUID, uuid4
from datetime import datetime,UTC
# give example for ur side for give example
class BaseRecord(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    status: str = "active"

class Dataset(BaseRecord):
    name: str
    rows: int
    status: str = "ready" 

class TrainedModel(BaseRecord):
    model_name: str
    accurancy: float

ds = Dataset(name = "trainingdata.csv", rows =500000)
tm = TrainedModel(model_name="gpt", accurancy= 0.90)

print(ds)
print(tm)

print("><"*30)

from typing import TypeVar,Generic

T = TypeVar("T")

class SimpleStudent(BaseModel):
    name: str
    gpa: float

class Response(BaseModel, Generic[T]):
    success: bool
    message: str
    data: T

r_stud = Response[SimpleStudent](

    success=True,
    message = "Test message",
    data = {"name": "Ram" , "gpa": 3.8}

)

print(f"Name: {r_stud.data.name}")
print(r_stud)
print("-"*30)

#invalid 
try:
    Response[SimpleStudent](
        success=True,
        message="Test message",
        data={"name":"yash", "gpa": "anc"}
    )
except ValidationError as e:
    print(e.error_count())
    for err in  e.errors():
        print(f"Location: {err['loc']} | message: {err['msg']}")

class product(BaseModel):
    p_name: str
    price: int

p_resp = Response[product](
    success= True,
    message = "badlflks",
    data = {"p_name":"laptop","price":212}
)    

print(p_resp)

print("*"*60)

class BatchResult(BaseModel, Generic[T]):
    total: int
    items: list[T]

class predict(BaseModel):
    label:str
    score: float

batch = BatchResult[predict](
    total = 2,
    items=[
        {"label":"junk","score": 0.90},
        {"label":"spam","score":0.93}
    ]
)

print(batch)
print(batch.items[0].label)
print("*"*60)

InputT = TypeVar("InputT")
OutputT = TypeVar("OutputT")

class EvalRecord(BaseModel, Generic[InputT, OutputT]):
    input_data: InputT
    output_data: OutputT

class prompt(BaseModel):
    text: str

class Answer(BaseModel):
    response: str
    confidence: float

ev = EvalRecord[prompt, Answer](
    input_data = {"text": "Hi"},
    output_data = {"response": "Hello!...", "confidence":0.99}

)

print(ev)
print("-$-"*20 )

class AgentTask(BaseModel):
    title: str
    completed: bool = False
    subtask: list["AgentTask"] = Field(default_factory=list)

AgentTask.model_rebuild()

pl = AgentTask(
    title = "Build Resume",
    subtask=[
        {"title": "Extract information","completed": True},
        {"title": "eduction score","subtask": [
            {"title":"school"},
            {"title": "certificates"}
        ]}
    ]
)

print(pl)
print(pl.title)

print("-@-"*20)
# Mutual recursion
class Author(BaseModel):
    name: str
    books: list["Book"] = Field(default_factory=list)

class Book(BaseModel):
    title: str
    Co_authors: list["Author"] = Field(default_factory = list)

Author.model_rebuild()
Book.model_rebuild()

author = Author(
    name = "yash",
    books = [{"title":"AI","co_authors":[{"name":"sham"}]}]
)

print(author)