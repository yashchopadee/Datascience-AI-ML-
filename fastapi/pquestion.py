"""
PYDANTIC PRACTICE WORKSHEET
30 hands-on questions: Basic, Medium, Hard, and Company Scenarios

Based on the topics in your Pydantic practice:
- BaseModel and type validation
- Strict and lax validation
- Required, nullable, and optional fields
- Defaults, default_factory, and validate_default
- Field constraints and Decimal
- Annotated, StringConstraints, and regular expressions
- List constraints and PositiveInt
- ValidationError and errors()
- repr, frozen, and exclude

HOW TO USE THIS FILE
1. Open this file in VS Code.
2. Read one question at a time.
3. Write your solution below each TODO.
4. Run the file after completing each question.
5. Test both valid and invalid inputs.
6. Do not look for solutions immediately. First try independently.

Install Pydantic if needed:
    python -m pip install "pydantic>=2"

Note:
- This worksheet uses Pydantic v2.
- Questions are intentionally provided without complete solutions.
- For questions asking you to catch ValidationError, print error_count()
  and loop through errors() to display loc, type, and msg.
"""

from decimal import Decimal
from datetime import datetime, UTC
from uuid import UUID, uuid4
from typing import Annotated

from pydantic import (
    BaseModel,
    Field,
    ValidationError,
    ConfigDict,
    PositiveInt,
    StringConstraints,
)


# ============================================================
# BASIC LEVEL — QUESTIONS 1 TO 10
# ============================================================

# Q1. Student Registration
# Create a Student model with:
#   name: str
#   age: int
#   marks: float
# Create one valid student object and print it.
# Then try passing age as "21" and observe whether Pydantic converts it.
# TODO: Write your code below.
print("-"*50)
class student(BaseModel):
    name:str
    age: int
    marks: float
s1= student(name="yash",age=23,marks=81.90)
s2= student(name="yash",age="23",marks=81.90)# the age value is converte into str to int by laxmode
print(s1)
print(s2)
# Q2. Strict Integer Validation
# Create a model named StrictEmployee.
# Add age: int using Field(strict=True).
# Test these inputs separately:
#   age=25
#   age="25"
# Catch and print ValidationError for the invalid input.
# TODO: Write your code below.
print("-"*40)
class StrictEmploye(BaseModel):
    age: int =  Field(strict = True)
s1 = StrictEmploye(age = 23)
print(s1)

try:
    StrictEmploye(age = "25")
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'] ,"-->",err['msg'])

# Q3. Model-Wide Strict Mode
# Create a model named StrictProduct using ConfigDict(strict=True).
# Fields:
#   product_id: int
#   price: float
#   name: str
# Test one input with correct Python types and another with strings
# for product_id and price. Observe the validation results.
# TODO: Write your code below.

print("-"*50)
class StrictProcuct(BaseModel,strict=True):
    product_id: int
    price: float
    name: str

d1 = StrictProcuct(product_id = 111, price = 12, name="yash")
print(d1)


print("-"*50)
class StrictProcuct(BaseModel):
    model_config =  ConfigDict(strict = True)
    product_id: int
    price: float
    name: str

d1 = StrictProcuct(product_id = 111, price = 12, name= "sanket")
print(d1)

print("-"*50)
# Q4. Required Fields
# Create a Course model with:
#   course_id: int
#   course_name: str
# Try creating an object with only course_id.
# Catch ValidationError and print the number of errors and their details.
# TODO: Write your code below.
print("-"*50)
class Course(BaseModel):
    Course_id: int
    Course_name: str
d2 = Course(Course_id = 121,Course_name = "yash")
print(d2)
try:
    Course(Course_id = 121)
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'] ,"-->",err['msg'])



# Q5. Nullable but Required
# Create a UserProfile model with:
#   user_id: int
#   middle_name: str | None
# Test:
#   a) middle_name is not supplied
#   b) middle_name=None
#   c) middle_name="Kumar"
# Explain in comments which cases are valid.
# TODO: Write your code below.
print("-"*50)
class UserProfile(BaseModel):
    user_id:int
    middle_name: str | None
try:
     UserProfile(user_id = 121)
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'] ,"-->",err['msg'])
f2 = UserProfile(user_id = 122,middle_name = None)
f3 = UserProfile(user_id = 123, middle_name = "kumar")

print(f2)
print(f3)



# Q6. Optional and Non-Nullable
# Create an Employee model with:
#   employee_id: int
#   department: str = "IT"
# Test creating an object without department and with department=None.
# Observe the difference.
# TODO: Write your code below.
class Employee(BaseModel):
    employee_id: int
    department: str = "IT"
s1 = Employee(employee_id = 11)
print(s1)
try:
    Employee(employee_id = 12,department= None)
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'],"-->",err['msg'])
    



# Q7. Optional and Nullable
# Create a Customer model with:
#   customer_id: int
#   phone_number: str | None = None
# Test the model when phone_number is:
#   a) not supplied
#   b) None
#   c) "9876543210"
# TODO: Write your code below.
class Customer(BaseModel):
    customer_id: int
    phone_number: str | None = None

e1 = Customer(customer_id = 1)
print(e1)
e2 = Customer(customer_id = 2, phone_number = None)
print(e2)
e3 = Customer(customer_id = 3, phone_number = "4563217895")
print(e3)

print("-"*40)
# Q8. Field Description and Required Input
# Create an APIRequest model with:
#   request_text: str, with a Field description
#   user_id: int, explicitly required using Field(...)
#   note: str | None, defaulting to None and with a description
# Create a valid object and print it.
# TODO: Write your code below.
class APIRequest(BaseModel):
    request_text: str = Field(description = "user text value")#required
    user_id: int = Field(...,description = "Caller user id")# (..,)mandatory and required
    note: str | None = Field(description = "note from user")# optional

f1 = APIRequest(request_text = "aaa", user_id = 121,note = None)
print(f1)
print("-"*40)
# Q9. Default Factory for Lists
# Create a ShoppingCart model with:
#   user_id: int
#   items: list[str] using Field(default_factory=list)
# Create two carts without supplying items.
# Add an item to the first cart and prove that the second cart stays empty.
# TODO: Write your code below.
class shoppingcart(BaseModel):
    user_id: int
    items: list[str] = Field(default_factory = list)

c1 = shoppingcart(user_id = 11)
c1.items.append("milk")
print(c1)
c2 = shoppingcart(user_id = 14)
print(c2)
print(">10<"*30)
# Q10. Validation Errors
# Create a Product model with:
#   product_id: int
#   name: str
#   price: float
# Pass invalid values for at least two fields.
# Catch ValidationError and print:
#   e.error_count()
#   each error's loc, type, and msg
# TODO: Write your code below.
class product(BaseModel):
    product_id: int
    name: str
    price: float

try:
    product(product_id = 12, name = "yash")
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
            print(err['loc'],"-->",err['msg'])

# ============================================================
# MEDIUM LEVEL — QUESTIONS 11 TO 20
# ============================================================

# Q11. Numeric Field Constraints
# Create a TrainingConfig model with:
#   experiment_id: int, greater than 0 and at most 5000
#   batch_size: int, greater than 0 and a multiple of 8
#   learning_rate: float, greater than 0 and at most 1
# Test one valid and at least three invalid combinations.
# TODO: Write your code below.
class TrainingConfig(BaseModel):
    experiment_id: int =Field(gt = 0, most=5000)
    batch_size: int = Field(gt = 0, multiple= 8)
    learning_rate: float = Field(gt= 0 ,lt= 1)

d1 =TrainingConfig(experiment_id =600, batch_size = 7, learning_rate = 0.44 )
print(d1) 

print(">11<"*30)

# Q12. Decimal Budget Validation
# Create a ProjectBudget model with:
#   budget: Decimal
# The budget must be greater than 0, have at most 9 total digits,
# and at most 2 decimal places.
# Test values such as Decimal("12500.50"), Decimal("-10.00"),
# and Decimal("12345678.999").
# TODO: Write your code below.
class ProjectBudget(BaseModel):
    budget: Decimal = Field(gt = 0, max_digits = 9, decimal_places=2)

s = ProjectBudget(budget = 12500.52)
print(s)
#d = ProjectBudget(budget = -10.00) # error founded
#print(d)
#g= ProjectBudget(budget = 12345678.999)
#print(g) # error founded


print("> 13 <"*25)

# Q13. Clean Text Using StringConstraints
# Create an Annotated string type named CleanName.
# Requirements:
#   - Remove whitespace from the beginning and end.
#   - Minimum length: 2
#   - Maximum length: 30
#   - Convert text to uppercase.
# Use it in an Employee model and test "  sanket  " and " A ".
# TODO: Write your code below.
from typing import Annotated

CleanName = Annotated[str, StringConstraints(strip_whitespace=True, min_length=2, max_length=30, to_upper=True)]
class Employee(BaseModel):
    name: CleanName

d = Employee(name="  sanket  ")
print(d)

try:
    Employee(name = "  A  ")
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
            print(err['loc'],"-->",err['msg'])


# Q14. Roll Number Using Regular Expression
# Create an Annotated string type for a roll number
# Requirements:
#   - 2 to 5 English letters
#   - A hyphen
#   - Exactly 3 digits
#   - Ignore surrounding whitespace by stripping it
# Use pattern: ^[A-Za-z]{2,5}-\d{3}$
# Test: "ab-123", "ABCDE-999", "A-12", and "abcdef-123".
# TODO: Write your code below.


# Q15. List Length and Item Validation
# Create a Prediction model with:
#   request_id: PositiveInt
#   probabilities: list of floats
# Every probability must be between 0 and 1 inclusive.
# The list must contain at least 2 and at most 10 values.
# Use Annotated and Field for item validation.
# Test valid and invalid lists.
# TODO: Write your code below.


# Q16. Hide a Field from Object Representation
# Create an APIConfig model with:
#   app_name: str
#   secret_key: str, using Field(repr=False)
# Create an object and print:
#   the object
#   the secret_key attribute
#   model_dump()
# Write a comment explaining what repr=False changes and what it does not.
# TODO: Write your code below.


# Q17. Exclude a Field from Serialization
# Create a LoginResponse model with:
#   username: str
#   access_token: str = Field(exclude=True)
#   email: str
# Print the object, access_token, model_dump(), and model_dump_json().
# Explain in a comment why exclude=True is not the same as repr=False.
# TODO: Write your code below.


# Q18. Frozen Field
# Create an Account model with:
#   account_id: int using Field(frozen=True)
#   balance: float
# Create an object, then try to change account_id.
# Catch and display the resulting exception.
# Also try changing balance and observe the difference.
# TODO: Write your code below.


# Q19. Validate Default Values
# Create a Server model with:
#   port: int = Field(default="8000", validate_default=True)
#   server_name: str = "localhost"
# Create an object without passing port and inspect its type.
# Then change the default port to an invalid value and observe the error.
# TODO: Write your code below.


# Q20. Error Analysis with Multiple Constraints
# Create a Registration model with:
#   username: string, stripped, uppercase, length 3 to 15
#   age: int, between 18 and 60 inclusive
#   email: str
#   password: str, minimum length 8
# Test an input that breaks at least three rules.
# Print the total error count and each error's field, type, and message.
# TODO: Write your code below.


# ============================================================
# HARD LEVEL — QUESTIONS 21 TO 25
# ============================================================

# Q21. Combined ML Training Configuration
# Create an MLTraining model with:
#   model_name: str, stripped and minimum length 3
#   version: int, greater than 0, default 1
#   learning_rate: float, greater than 0 and at most 1,
#                  and infinity/NaN must not be accepted
#   batch_size: int, positive and a multiple of 8
#   budget: Decimal, positive, max_digits=8, decimal_places=2
# Test one valid input and at least four invalid inputs.
# TODO: Write your code below.


# Q22. Dynamic Default Based on Earlier Fields
# Create a ModelMetadata model with:
#   model_name: str
#   version: int = 1
#   full_name: str generated using default_factory and the validated
#              earlier fields, in the format "model_name:version"
# Create objects with default and custom versions.
# TODO: Write your code below.


# Q23. Fresh UUID and Timestamp for Every Object
# Create a Job model with:
#   job_id: UUID generated using Field(default_factory=uuid4)
#   created_at: datetime generated using a lambda with datetime.now(UTC)
#   job_name: str
# Create two objects and verify that their UUIDs and timestamps differ.
# TODO: Write your code below.


# Q24. Nested List Validation and Hidden Internal Data
# Create an Experiment model with:
#   experiment_id: PositiveInt
#   scores: list of floats, each between 0 and 1
#   internal_vectors: list of floats, hidden from repr using repr=False
#   private_notes: str, excluded from model_dump using exclude=True
# Require scores to contain 2 to 8 values.
# Test valid and invalid data. Print the object and model_dump().
# TODO: Write your code below.


# Q25. Full Validation Challenge
# Create an EmployeeRecord model with:
#   employee_id: positive integer
#   name: stripped, title/uppercase text, 2 to 40 characters
#   email: string with a reasonable email-like pattern
#   experience: float, from 0 to 40 inclusive
#   salary: Decimal, greater than 0, max_digits=9, decimal_places=2
#   department: str with default "GENERAL"
#   api_secret: str excluded from serialization
#   record_id: UUID generated with default_factory
# Test:
#   a) valid employee data
#   b) invalid employee data
#   c) model_dump() output
#   d) whether two records receive different UUIDs
# TODO: Write your code below.


# ============================================================
# COMPANY / REAL-WORLD SCENARIOS — QUESTIONS 26 TO 30
# These are the final five questions. Treat them like small tasks
# assigned by a software development team.
# ============================================================

# Q26. Company HR — Employee Onboarding API
# Scenario:
# Your company is building an employee onboarding API. The API receives
# employee details from a web form.
#
# Create an EmployeeOnboarding model with:
#   employee_id: PositiveInt
#   full_name: stripped string, 3 to 50 characters
#   email: string validated with a suitable email-like pattern
#   age: int, 18 to 60 inclusive
#   department: one of the strings "IT", "HR", "FINANCE", "SALES"
#   joining_salary: Decimal, greater than 0, max_digits=9, decimal_places=2
#   temporary_password: excluded from serialization
#   created_at: current UTC datetime generated separately for each object
#
# Requirements:
#   1. Test a valid employee.
#   2. Test invalid age, salary, and email.
#   3. Print validation errors clearly.
#   4. Show model_dump() and confirm the temporary password is absent.
# TODO: Write your code below.


# Q27. E-commerce Company — Product Inventory API
# Scenario:
# An online shopping company needs to validate products before saving them.
#
# Create an InventoryProduct model with:
#   product_id: PositiveInt
#   product_name: stripped string, 3 to 60 characters
#   price: Decimal, greater than 0, max_digits=10, decimal_places=2
#   discount_percent: float from 0 to 80 inclusive
#   stock_quantity: int, greater than or equal to 0
#   tags: list[str], default_factory=list, maximum 8 tags
#   supplier_api_key: excluded from serialized output
#
# Requirements:
#   1. Create two products without tags and prove their lists are independent.
#   2. Test a product with invalid price, discount, and stock.
#   3. Print the product and its model_dump().
# TODO: Write your code below.


# Q28. FinTech Company — Payment Request Validation
# Scenario:
# A payment service must validate payment requests before processing them.
#
# Create a PaymentRequest model with:
#   transaction_id: UUID generated using default_factory=uuid4
#   customer_id: PositiveInt
#   amount: Decimal, greater than 0, max_digits=10, decimal_places=2
#   currency: exactly 3 uppercase letters
#   payment_method: "CARD", "UPI", or "NETBANKING"
#   idempotency_key: stripped string, length 10 to 50
#   card_secret: excluded from serialization
#   created_at: current UTC datetime generated per object
#
# Requirements:
#   1. Test valid CARD and UPI requests.
#   2. Test invalid amount, currency, and payment method.
#   3. Catch ValidationError and print all error details.
#   4. Verify card_secret does not appear in model_dump().
# TODO: Write your code below.


# Q29. AI/ML Company — Model Training Job API
# Scenario:
# An ML platform accepts training jobs from data scientists.
#
# Create a TrainingJob model with:
#   job_id: UUID generated using default_factory
#   experiment_name: stripped string, 3 to 50 characters
#   parent_run_id: str | None (required key; None is allowed)
#   learning_rate: float, greater than 0 and at most 1,
#                  allow_inf_nan=False, default 0.001
#   batch_size: positive integer and multiple of 8
#   epochs: int, from 1 to 500
#   budget: Decimal, greater than 0, max_digits=9, decimal_places=2
#   metrics: dict[str, float] using default_factory=dict
#   access_token: excluded from serialization
#   created_at: current UTC datetime generated per object
#
# Requirements:
#   1. Create two jobs and verify different job IDs.
#   2. Test parent_run_id=None and a string run ID.
#   3. Test invalid learning rate, batch size, epochs, and budget.
#   4. Add metrics to one job and confirm the other job's dictionary
#      is not affected.
#   5. Print model_dump() and confirm access_token is absent.
# TODO: Write your code below.


# Q30. SaaS Company — User Registration and API Profile
# Scenario:
# Your company is developing a SaaS application. A registration endpoint
# receives user details and creates a public API response.
#
# Create two models:
#
# A. UserRegistration:
#   user_id: PositiveInt
#   username: stripped, uppercase string, 3 to 20 characters
#   email: string validated with a suitable email-like pattern
#   age: int, at least 18
#   password: str, minimum 10 characters, excluded from serialization
#   phone_number: str | None = None
#   account_type: "FREE", "PRO", or "ENTERPRISE"
#   created_at: current UTC datetime generated per object
#   is_active: bool = True
#
# B. PublicUserResponse:
#   user_id: int
#   username: str
#   email: str
#   account_type: str
#   is_active: bool
#   created_at: datetime
#
# Requirements:
#   1. Validate a correct registration request.
#   2. Test missing required fields and invalid values.
#   3. Test phone_number both when omitted and when None is supplied.
#   4. Ensure password is not included in serialized registration output.
#   5. Build a PublicUserResponse using only safe public data from the
#      validated registration object.
#   6. Print the public response as a dictionary and JSON.
#   7. Explain in comments why an API should return a dedicated public
#      response model instead of exposing internal fields.
# TODO: Write your code below.


# ============================================================
# END OF WORKSHEET
# ============================================================
#
# SELF-CHECK AFTER COMPLETING ALL 30 QUESTIONS
#
# [ ] I can create a BaseModel and validate Python data types.
# [ ] I understand strict mode and normal/lax coercion.
# [ ] I understand required vs nullable vs optional fields.
# [ ] I can use default values and default_factory correctly.
# [ ] I can validate default values with validate_default=True.
# [ ] I can use gt, ge, lt, le, multiple_of, max_digits,
#     decimal_places, and allow_inf_nan.
# [ ] I can use Annotated and StringConstraints.
# [ ] I can write and understand simple regular expressions.
# [ ] I can validate list length and each list item.
# [ ] I understand repr=False, frozen=True, and exclude=True.
# [ ] I can catch ValidationError and inspect errors().
# [ ] I can build a model for a realistic API request and response.
#
# Recommended practice:
# For every question, test at least one valid input and one invalid
# input. For company scenarios, test missing fields, None values,
# boundary values, and serialization output.
