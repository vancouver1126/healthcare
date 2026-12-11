from fastapi import FastAPI
from sqlalchemy import text

from connection import SessionFactory

app = FastAPI(title="도커 컨테이너 서버")


@app.get("/users", summary="전체 사용자 조회 API")
def get_users_handler():
    with SessionFactory() as session:
        stmt = text("SELECT * FROM user;")
        result = session.execute(stmt)
        users = [dict(row) for row in result.mappings().all()]

    return {"users": users}
