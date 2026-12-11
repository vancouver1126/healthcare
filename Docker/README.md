# Docker Compose — FastAPI + MySQL

2026-12-11 실습 코드. 수업 대화 및 TIL을 바탕으로 오류 수정 후의 구조를 재구성한 예제이며, Mac의 원본 파일과 동일한지 또는 이 저장소에서 실제 빌드가 성공하는지는 확인하지 않았다. 실습 비밀번호는 공개 저장소에 포함하지 않고 환경변수로 분리했다.

## 파일 구성

| 파일 | 역할 |
| --- | --- |
| Dockerfile | Python 3.14-slim 기반 API 이미지 빌드 |
| docker-compose.yml | FastAPI와 MySQL 컨테이너 실행 및 포트 매핑 |
| main.py | GET /users API, Raw SQL 조회 |
| connection.py | SQLAlchemy Engine과 SessionFactory 생성 |
| .env.example | 로컬 환경변수 예시 |

## 실행 방법

Docker Desktop이 실행 중인 상태에서 저장소를 내려받고 Docker 디렉터리로 이동한다.

~~~bash
cd Docker
cp .env.example .env
# .env의 예시 비밀번호를 원하는 로컬 실습 값으로 변경하고 DATABASE_URL에도 반영
docker compose up --build -d
docker compose ps -a
docker compose logs db --tail 30
~~~

MySQL 로그에 ready for connections가 표시된 후 접속한다.

~~~bash
docker compose exec db mysql -u root -p fastapi
~~~

.env의 MYSQL_ROOT_PASSWORD 값을 입력한다. DB 초기화 환경변수는 최초 초기화 시 적용된다.

~~~sql
CREATE TABLE IF NOT EXISTS user (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(50),
    age INT
);

SELECT * FROM user;

-- 빈 테이블에 테스트 데이터를 넣는 예시. 중복 실행에 주의.
INSERT INTO user (name, age)
VALUES ('alex', 20), ('bob', 30), ('chris', 40);

SELECT * FROM user;
~~~

- Swagger UI: http://127.0.0.1:9000/docs
- 사용자 조회: http://127.0.0.1:9000/users

9000은 호스트 포트이며 8000은 컨테이너 포트이다. 컨테이너 간 DB 접근 주소는 db:3306이다. 테이블이 비어 있으면 {"users":[]}가 반환된다.

~~~bash
docker compose logs api --tail 30
docker compose up --build -d --no-deps api
docker compose stop
~~~

이번 수업 구조를 유지하기 위해 명시적인 DB 볼륨과 자동 스키마 초기화는 추가하지 않았다. down 후 재생성하면 기존 익명 볼륨의 데이터가 자동 재연결되지 않을 수 있으므로 데이터 보존이 필요하면 이름 있는 볼륨을 구성하고 백업한다. 실제 운영에서는 root 대신 제한된 권한 계정, 비밀정보 관리, 로컬 전용 포트 공개 또는 방화벽, DB 준비 상태 확인, 의존성 버전 고정 및 reload 비활성화를 적용한다.

[2026-12-11 TIL](https://github.com/vancouver1126/TIL/blob/main/2026-12-11-docker-compose-fastapi-mysql.md)
