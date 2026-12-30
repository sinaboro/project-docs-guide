"""화면 그림과 구성도를 만든다. Chrome 또는 Edge가 필요하다."""
import pathlib, subprocess, tempfile
HERE = pathlib.Path(__file__).parent; OUT = HERE / "그림"
CH = next(p for p in (r"C:\Program Files\Google\Chrome\Application\chrome.exe", r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe") if pathlib.Path(p).exists())
CSS = """*{box-sizing:border-box}body{margin:0;background:#fff;font:17px 'Malgun Gothic';color:#333}
.w{margin:12px;border:2px solid #8a97a6;border-radius:8px;overflow:hidden}.top{background:#e9eef4;padding:12px 18px;display:flex;justify-content:space-between;font-weight:700}
.c{padding:18px}.f{display:flex;align-items:center;margin:10px 0}.f label{width:120px}.in{border:1.5px solid #9aa7b5;border-radius:4px;padding:8px 12px;flex:1;color:#777;max-width:420px}
.b{display:inline-block;background:#1f4e79;color:#fff;border-radius:5px;padding:9px 22px;font-weight:700}.b2{display:inline-block;border:1.5px solid #1f4e79;color:#1f4e79;border-radius:5px;padding:7px 18px}
.n{display:inline-block;background:#d62828;color:#fff;border-radius:50%;width:26px;height:26px;line-height:26px;text-align:center;font-size:15px;font-weight:700;margin:0 7px;flex:none}
table{border-collapse:collapse;width:100%;margin:10px 0}td,th{border:1px solid #b7c2ce;padding:9px;text-align:center}th{background:#f1f4f8}.ph{background:#e3e8ee;color:#8593a2;display:flex;align-items:center;justify-content:center;border-radius:5px}
.r{text-align:right}.row{display:flex;gap:26px}h3{margin:4px 0 10px;font-size:20px}.m{color:#c33;font-size:15px}"""
n = lambda i: f'<span class=n>{i}</span>'
def win(body): return f'<div class=w><div class=top><span>예시몰</span><span>상품 &nbsp; 장바구니 &nbsp; 내 주문</span></div><div class=c>{body}</div></div>'
F = {}
F["S01"] = (900, 440, win(f'''<h3>회원가입</h3><div class=f><label>이메일</label><span class=in>hana@example.com</span>{n(1)}</div><div class=m style="margin-left:120px">이미 가입된 이메일입니다.</div>
<div class=f><label>비밀번호</label><span class=in>●●●●●●●●</span>{n(2)}</div><div class=f><label>이름</label><span class=in>김하나</span></div><div class=f><label>연락처</label><span class=in>010-0000-0001</span></div>
<div style="margin:14px 0 0 120px"><span class=b>가입하기</span>{n(3)}</div>'''))
F["S04"] = (900, 480, win(f'''<div class=row><div class=ph style="width:270px;height:215px">상품 사진</div><div style="flex:1"><div>의류 &gt; 상의</div><h3>기본 티셔츠</h3><div style="font-size:23px;font-weight:700">19,000원 {n(1)}</div>
<div class=f><label style="width:60px">수량</label><span class=b2>-</span>&nbsp; 2 &nbsp;<span class=b2>+</span>{n(2)}</div><div style="margin-top:12px"><span class=b2>장바구니 담기</span>{n(3)}<span class=b>바로 주문</span>{n(4)}</div></div></div>
<h3 style="margin-top:20px">리뷰 1건 {n(5)}</h3><div>★★★★★ &nbsp; 두께가 적당하고 편합니다.</div>'''))
F["S05"] = (900, 395, win(f'''<h3>장바구니</h3><table><tr><th>상품</th><th>가격</th><th>수량 {n(1)}</th><th>금액</th><th></th></tr><tr><td>기본 티셔츠</td><td>19,000원</td><td>- &nbsp;2&nbsp; +</td><td>38,000원</td><td>삭제 {n(2)}</td></tr>
<tr><td>청바지</td><td>49,000원</td><td>- &nbsp;1&nbsp; +</td><td>49,000원</td><td>삭제</td></tr></table><div class=r><b>합계 87,000원</b> {n(3)}</div><div class=r style="margin-top:14px"><span class=b>주문하기</span>{n(4)}</div>'''))
F["S06"] = (900, 430, win(f'''<h3>주문서</h3><div class=f><label>배송지</label><span class=in>예시시 예시로 1, 101호 (김하나) ▼</span>{n(1)}<span class=b2>새 배송지</span>{n(2)}</div>
<table><tr><th>상품</th><th>수량</th><th>금액</th></tr><tr><td>기본 티셔츠</td><td>2</td><td>38,000원</td></tr><tr><td>청바지</td><td>1</td><td>49,000원</td></tr></table>
<div class=f><label>결제수단</label>● 카드 &nbsp;&nbsp; ○ 계좌이체 {n(3)}</div><div class=r><b>총 87,000원</b> &nbsp; <span class=b>결제하기</span>{n(4)}</div>'''))
F["S08"] = (900, 445, win(f'''<h3>주문 상세 - 주문번호 1</h3><div>주문일시 2026-03-01 10:00 &nbsp; | &nbsp; 상태 <b>배송 완료</b> {n(1)}</div>
<table><tr><th>상품</th><th>주문 당시 가격 {n(2)}</th><th>수량</th><th>리뷰 {n(3)}</th></tr><tr><td>기본 티셔츠</td><td>19,000원</td><td>2</td><td>작성 완료</td></tr><tr><td>청바지</td><td>49,000원</td><td>1</td><td><span class=b2>리뷰 쓰기</span></td></tr></table>
<div style="line-height:1.9">받는 곳: 김하나, 예시시 예시로 1, 101호 {n(4)}<br>배송: 예시택배 TEST-0001 {n(5)}<br>결제: 카드 87,000원</div>'''))
def box(x, y, a, b="", w=150, h=62, c="#1f4e79"):
    return f'<rect x={x} y={y} width={w} height={h} rx=8 fill="#f2f6fb" stroke="{c}" stroke-width=2 /><text x={x+w/2} y={y+(27 if b else 37)} text-anchor=middle font-weight=700>{a}</text><text x={x+w/2} y={y+48} text-anchor=middle fill="#666" font-size=14>{b}</text>'
def arr(d, t="", x=0, y=0): return f'<path d="{d}" fill=none stroke="#445" stroke-width=2 marker-end="url(#a)" /><text x={x} y={y} text-anchor=middle font-size=14 fill="#445">{t}</text>'
svg = lambda w, h, s: (w, h, f'<svg width={w} height={h} style="display:block" font-family="Malgun Gothic" font-size=16><defs><marker id=a markerWidth=10 markerHeight=10 refX=8 refY=4 orient=auto><path d="M0,0 L8,4 L0,8 z" fill="#445"/></marker></defs>{s}</svg>')
F["화면흐름"] = svg(960, 290, box(20,30,"S03","상품 목록")+box(210,30,"S04","상품 상세")+box(400,30,"S05","장바구니")+box(590,30,"S06","주문서")+box(790,30,"S08","주문 상세")
  +arr("M170,61 H206")+arr("M360,61 H396")+arr("M550,61 H586")+arr("M740,61 H786","결제",763,52)
  +box(210,190,"S01","회원가입")+box(400,190,"S02","로그인")+box(590,190,"S09","배송지 관리")+box(790,190,"S07","내 주문 목록")
  +arr("M360,221 H396")+arr("M465,186 V96","")+arr("M485,96 V186","로그인 전이면",542,146)+arr("M665,96 V186","")+arr("M690,186 V96","선택",712,146)+arr("M865,186 V96",""))
F["구성도"] = svg(960, 170, box(30,45,"웹 브라우저","React",220,72)+box(370,45,"서버","FastAPI 또는 Spring Boot",220,72,"#7030a0")+box(710,45,"데이터베이스","MySQL 8.4",220,72,"#00875a")
  +arr("M252,70 H366","요청",309,60)+arr("M368,95 H254","JSON 응답",309,120)+arr("M592,70 H706","SQL",649,60)+arr("M708,95 H594","조회 결과",649,120))
F["구성도"] = (*F["구성도"][:2], F["구성도"][2].replace("font-size=14", "font-size=17").replace("font-size=16", "font-size=20"))
def ent(x, name, cols, c, w=250):
    s = f'<rect x={x} y=20 width={w} height={44+34*len(cols)} rx=6 fill="#fff" stroke="{c}" stroke-width=2 /><rect x={x} y=20 width={w} height=40 rx=6 fill="{c}" /><text x={x+12} y=47 fill="#fff" font-weight=700>{name}</text>'
    for i, t in enumerate(cols):
        hi = t.startswith("*"); s += (f'<rect x={x+3} y={62+34*i} width={w-6} height=33 fill="#ffe08a" />' if hi else "") + f'<text x={x+12} y={85+34*i} {"font-weight=700" if hi else ""}>{t.strip("*")}</text>'
    return s
F["ERD일부"] = svg(960, 270, (ent(20,"orders (주문)",["PK order_id","ordered_at","total_amount"],"#7030a0")+ent(355,"order_item (주문상품)",["PK, FK order_id","PK, FK product_id","*unit_price 주문 당시 단가*","quantity"],"#c96a00")+ent(690,"product (상품)",["PK product_id","name","price 현재 가격"],"#00875a")
  +'<path d="M270,110 H355 M605,110 H690" stroke="#445" stroke-width=2 /><text x=312 y=100 text-anchor=middle>1 : N</text><text x=647 y=100 text-anchor=middle>N : 1</text>'))
board = lambda b: f'<div class=w><div class=top><span>우리 반 게시판</span></div><div class=c>{b}</div></div>'
F["B1"] = (900, 350, board('<div style="display:flex;justify-content:space-between;align-items:center"><h3>글 목록</h3><span class=b>글쓰기</span></div><table><tr><th>번호</th><th style="width:55%">제목</th><th>이름</th><th>날짜</th></tr><tr><td>3</td><td>금요일 발표 순서</td><td>이두리</td><td>01-06</td></tr><tr><td>2</td><td>스터디 같이 하실 분</td><td>박세나</td><td>01-05</td></tr><tr><td>1</td><td>안녕하세요</td><td>김하나</td><td>01-04</td></tr></table>'))
F["B2"] = (900, 425, board('<h3>글쓰기</h3><div class=f><label>이름</label><span class=in>김하나</span></div><div class=f><label>제목</label><span class=in>&nbsp;</span></div><div class=m style="margin-left:120px">제목을 입력하세요.</div><div class=f><label>내용</label><span class=in style="height:70px">처음 써 봅니다.</span></div><div style="margin:14px 0 0 120px"><span class=b>저장</span> &nbsp; <span class=b2>목록</span></div>'))
F["B3"] = (900, 430, board('<div style="display:flex;justify-content:space-between"><h3>스터디 같이 하실 분</h3><span class=b2>삭제</span></div><div>박세나 &nbsp; 2027-01-05</div><p>매주 수요일에 SQL을 함께 공부해요.</p><hr style="border:0;border-top:1px solid #b7c2ce"><h3>댓글 2개</h3><div style="line-height:1.8"><b>김하나</b> 저도 하고 싶어요.<br><b>이두리</b> 몇 시에 모이나요?</div><div class=f><span class=in style="max-width:none">댓글을 입력하세요</span> &nbsp; <span class=b>등록</span></div>'))
F["B_ERD"] = svg(960, 265, ent(60,"post (글)",["PK  post_id  BIGINT","title  VARCHAR(100)","content  TEXT","writer  VARCHAR(50)","created_at  DATETIME"],"#1f4e79",310)+ent(590,"comment (댓글)",["PK  comment_id  BIGINT","FK  post_id  BIGINT","content  VARCHAR(500)","writer  VARCHAR(50)","created_at  DATETIME"],"#c96a00",310)
  +'<g stroke="#445" stroke-width=2 fill="#fff"><path d="M370,125 H590 M382,115 V135 M390,115 V135" /><path d="M572,125 L590,113 M572,125 L590,137" fill=none /><circle cx=565 cy=125 r=7 /></g>')
def main():
    OUT.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as t:
        for k, (w, h, body) in F.items():
            f = pathlib.Path(t) / "f.html"; f.write_text(f"<!doctype html><meta charset=utf-8><style>{CSS}</style>{body}", encoding="utf-8")
            subprocess.run([CH, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=2", f"--user-data-dir={t}/p", f"--window-size={w},{h}", f"--screenshot={OUT/(k+'.png')}", f.as_uri()], check=True, capture_output=True, timeout=90)
            print(k)
if __name__ == "__main__": main()
