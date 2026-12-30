# 예시몰

옷을 고르고, 담고, 주문하고, 리뷰까지 쓸 수 있는 작은 쇼핑몰입니다. (작성 예시라 실제 코드는 없습니다)

- **만든 사람:** 김가온(주문 API), 이나래(회원, 상품 API), 박다솜(상품 화면), 최라온(주문 화면)
- **사용 기술:** React, FastAPI, MySQL

## 주요 기능

- 회원가입과 로그인
- 상품 보기와 장바구니
- 주문, 배송 상태 보기, 리뷰 쓰기

## 실행 방법

1. MySQL에서 `sql` 폴더의 파일을 번호 순서대로 실행합니다.
2. `backend/.env.example`을 복사해 `.env`로 이름을 바꾸고 내 DB 비밀번호를 적습니다. 이 파일은 깃허브에 올리지 않습니다.
3. 서버를 켭니다.

```
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload
```

4. 터미널을 하나 더 열어 화면을 켭니다.

```
cd frontend
npm install
npm run dev
```

5. 브라우저에서 http://localhost:5173 을 엽니다.

## 알려진 문제

- 두 사람이 마지막 재고를 동시에 주문하는 경우는 시험하지 못했습니다.
