# FastAPI -> SQLAlchemy -> Database
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# 데이터 베이스의 주소
# /// 파일로 이걸 쓴다 ./ 파일 이름
Database_URL = "sqlite:///./app.db"

# 엔진: 데이터베이스를 조작하기 위한 연결 관리를 하는 객체
# echo=True -> SQLAlchemy가 발생시키는 SQL을 로그로 출력
engine = create_engine(Database_URL, echo=True)

# 세션 팩토리: 세션을 만들어내는 클래스
SessionFactory = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
    expire_on_commit=False
)


def get_session():
    with SessionFactory() as session:
        yield session