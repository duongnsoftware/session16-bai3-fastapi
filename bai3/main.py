from fastapi import FastAPI, status
from schemas import EnrollmentCreate, EnrollmentOut, StudentCoursesOut
from datetime import datetime
app = FastAPI()
@app.post(
    "/enrollments", 
    response_model=EnrollmentOut, 
    status_code=status.HTTP_201_CREATED,
    summary="Đăng ký khóa học cho sinh viên"
)
def create_enrollment(payload: EnrollmentCreate):
    return {
        "id": 5,
        "student_id": payload.student_id, 
        "course_id": payload.course_id,    
        "enrolled_at": datetime.now()      
    }
@app.get(
    "/students/{student_id}/courses", 
    response_model=StudentCoursesOut, 
    status_code=status.HTTP_200_OK,
    summary="Xem các khóa học của một sinh viên"
)
def get_student_courses(student_id: int):
    return {
        "student_id": student_id,
        "full_name": "Nguyễn Văn An",
        "courses": [
            {
                "id": 2,
                "name": "FastAPI Basic"
            }
        ]
    }