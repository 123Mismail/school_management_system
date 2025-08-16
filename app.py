import streamlit as st
from main import student_repo, teacher_repo, course_repo, Student, Teacher, Course
import time
st.title("🎓 School Management System")

menu = st.sidebar.selectbox("Menu", ["Students", "Teachers", "Courses"])

# -----------------------------
# Student Section
# -----------------------------
if menu == "Students":
    st.header("👩‍🎓 Student Management")

    action = st.radio("Action", ["Add", "View All", "Search", "Update", "Delete"] , horizontal=True)

    if action == "Add":
        sid = st.number_input("ID", step=1, key="sid", value=st.session_state.get("sid", 0))
        name = st.text_input("Name", key="name", value=st.session_state.get("name", ""))
        age = st.number_input("Age", step=1, key="age", value=st.session_state.get("age", 0))
        grade = st.text_input("Grade", key="grade", value=st.session_state.get("grade", ""))

    if st.button("Add Student"):
        student_repo.add(Student(sid, name, grade, age))
        st.success("Student added!")
        time.sleep(1)

        # clear by popping/removing keys (safe way)
        for k in ["sid", "name", "age", "grade"]:
            st.session_state.pop(k, None)

        st.rerun() 
            
            

    elif action == "View All":
        students = student_repo.get_all()
        if students:
            st.table([vars(s) for s in students])
        else:
            st.info("No students found.")

    elif action == "Search":
        sid = st.number_input("Enter Student ID", step=1)
        if st.button("Search"):
            student = student_repo.get_by_id(sid)
            if student:
                st.table(vars(student))
            else:
                st.error("Student not found.")

    elif action == "Update":
        sid = st.number_input("Enter Student ID", step=1)
        name = st.text_input("New Name")
        age = st.number_input("New Age", step=1)
        grade = st.text_input("New Grade")
        if st.button("Update Student"):
            updated = student_repo.update(sid, Student(sid, name, age, grade))
            if updated:
                st.success("Student updated!")
            else:
                st.error("Student not found.")

    elif action == "Delete":
        sid = st.number_input("Enter Student ID to Delete", step=1)
        if st.button("Delete Student"):
            deleted = student_repo.delete(sid)
             
            if deleted:
                st.success("Student deleted!")
            else:
                st.error("Student not found.")


# -----------------------------
# Teacher Section
# -----------------------------
if menu == "Teachers":
    st.header("👨‍🏫 Teacher Management")

    action = st.radio("Action", ["Add", "View All", "Search", "Update", "Delete"] ,horizontal=True)

    if action == "Add":
        tid = st.number_input("ID", step=1 ,key="tid", value=st.session_state.get("tid", 0))
        name = st.text_input("Name" , key="name", value=st.session_state.get("name", 0))
         
        subject = st.text_input("Subject" ,key="subject", value=st.session_state.get("subject", 0))
        if st.button("Add Teacher"):
            teacher_repo.add(Teacher(tid, name, subject))
            st.success("Teacher added!")
            time.sleep(1)
            for k in ["tid", "name", "subject"]:
                st.session_state.pop(k, None)

            st.rerun()

    elif action == "View All":
        teachers = teacher_repo.get_all()
        if teachers:
            st.table([vars(t) for t in teachers])
        else:
            st.info("No teachers found.")

    elif action == "Search":
        tid = st.number_input("Enter Teacher ID", step=1)
        if st.button("Search"):
            teacher = teacher_repo.get_by_id(tid)
            if teacher:
                st.table(vars(teacher))
            else:
                st.error("Teacher not found.")

    elif action == "Update":
        tid = st.number_input("Enter Teacher ID", step=1)
        name = st.text_input("New Name")
        
        subject = st.text_input("New Subject")
        if st.button("Update Teacher"):
            updated = teacher_repo.update(tid, Teacher(tid, name,  subject))
            if updated:
                st.success("Teacher updated!")
            else:
                st.error("Teacher not found.")

    elif action == "Delete":
        tid = st.number_input("Enter Teacher ID to Delete", step=1)
        if st.button("Delete Teacher"):
            deleted = teacher_repo.delete(tid)
            if deleted:
                st.success("Teacher deleted!")
            else:
                st.error("Teacher not found.")


# -----------------------------
# Course Section
# -----------------------------
if menu == "Courses":
    st.header("📘 Course Management")

    action = st.radio("Action", ["Add", "View All", "Search", "Update", "Delete"],horizontal=True)

    if action == "Add":
        cid = st.number_input("CID", step=1 ,key="cid",value=st.session_state.get("cid", 0))
        cname = st.text_input("Course Name" ,key="cname", value=st.session_state.get("cname", 0))
        teacher_id = st.number_input("Teacher ID",key="teacher_id", step=1 ,value=st.session_state.get("teacher_id", 0))
        if st.button("Add Course"):
            course_repo.add(Course(cid, cname, teacher_id))
            st.success("Course added!")
            time.sleep(1)
            for k in ["cid", "cname", "teacher_id"]:
                st.session_state.pop(k, None)

            st.rerun()
            

    elif action == "View All":
        courses = course_repo.get_all()
        if courses:
            st.table([vars(c) for c in courses])
        else:
            st.info("No courses found.")

    elif action == "Search":
        cid = st.number_input("Enter Course ID", step=1)
        if st.button("Search"):
            course = course_repo.get_by_id(cid)
            if course:
                st.table(vars(course))
            else:
                st.error("Course not found.")

    elif action == "Update":
        cid = st.number_input("Enter Course ID", step=1)
        name = st.text_input("New Course Name")
        teacher_id = st.number_input("New Teacher ID", step=1)
        if st.button("Update Course"):
            updated = course_repo.update(cid, Course(cid, name, teacher_id))
            if updated:
                st.success("Course updated!")
            else:
                st.error("Course not found.")

    elif action == "Delete":
        cid = st.number_input("Enter Course ID to Delete", step=1)
        if st.button("Delete Course"):
            deleted = course_repo.delete(cid)
            if deleted:
                st.success("Course deleted!")
            else:
                st.error("Course not found.")