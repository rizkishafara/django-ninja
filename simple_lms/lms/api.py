from ninja import Router
from ninja.errors import HttpError
from .models import Course, Lesson, Assignment, Submission
from .schemas import *

router = Router()


# Course Endpoints
@router.get("/courses", response=list[CourseSchema])
def list_courses(request):
    return Course.objects.all()


@router.post("/courses", response=CourseSchema)
def create_course(request, payload: CourseCreateSchema):
    try:
        course = Course.objects.create(**payload.dict())
        return course
    except Exception as e:
        raise HttpError(400, f"Error creating course: {str(e)}")


@router.get("/courses/{course_id}", response=CourseSchema)
def get_course(request, course_id: int):
    try:
        course = Course.objects.get(id=course_id)
        return course
    except Course.DoesNotExist:
        raise HttpError(404, "Course not found")


@router.put("/courses/{course_id}", response=CourseSchema)
def update_course(request, course_id: int, payload: CourseCreateSchema):
    try:
        course = Course.objects.get(id=course_id)
        for attr, value in payload.dict().items():
            setattr(course, attr, value)
        course.save()
        return course
    except Course.DoesNotExist:
        raise HttpError(404, "Course not found")


@router.delete("/courses/{course_id}")
def delete_course(request, course_id: int):
    try:
        course = Course.objects.get(id=course_id)
        course.delete()
        return {"success": True}
    except Course.DoesNotExist:
        raise HttpError(404, "Course not found")


# Lesson Endpoints
@router.get("/lessons", response=list[LessonSchema])
def list_lessons(request):
    return Lesson.objects.all()


@router.post("/lessons", response=LessonSchema)
def create_lesson(request, payload: LessonCreateSchema):
    try:
        lesson = Lesson.objects.create(**payload.dict())
        return lesson
    except Exception as e:
        raise HttpError(400, f"Error creating lesson: {str(e)}")


@router.get("/lessons/{lesson_id}", response=LessonSchema)
def get_lesson(request, lesson_id: int):
    try:
        lesson = Lesson.objects.get(id=lesson_id)
        return lesson
    except Lesson.DoesNotExist:
        raise HttpError(404, "Lesson not found")


@router.put("/lessons/{lesson_id}", response=LessonSchema)
def update_lesson(request, lesson_id: int, payload: LessonCreateSchema):
    try:
        lesson = Lesson.objects.get(id=lesson_id)
        for attr, value in payload.dict().items():
            setattr(lesson, attr, value)
        lesson.save()
        return lesson
    except Lesson.DoesNotExist:
        raise HttpError(404, "Lesson not found")


@router.delete("/lessons/{lesson_id}")
def delete_lesson(request, lesson_id: int):
    try:
        lesson = Lesson.objects.get(id=lesson_id)
        lesson.delete()
        return {"success": True}
    except Lesson.DoesNotExist:
        raise HttpError(404, "Lesson not found")


# Assignment Endpoints
@router.get("/assignments", response=list[AssignmentSchema])
def list_assignments(request):
    return Assignment.objects.all()


@router.post("/assignments", response=AssignmentSchema)
def create_assignment(request, payload: AssignmentCreateSchema):
    try:
        assignment = Assignment.objects.create(**payload.dict())
        return assignment
    except Exception as e:
        raise HttpError(400, f"Error creating assignment: {str(e)}")


@router.get("/assignments/{assignment_id}", response=AssignmentSchema)
def get_assignment(request, assignment_id: int):
    try:
        assignment = Assignment.objects.get(id=assignment_id)
        return assignment
    except Assignment.DoesNotExist:
        raise HttpError(404, "Assignment not found")


@router.put("/assignments/{assignment_id}", response=AssignmentSchema)
def update_assignment(request, assignment_id: int, payload: AssignmentCreateSchema):
    try:
        assignment = Assignment.objects.get(id=assignment_id)
        for attr, value in payload.dict().items():
            setattr(assignment, attr, value)
        assignment.save()
        return assignment
    except Assignment.DoesNotExist:
        raise HttpError(404, "Assignment not found")


@router.delete("/assignments/{assignment_id}")
def delete_assignment(request, assignment_id: int):
    try:
        assignment = Assignment.objects.get(id=assignment_id)
        assignment.delete()
        return {"success": True}
    except Assignment.DoesNotExist:
        raise HttpError(404, "Assignment not found")


# Submission Endpoints
@router.get("/submissions", response=list[SubmissionSchema])
def list_submissions(request):
    return Submission.objects.all()


@router.post("/submissions", response=SubmissionSchema)
def create_submission(request, payload: SubmissionCreateSchema):
    try:
        submission = Submission.objects.create(**payload.dict())
        return submission
    except Exception as e:
        raise HttpError(400, f"Error creating submission: {str(e)}")


@router.get("/submissions/{submission_id}", response=SubmissionSchema)
def get_submission(request, submission_id: int):
    try:
        submission = Submission.objects.get(id=submission_id)
        return submission
    except Submission.DoesNotExist:
        raise HttpError(404, "Submission not found")


@router.put("/submissions/{submission_id}", response=SubmissionSchema)
def update_submission(request, submission_id: int, payload: SubmissionCreateSchema):
    try:
        submission = Submission.objects.get(id=submission_id)
        for attr, value in payload.dict().items():
            setattr(submission, attr, value)
        submission.save()
        return submission
    except Submission.DoesNotExist:
        raise HttpError(404, "Submission not found")


@router.delete("/submissions/{submission_id}")
def delete_submission(request, submission_id: int):
    try:
        submission = Submission.objects.get(id=submission_id)
        submission.delete()
        return {"success": True}
    except Submission.DoesNotExist:
        raise HttpError(404, "Submission not found")
