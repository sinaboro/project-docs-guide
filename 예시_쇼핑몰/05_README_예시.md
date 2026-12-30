<!-- 작성 예시입니다. 예시몰은 가상의 프로젝트라 아래 폴더와 코드는 실제로 없습니다. -->

# 예시몰

옷을 고르고, 담고, 주문하고, 리뷰까지 쓸 수 있는 작은 온라인 쇼핑몰입니다.

- **만든 기간:** 2027-01-04 ~ 2027-01-29
- **만든 사람:** 김가온(팀장, 서버), 이나래(서버, DB), 박다솜(화면), 최라온(화면, 시험)

## 주요 기능

- 회원가입과 로그인
- 카테고리별 상품 목록과 상품 상세
- 장바구니에 담고 수량 바꾸기
- 여러 상품을 한 번에 주문하고 배송 상태 보기
- 구매한 상품에 리뷰 쓰기

결제는 연습용이라 실제 돈이 나가지 않고 "결제 완료"로 저장만 합니다.

## 사용 기술

| 구분 | 기술 |
|---|---|
| 화면 | React (Vite) |
| 서버 | FastAPI (Python 3.12) 또는 Spring Boot (Java 21) |
| DB | MySQL 8.4 |

## 실행 방법

> 예시라서 두 백엔드를 모두 적었습니다. 실제 README에는 고른 하나만 남깁니다.

1. Node.js LTS, MySQL 8.4를 설치합니다. 서버에 따라 Python 3.12 또는 Java 21도 설치합니다.
2. 이 저장소에서 **Code → Download ZIP**을 눌러 받고 압축을 풉니다.
3. MySQL Workbench에서 `sql/01_schema.sql`, `sql/02_sample_data.sql`을 차례로 실행합니다.
4. `backend` 폴더에서 설정 파일을 만들고 내 MySQL 비밀번호를 적습니다. 만든 파일은 깃허브에 올리지 않습니다.
   - FastAPI: `.env.example`을 복사해 이름을 `.env`로 바꿉니다.
   - Spring Boot: `application-local.example.yml`을 복사해 `application-local.yml`로 바꿉니다. 두 파일 모두 `src/main/resources`에 있습니다.
5. 터미널을 열어 서버를 켭니다.

   FastAPI

   ```
   cd backend
   pip install -r requirements.txt
   uvicorn app.main:app --reload
   ```

   Spring Boot (Windows. Mac은 `./gradlew`)

   ```
   cd backend
   .\gradlew bootRun --args="--spring.profiles.active=local"
   ```

6. 터미널을 **하나 더** 열어 화면을 켭니다. 서버를 켠 터미널은 닫지 않습니다.

   ```
   cd frontend
   npm install
   npm run dev
   ```

7. 브라우저에서 http://localhost:5173 을 엽니다.

## 폴더 구조

```
yesi-mall/
├─ frontend/
│  ├─ src/pages/       화면 (상품 목록, 장바구니 등)
│  ├─ src/components/  여러 화면에서 함께 쓰는 부품
│  ├─ src/api/         서버를 부르는 코드
│  └─ vite.config.js   /api 요청을 서버로 전달하는 설정
├─ backend/            FastAPI 또는 Spring Boot 서버
├─ sql/                테이블 생성과 샘플 데이터
├─ docs/               프로젝트 문서
└─ README.md
```

## 문서

`docs` 폴더에 요구사항 정의서, 화면 설계서, ERD와 테이블 정의서, API 명세서, 테스트 결과서가 있습니다.

## 알려진 문제

- 두 사람이 마지막 재고를 동시에 주문하는 경우는 아직 시험하지 못했습니다.
