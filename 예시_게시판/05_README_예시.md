# 우리 반 게시판

우리 반 학생이 글과 댓글을 남기는 게시판입니다. (작성 예시라 실제 코드는 없습니다)

- **만든 기간:** 2027-01-04 ~ 2027-01-15
- **만든 사람:** 한여름(글 API), 정가을(목록과 글쓰기 화면), 오겨울(댓글, 글 상세 화면)

## 주요 기능

- 글 목록 보기, 글쓰기, 글 지우기
- 댓글 쓰기

## 사용 기술

| 구분 | 기술 |
|---|---|
| 화면 | React (Vite) |
| 서버 | FastAPI (Python 3.12) |
| DB | MySQL 8.4 |

## 실행 방법

1. MySQL Workbench에서 `sql/01_schema.sql`을 실행합니다.
2. `backend/.env.example`을 복사해 `.env`로 이름을 바꾸고 내 DB 비밀번호를 적습니다. 이 파일은 깃허브에 올리지 않습니다.
3. 터미널을 열어 서버를 켭니다.

```
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload
```

4. 터미널을 **하나 더** 열어 화면을 켭니다.

```
cd frontend
npm install
npm run dev
```

5. 브라우저에서 http://localhost:5173 을 엽니다.

## 문서

`docs` 폴더에 요구사항 정의서, 화면 설계서, ERD, API 명세서, 테스트 결과서가 있습니다.

## 알려진 문제

- 로그인이 없어 다른 사람의 글도 지울 수 있습니다.
- 글 고치기는 아직 없습니다.
