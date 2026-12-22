from pydantic import BaseModel ,field_validator,ValidationError,Field, ValidationInfo,model_validator,SecretStr,model_serializer,SerializationInfo
from typing import Any
from datetime import datetime,date
from typing import Self
from typing import Annotated
from pydantic import BaseModel, BeforeValidator, AfterValidator,WrapSerializer,WrapValidator,field_serializer,PlainSerializer,PlainValidator
# ValidationInfo

class pricevalidate(BaseModel):
    min_price: float = Field(ge=0)
    max_price: float

    @field_validator("max_price")
    @classmethod
    def check_max_price(cls, v: float, info: ValidationInfo) -> float:
        if "min_price" in info.data and v < info.data["min_price"]:
            raise ValueError(f"{info.field_name} cannot be less than min_price..!")
        return v

print(pricevalidate(min_price="100", max_price="150"))

try:
    pricevalidate(min_price="100",max_price="50")
except ValidationError as e:
    print(e.errors()[0]['msg'])
print("><"*20)
# ModelValidator

class VacationDates(BaseModel):
    start: date
    end: date
    @model_validator(mode="after")
    def check_dates(self) -> Self:
        if self.end < self.start:
            raise ValueError("end date should be less than start date")
        return self
print(VacationDates(start="2026-12-25",end="2026-12-31"))

try: 
    VacationDates(start="2026-12-25",end="2026-12-01")
except ValidationError as e:
    print(e.errors()[0]['msg'])

print(">->"*15)

# @model_validator(mode="before")

class LLMJob(BaseModel):
    prompt: str

    @model_validator(mode="before")
    @classmethod
    def map_values(cls,data:Any) ->Any:
        if isinstance(data, dict) and "question" in data and "prompt" not in data:
            return {**data, "prompt":data["question"]}
        return data

print(LLMJob(question = "Explain fastAPI"))
print("<<-"*15)
# resuable Functional validator
# BeforeValidator and Aftervalidator

def parse_currency(v: Any) -> Any:
    return v.replace("$","").replace(",","").strip() if isinstance(v,str) else v

RupeeValidator = Annotated[
    float,
    BeforeValidator(parse_currency),
    AfterValidator(lambda x: round(x,2))
]
class invoice(BaseModel):
    total: RupeeValidator
    item: str

print(invoice(total="$1,234.503", item="laptop"))
print("-^-"*15)

def parse_flex_date(v: Any, handler) -> date:
    try:
        return handler(v)                                   # 1. Try standard ISO first!
    except ValidationError:
        if isinstance(v, str):
            return datetime.strptime(v.strip(), "%d/%m/%Y").date() # 2. Backup DD/MM/YYYY!
        raise

FlexibleDate = Annotated[date, WrapValidator(parse_flex_date)]

class studentExam(BaseModel):
    name: str
    exam_date: FlexibleDate

print(studentExam(name="Ram", exam_date="2026-12-20"))    #ISO works!
print(studentExam(name="yash", exam_date="20/12/2026"))  #Indian format ALSO works!
print("><"*15)
# Seralizer
# @field_serializer

class ExamScore(BaseModel):
    student: str
    mark: float

    @field_serializer("mark", when_used="json")
    def valid_json(self, v: float) -> float:
        return round(v,2)

es = ExamScore(student="yash", mark = "85.1212212")
print(es.model_dump())
print(es.model_dump(mode="json"))
print(es.model_dump_json())
print("</>"*15)

# plainSerializer

fromattedDoller = Annotated[
    RupeeValidator,
    PlainSerializer(lambda v: f"${v:.2f}", when_used="json")
  
]

class Bill(BaseModel):
    amount: fromattedDoller

b = Bill(amount="$1,234.1234")

print(b.model_dump())
print(b.model_dump(mode="json"))

print("*"*30)

class SafeProviderConfig(BaseModel):
    provider: str
    api_key: SecretStr
    fallback: str | None = None

    @model_serializer(mode="wrap")
    def uppercase_in_json(self, handler, info: SerializationInfo) ->dict:
        data = handler(self)
        if info.mode == "json" and "provider" in data:
            data["provider"] = data["provider"].upper()
        return data

cfg = SafeProviderConfig(provider="openai",api_key="sk-secret")
print("python mode:" , cfg.model_dump(exclude={"api_key"},exclude_none=True))
print("JSON mode: ", cfg.model_dump(mode="json", exclude={"api_key"}, exclude_none=True))

print(">-<"*15)


class ProblemProviderConfig(BaseModel):
    provider: str
    api_key: SecretStr
    fallback: str | None = None

    @model_serializer
    def custom_func(self) -> dict:
        return{"provider": self.provider,"api_key": self.api_key.get_secret_value(),"fallback":self.fallback}

ppc = ProblemProviderConfig(
    provider="GPT",
    api_key = "asdlfjaslkdfjlks"
    )
print(ppc.model_dump(exclude ={"api_key"}, exclude_none=True))
print(">+<"*20)
# Assignment


"""
1. Create `UserSignup(username, password, confirm_password)` using `@field_validator` (password length `>= 8` and contains a digit) and `@model_validator(mode='after')` (matching passwords).
2. Build a reusable `CleanTagList = Annotated[list[str], BeforeValidator(...)]` that splits a comma-separated string into lowercase, stripped, deduplicated tags.
3. Create `PredictionLog(label: str, confidence: float | None = None)` with `@field_serializer('confidence', when_used='json-unless-none')` rounding to 3 decimals.
"""

#1. Create `UserSignup(username, password, confirm_password)` using `@field_validator` (password length `>= 8` and contains a digit) and `@model_validator(mode='after')` (matching passwords).

from pydantic import BaseModel, field_validator, model_validator

class UserSignup(BaseModel):
    username: str
    password: str
    confirm_password: str

    @field_validator('password')
    @classmethod
    def validate_password(cls, v):
        if len(v) < 8:
            raise ValueError("Password must be at least 8 characters")

        if not any(char.isdigit() for char in v):
            raise ValueError("Password must contain a digit")

        return v

    @model_validator(mode='after')
    def match_passwords(self):
        if self.password != self.confirm_password:
            raise ValueError("Passwords do not match")

        return self


user = UserSignup(
    username="Yash",
    password="Yash@123",
    confirm_password="Yash@123"
)

print(user)
print("><"*30)
#2. Build a reusable `CleanTagList = Annotated[list[str], BeforeValidator(...)]` that splits a comma-separated string into lowercase, stripped, deduplicated tags.


from typing import Annotated
from pydantic import BaseModel, BeforeValidator

def clean_tags(v):
    if isinstance(v, str):
        tags = v.split(",")

        tags = [tag.strip().lower() for tag in tags]

        return list(dict.fromkeys(tags))

    return v


CleanTagList = Annotated[
    list[str],
    BeforeValidator(clean_tags)
]


class Product(BaseModel):
    tags: CleanTagList


p = Product(tags=" Python, AI, python, ML, AI ")

print(p)
print(">>"*20)
#3. Create `PredictionLog(label: str, confidence: float | None = None)` with `@field_serializer('confidence', when_used='json-unless-none')` rounding to 3 decimals.
from pydantic import BaseModel, field_serializer

class PredictionLog(BaseModel):
    label: str
    confidence: float | None = None

    @field_serializer(
        'confidence',
        when_used='json-unless-none'
    )
    def round_confidence(self, v):
        return round(v, 3)


p = PredictionLog(
    label="Positive",
    confidence=0.987654
)

print(p.model_dump())
print(p.model_dump(mode='json'))
print(p.model_dump_json())

print(">->"*20)