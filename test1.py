from fastapi import FastAPI, APIRouter


student = APIRouter(prefix='/student', tags=['学生接口'])
teacher = APIRouter(prefix='/teacher', tags=['教师接口'])


@student.get('/{student_id}')
def get_student(student_id: int):
    return {'student_id': student_id}


@teacher.get('/{teacher_id}')
def get_teacher(teacher_id: int):
    return {'teacher_id': teacher_id}


user = FastAPI()
user.include_router(student)
user.include_router(teacher)


application = FastAPI()
application.mount('/user', user, name='用户接口')


if __name__ == '__main__':
    import uvicorn
    uvicorn.run('test1:application', host='127.0.0.1', port=8000, reload=True)
