# 테이블에 연결시킬 클래스 정의
# -> SQL을 직접 작성하지 않고, 전부 클래스로 처리

# BaseModel처럼 부모 역할 
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import Integer, String, Text, DateTime, func
from datetime import datetime

# ORM 테이블 정의에 사용하는 최상위 부모 클래스
class Base(DeclarativeBase):
    ... # 따로 작성할 내용이 없을 때 ... or pass

class Post(Base):
    __tablename__ = "posts"  # 테이블 이름 지정

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)  # id 컬럼 정의
    title: Mapped[str] = mapped_column(String(100))  # title 컬럼 정의
    content: Mapped[str] = mapped_column(Text)  # content 컬럼 정의
    created_at: Mapped[datetime] = mapped_column(
    DateTime, server_default=func.now()
)