from ninja import Schema
from typing import Optional
from pydantic import Field, validator


class CourseSchema(Schema):
    title: str = Field(..., min_length=3, max_length=100)
    description: str = Field(..., min_length=10)

    @validator("title")
    def title_must_not_be_empty(cls, v):
        if "test" in v.lower():
            raise ValueError('Title must not contain the word "test"')
        return v


class CourseCreateSchema(Schema):
    title: str = Field(..., min_length=3, max_length=100)
    description: str = Field(..., min_length=10)

    @validator("title")
    def title_must_not_be_empty(cls, v):
        if not v.strip():
            raise ValueError("Title must not be empty")
        return v


class LessonSchema(Schema):
    course_id: int = Field(...)
    title: str = Field(..., min_length=3, max_length=100)

    @validator("title")
    def title_must_not_be_empty(cls, v):
        if not v.strip():
            raise ValueError("Title must not be empty")
        return v


class LessonCreateSchema(Schema):
    course_id: int = Field(...)
    title: str = Field(..., min_length=3, max_length=100)

    @validator("title")
    def title_must_not_be_empty(cls, v):
        if not v.strip():
            raise ValueError("Title must not be empty")
        return v


class AssignmentSchema(Schema):
    lesson_id: int = Field(...)
    title: str = Field(..., min_length=3, max_length=100)
    instructions: str = Field(..., min_length=10)

    @validator("title")
    def title_must_not_be_empty(cls, v):
        if not v.strip():
            raise ValueError("Title must not be empty")
        return v


class AssignmentCreateSchema(Schema):
    lesson_id: int = Field(...)
    title: str = Field(..., min_length=3, max_length=100)
    instructions: str = Field(..., min_length=10)

    @validator("title")
    def title_must_not_be_empty(cls, v):
        if not v.strip():
            raise ValueError("Title must not be empty")
        return v


class SubmissionSchema(Schema):
    id: int = Field(...)
    assignment_id: int = Field(...)
    student_name: str = Field(..., min_length=3, max_length=100)
    answer: str = Field(..., min_length=10)

    @validator("student_name")
    def student_name_must_not_be_empty(cls, v):
        if not v.strip():
            raise ValueError("Student name must not be empty")
        return v

    def answer_must_not_be_empty(cls, v):
        if not v.strip():
            raise ValueError("Answer must not be empty")
        return v


class SubmissionCreateSchema(Schema):
    assignment_id: int = Field(...)
    student_name: str = Field(..., min_length=3, max_length=100)
    answer: str = Field(..., min_length=10)

    @validator("student_name")
    def student_name_must_not_be_empty(cls, v):
        if not v.strip():
            raise ValueError("Student name must not be empty")
        return v

    def answer_must_not_be_empty(cls, v):
        if not v.strip():
            raise ValueError("Answer must not be empty")
        return v
