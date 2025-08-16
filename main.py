from models import Student, Teacher, Course
from repository import Repository

# Create repositories for each entity
student_repo = Repository[Student]()
teacher_repo = Repository[Teacher]()
course_repo = Repository[Course]()

# Add some dummy data
teacher_repo.add(Teacher(1, "Mr. Smith", "Math"))
student_repo.add(Student(1, "Alice", "Grade 5" ,24))
course_repo.add(Course(1, "Algebra", teacher_id=1))
