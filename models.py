from typing import TypeVar, Generic

T = TypeVar("T")

class BaseModel:
    def __init__(self, id: int, name: str):
        self.id = id
        self.name = name

class Student(BaseModel):
    def __init__(self, id: int, name: str, grade: str ,age:int):
        super().__init__(id, name)
        self.grade = grade
        self.age = age

class Teacher(BaseModel):
    def __init__(self, id: int, name: str, subject: str):
        super().__init__(id, name)
        self.subject = subject

class Course(BaseModel):
    def __init__(self, id: int, name: str, teacher_id: int):
        super().__init__(id, name)
        self.teacher_id = teacher_id
