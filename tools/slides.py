"""발표 자료의 양식과 예시를 만든다. PowerPoint가 설치된 Windows에서 실행한다: python slides.py"""
import json, pathlib, subprocess, sys, tempfile
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).parent; ROOT = HERE.parent; G = HERE / "그림"
# (양식 제목, 양식 안내, 예시 제목, 예시 내용). 내용은 문장 목록 / {"t": 표, "w": 너비 비율} / {"i": 그림, "alt": 설명}
S = [
 ("(프로젝트 이름)", "(한 줄 소개)\n(팀 이름 / 발표자)", "예시몰", "고르고, 담고, 주문하고, 리뷰까지 쓰는 작은 쇼핑몰\n장바구니팀 / 발표 김가온   (작성 예시 - 가상의 팀)", ""),
 ("왜 만들었나요?", ["(누가 어떤 불편을 겪는지 한 문장)", "(우리가 만든 것 한 문장)", "(완성 기준: 무엇이 되면 성공인지)"],
  "주문 한 번에 웹 개발의 기본이 모두 들어 있습니다", ["주문에는 회원, 상품, 재고, 결제가 함께 움직입니다", "그래서 작은 쇼핑몰을 처음부터 끝까지 만들었습니다", "목표: 가입부터 리뷰까지 끊기지 않고 시연하기"], "발표자 노트: 30초. 기술 이야기는 아직 하지 않는다."),
 ("무엇을 만들었나요?", {"t": [["만든 것", "만들지 않은 것"], ["(기능)", "(제외한 기능과 이유)"], ["", ""], ["", ""]], "w": [1, 1]},
  "주문 흐름에 집중하고 나머지는 뺐습니다", {"t": [["만든 것", "만들지 않은 것"], ["회원가입, 로그인, 배송지", "소셜 로그인"], ["상품 목록과 상세, 장바구니", "상품 옵션, 쿠폰"], ["주문, 결제 완료 저장, 배송 조회", "실제 카드 결제"], ["구매한 상품의 리뷰", "관리자 화면"]], "w": [1, 1]}, "문서 02 요구사항 정의서에서 옮긴다."),
 ("어떻게 구성했나요?", ["(구성도 그림을 넣습니다)", "화면: React", "서버: (FastAPI 또는 Spring Boot)", "DB: (MySQL 등)"],
  "React 화면이 서버를 거쳐 DB와 이야기합니다", {"i": str(G / "구성도.png"), "alt": "React 화면, 서버, MySQL이 요청과 응답을 주고받는 구성도"}, "서버는 고른 것 하나만 그림에 남긴다. 고른 이유를 한 문장으로 말한다."),
 ("데이터는 어떻게 설계했나요?", ["(ERD에서 설명할 부분만 크게 넣습니다)", "(가장 고민한 테이블 하나와 그 이유)"],
  "주문 당시의 가격을 따로 저장했습니다", {"i": str(G / "ERD일부.png"), "alt": "주문, 주문상품, 상품 테이블. 주문상품의 unit_price가 강조되어 있다"}, "ERD 전체는 글씨가 작아 안 보이므로 설명할 테이블만 크게 보여 준다. 전체는 문서 04에 있다. unit_price를 가리키며, 가격이 올라도 지난 주문은 그대로라고 설명한다."),
 ("시연", ["(시연할 순서 1)", "(시연할 순서 2)", "(시연할 순서 3)", "(인터넷이나 서버가 안 될 때 보여 줄 영상이나 캡처)"],
  "시연: 티셔츠를 골라 주문까지 해 보겠습니다", ["상품 목록에서 기본 티셔츠를 고릅니다", "2개를 장바구니에 담고 주문합니다", "결제한 뒤 주문 상세에서 상태를 확인합니다", "재고보다 많이 주문해 막히는지 봅니다"], "3분. 서버와 화면을 미리 켜 둔다. 안 될 때를 대비해 녹화 영상을 준비한다."),
 ("어려웠던 문제와 해결", {"t": [["구분", "내용"], ["문제", "(무엇이 안 되었나)"], ["원인", "(왜 그랬나)"], ["해결", "(어떻게 고쳤나)"], ["배운 점", "(다음에는 어떻게 할까)"]], "w": [1, 4]},
  "재고보다 많이 주문하면 화면이 멈췄습니다", {"t": [["구분", "내용"], ["문제", "후드 집업 31개를 주문하자 빈 화면이 나왔다 (재고 30개)"], ["원인", "DB는 음수 재고를 막았지만 서버가 그 오류를 처리하지 않았다"], ["해결", "주문 전에 재고를 확인하고 \"재고가 부족합니다\"를 보여 준다"], ["배운 점", "DB가 막아 주는 것과 사용자에게 알려 주는 것은 다른 일이다"]], "w": [1, 4]}, "문서 06의 \"고친 오류\"에서 가장 배운 것이 많은 하나를 고른다."),
 ("시험 결과", {"t": [["항목", "처음 결과", "고친 뒤"], ["(실패했던 항목)", "(문제)", "(고친 결과)"], ["", "", ""], ["나머지 (  )개", "통과", "통과"]], "w": [4, 3, 3]},
  "19개를 시험해 2개를 고쳤습니다", {"t": [["항목", "처음 결과", "고친 뒤"], ["재고보다 많이 주문하기", "빈 화면", "안내 문구가 나온다"], ["휴대폰 너비에서 장바구니 보기", "표가 잘림", "잘리지 않는다"], ["나머지 17개", "통과", "통과"]], "w": [4, 3, 3]}, "남은 문제도 솔직하게 말한다: 마지막 재고를 두 사람이 동시에 주문하는 경우는 시험하지 못했다."),
 ("누가 무엇을 했나요?", {"t": [["이름", "맡은 일"], ["(이름)", "(직접 만든 것)"], ["", ""], ["", ""], ["", ""]], "w": [1, 3]},
  "기능을 나누어 맡고 매일 합쳤습니다", {"t": [["이름", "맡은 일"], ["김가온", "일정 관리, 주문과 결제 API"], ["이나래", "ERD, 회원과 상품 API"], ["박다솜", "화면 설계, 상품과 장바구니 화면"], ["최라온", "주문과 리뷰 화면, 시험"]], "w": [1, 3]}, "혼자 한 프로젝트면 이 슬라이드를 지운다."),
 ("배운 점과 다음 계획", ["(가장 크게 배운 것)", "(아쉬운 것)", "(이어서 만들고 싶은 것)"],
  "설계를 먼저 하니 고칠 일이 줄었습니다", ["요구사항 번호 덕분에 빠진 기능을 바로 찾았습니다", "아쉬운 점: 동시에 주문하는 경우를 시험하지 못했습니다", "다음 계획: 상품 옵션과 관리자 화면을 추가하겠습니다"], "마지막에 질문을 받는다."),
]
PS = r'''param($json)
$ErrorActionPreference='Stop'; $J=Get-Content $json -Raw -Encoding UTF8|ConvertFrom-Json
$had=[bool](Get-Process POWERPNT -ErrorAction SilentlyContinue)
$app=New-Object -ComObject PowerPoint.Application
function C($h){[Convert]::ToInt32($h.Substring(4,2)+$h.Substring(2,2)+$h.Substring(0,2),16)}
$navy=C '1F4E79'; $dark=C '333333'; $gray=C '7F7F7F'
function Font($r,$sz,$col,$b){$r.Font.Name='맑은 고딕';$r.Font.NameFarEast='맑은 고딕';$r.Font.Size=$sz;$r.Font.Color.RGB=$col;$r.Font.Bold=$b}
try{ foreach($d in $J){
 $p=$app.Presentations.Add(0); $p.PageSetup.SlideWidth=960; $p.PageSetup.SlideHeight=540
 $m=$p.SlideMaster; $m.Theme.ThemeFontScheme.MajorFont(1).Name='맑은 고딕';$m.Theme.ThemeFontScheme.MinorFont(1).Name='맑은 고딕'
 $n=0
 foreach($s in $d.slides){ $n++
  $lay= if($n -eq 1){1}elseif($s.kind -eq 'list'){2}else{11}
  $sl=$p.Slides.Add($n,$lay); $t=$sl.Shapes.Title
  if($n -eq 1){ $sl.FollowMasterBackground=0; $sl.Background.Fill.ForeColor.RGB=$navy
    $t.Left=70;$t.Top=150;$t.Width=820;$t.Height=100; $t.TextFrame.TextRange.Text=$s.title; Font $t.TextFrame.TextRange 48 16777215 1; $t.TextFrame.TextRange.ParagraphFormat.Alignment=1
    $b=$sl.Shapes.Item(2);$b.Left=70;$b.Top=265;$b.Width=820;$b.Height=120;$b.TextFrame.TextRange.Text=($s.body -replace "`n","`r"); Font $b.TextFrame.TextRange 22 16777215 0; $b.TextFrame.TextRange.ParagraphFormat.Alignment=1 }
  else { $t.Left=50;$t.Top=30;$t.Width=860;$t.Height=70;$t.TextFrame.VerticalAnchor=3;$t.TextFrame.TextRange.Text=$s.title; Font $t.TextFrame.TextRange 30 $navy 1; $t.TextFrame.TextRange.ParagraphFormat.Alignment=1
   if($s.kind -eq 'list'){ $b=$sl.Shapes.Item(2);$b.Left=50;$b.Top=125;$b.Width=860;$b.Height=340;$b.TextFrame.TextRange.Text=($s.body -join "`r"); Font $b.TextFrame.TextRange 24 $(if($d.form){$gray}else{$dark}) 0; $b.TextFrame.TextRange.ParagraphFormat.SpaceAfter=14 }
   if($s.kind -eq 'table'){ $r=$s.body.t.Count;$c=$s.body.t[0].Count; $sh=$sl.Shapes.AddTable($r,$c,56,130,848,$r*54); $sum=($s.body.w|Measure-Object -Sum).Sum
    for($k=1;$k -le $c;$k++){$sh.Table.Columns($k).Width=848*$s.body.w[$k-1]/$sum}
    for($i=1;$i -le $r;$i++){ $sh.Table.Rows($i).Height=54; for($k=1;$k -le $c;$k++){ $ce=$sh.Table.Cell($i,$k).Shape; $ce.TextFrame.TextRange.Text=[string]$s.body.t[$i-1][$k-1]; $ce.TextFrame.VerticalAnchor=3
      if($i -eq 1){$ce.Fill.ForeColor.RGB=$navy; Font $ce.TextFrame.TextRange 20 16777215 1}else{$ce.Fill.ForeColor.RGB=$(if($i%2){C 'EAF1F8'}else{16777215}); Font $ce.TextFrame.TextRange 20 $(if($d.form){$gray}else{$dark}) 0} } } }
   if($s.kind -eq 'image'){ $pic=$sl.Shapes.AddPicture($s.body.i,0,-1,50,110); $pic.LockAspectRatio=-1; $pic.Width=860; if($pic.Height -gt 385){$pic.Height=385}; $pic.Left=(960-$pic.Width)/2; $pic.Top=110+(385-$pic.Height)/2; $pic.AlternativeText=$s.body.alt }
   $sl.HeadersFooters.SlideNumber.Visible=-1 }
  if($s.note){ $sl.NotesPage.Shapes.Placeholders(2).TextFrame.TextRange.Text=$s.note } }
 $p.SaveAs($d.out,24); if($d.png){$p.Export($d.png,'PNG',1280,720)}; "$n $($d.out)"; $p.Close() } } finally { if(-not $had){$app.Quit()} }
'''
def main(png=None, S=S, name=None, forms=(True, False)):
    def kind(b): return "text" if isinstance(b, str) else "list" if isinstance(b, list) else "table" if "t" in b else "image"
    decks = []
    for form in forms:
        o = name(form) if name else ROOT / ("양식" if form else "예시_쇼핑몰") / f"07_최종 발표 자료_{'양식' if form else '예시'}.pptx"
        decks.append(dict(form=form, out=str(o), png=str(pathlib.Path(png) / ("f" if form else "e")) if png else "",
            slides=[dict(title=s[0 if form else 2], body=s[1 if form else 3], kind=kind(s[1 if form else 3]), note=s[4]) for s in S]))
    with tempfile.TemporaryDirectory() as t:
        j = pathlib.Path(t, "d.json"); j.write_text(json.dumps(decks, ensure_ascii=False), encoding="utf-8")
        f = pathlib.Path(t, "m.ps1"); f.write_text(PS, encoding="utf-8-sig")
        subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(f), str(j)], check=True, timeout=110)
if __name__ == "__main__": main(sys.argv[1] if len(sys.argv) > 1 else None)
