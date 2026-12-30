"""docs/교안.md 와 예시 문서를 엮어 학습 교안 PDF 를 만든다. 실행: python make_pdf.py
옆 폴더 shopping-mall-erd 의 교안 모양을 그대로 쓴다. Chrome 또는 Edge 와 PyMuPDF(pip install pymupdf)가 필요하다."""
import importlib.util, re, shutil, subprocess, sys, tempfile
from pathlib import Path
sys.dont_write_bytecode = True
import fitz
import docs, board, mini, slides
SHOP = docs.ERD / "tools"
spec = importlib.util.spec_from_file_location("shop_pdf", SHOP / "make_pdf.py"); P = importlib.util.module_from_spec(spec); spec.loader.exec_module(P)

AUTHOR = "김대철"      # 강사명
REPO = "github.com/sinaboro/project-docs-guide"              # 저장소 주소. 비우면 표시하지 않는다
DATE = "2026.12.30"
ROOT = docs.ROOT; G = docs.G
P.AUTHOR, P.REPO, P.ROOT = AUTHOR, REPO, ROOT
BOOKS = [   # 원고, PDF, 머리글, 표지 제목, 부제, 함께 주는 파일
 ("교안.md", ROOT / "프로젝트_문서작성_학습교안_전체판.pdf", "프로젝트 문서 작성 학습 교안 (전체판)", "작은 게시판으로 배우는<br>프로젝트 문서 작성 - 전체판", "4주 이상 프로젝트를 하는 팀을 위한 — 계획서부터 API 명세서, 발표 자료까지 9종", "양식, 예시_게시판, 예시_쇼핑몰 폴더"),
 ("교안_최소판.md", ROOT / "최소판/프로젝트_문서작성_학습교안_최소판.pdf", "프로젝트 문서 작성 학습 교안 (최소판)", "작은 게시판으로 배우는<br>프로젝트 문서 작성 - 최소판", "프로젝트를 처음 하는 팀을 위한 — 설계서, README, 발표 자료 3종", "최소판 폴더")]

class HDoc:
    """Word 문서와 같은 내용을 교안 모양의 HTML 로 모은다."""
    got = {}
    def __init__(s, title, header): s.title, s.header, s.b, s.tables, s.codes = title, header, [], [], []
    def h(s, t, lv=1): s.b.append(f"<h{lv+2}>{P.inline(t)}</h{lv+2}>")
    def p(s, t, keep=False, **k): s.b.append(f"<p{' class=keep' if keep else ''}>{P.inline(t)}</p>")
    def guide(s, t): pass
    def ul(s, items): s.b.append("<ul>" + "".join(f"<li>{P.inline(t)}</li>" for t in items) + "</ul>")
    def code(s, t): x = f'<pre class="tree">{P.esc(t)}</pre>'; s.b.append(x); s.codes.append(x)
    def gap(s): pass
    def table(s, w, head, rows, hint=False, height=0, labels=()):
        c = lambda t: P.inline(str(t)).replace("\n", "<br>")
        x = f'<table{" class=long" if len(rows) > 12 else ""}><colgroup>' + "".join(f'<col style="width:{100*a/sum(w):.1f}%">' for a in w) + "</colgroup>"
        if head: x += "<thead><tr>" + "".join(f'<th style="text-align:left">{c(t)}</th>' for t in head) + "</tr></thead>"
        x += "<tbody>" + "".join("<tr>" + "".join(f"<td{' class=lb' if j in labels else ''}>{c(t)}</td>" for j, t in enumerate(r)) + "</tr>" for r in rows) + "</tbody></table>"
        s.tables.append(x)
        if s.b and s.b[-1].startswith("<figure class=keep"): s.b[-1] = f'<div class="unit">{s.b[-1]}{x}</div>'     # 그림과 설명 표를 같은 쪽에 둔다
        else: s.b.append(x)
    def img(s, path, cm, alt, keep=False): s.b.append(f'<figure{" class=keep" if keep else ""}><img style="width:{min(cm, 17)}cm" src="{Path(path).resolve().as_uri()}"><figcaption>[그림] {P.esc(alt)}</figcaption></figure>')
    def save(s, path): HDoc.got[Path(path).stem, Path(path).parent.name] = s

def collect():
    """예시를 만드는 코드를 그대로 실행하되 파일 대신 HTML 로 받는다."""
    for m in (docs, board): m.Doc = HDoc
    write, run = Path.write_text, slides.main
    Path.write_text = lambda *a, **k: 0; slides.main = lambda *a, **k: None
    try: docs.build(); board.main(); mini.board(); mini.guide(True); mini.guide(False)
    finally: Path.write_text, slides.main = write, run
    return HDoc.got

def flow():
    S = [(10, 70, "계획서", "무엇을 만들까"), (170, 70, "요구사항", "지킬 규칙"), (330, 10, "화면 설계서", "어떻게 보일까"), (330, 130, "ERD", "무엇을 저장할까"),
         (490, 70, "API 명세서", "어떻게 주고받을까"), (650, 70, "개발", "하나씩 연결"), (810, 70, "테스트", "되는지 확인"), (970, 70, "README, 발표", "설명하기")]
    A = [((140,100),(166,100)), ((300,90),(326,50)), ((300,110),(326,150)), ((460,50),(486,90)), ((460,150),(486,110)), ((620,100),(646,100)), ((780,100),(806,100)), ((940,100),(966,100))]
    o = '<svg viewBox="0 0 1110 235" width="100%" font-family="Malgun Gothic"><defs><marker id="m" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0 0L8 4L0 8Z" fill="#475569"/></marker></defs>'
    for a, b in A: o += f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="#475569" stroke-width="2" marker-end="url(#m)"/>'
    for i, (x, y, t, u) in enumerate(S):
        f, c = ("#fff3e3", "#c55a11") if t == "개발" else ("#eaf1f8", "#1f4e79")
        o += f'<rect x="{x}" y="{y}" width="130" height="60" rx="7" fill="{f}" stroke="{c}" stroke-width="2"/><text x="{x+65}" y="{y+27}" text-anchor="middle" font-size="16" font-weight="700" fill="#1f2937">{t}</text><text x="{x+65}" y="{y+48}" text-anchor="middle" font-size="13" fill="#4b5563">{u}</text>'
    o += '<path d="M875 134V215H235V138" fill="none" stroke="#475569" stroke-width="1.8" stroke-dasharray="6 5" marker-end="url(#m)"/><text x="555" y="209" text-anchor="middle" font-size="13" fill="#4b5563">요구사항 번호로 빠진 것이 없는지 확인한다</text></svg>'
    return f"<figure>{o}<figcaption>[그림] 문서가 이어지는 순서</figcaption></figure>"

def readme(which):
    t = (ROOT / "최소판/2_README_예시(게시판).md" if which == "최소판" else ROOT / f"예시_{which}" / "05_README_예시.md").read_text(encoding="utf-8")
    return f'<div class="ex">README.md</div><pre class="tree md">{P.esc(t.strip())}</pre>'

def sheet(pdf, name):
    """발표 자료 PDF 를 두 줄로 늘어놓은 그림으로 만든다. (발표 자료가 바뀌었을 때만 쓴다)"""
    s = fitz.open(pdf); w, h, g = 480, 270, 14; o = fitz.open(); n = (len(s)+1)//2; pg = o.new_page(width=2*w+3*g, height=n*(h+g)+g)
    for i in range(len(s)):
        r = fitz.Rect(g+i%2*(w+g), g+i//2*(h+g), g+i%2*(w+g)+w, g+i//2*(h+g)+h); pg.show_pdf_page(r, s, i); pg.draw_rect(r, color=(.75,.79,.84), width=1)
    pg.get_pixmap(dpi=110).save(G / f"{name}.png")

WIDE = {'번호</th><th style="text-align:left">요구사항': (10, 74, 16), '요구사항</th><th style="text-align:left">해 볼 일': (13, 30, 25, 20, 12), '확인할 것': (42, 12, 46), '슬라이드</th><th style="text-align:left">문장으로 쓴 제목': (28, 72), '물음</th><th style="text-align:left">우리 팀': (42, 58), '항목</th><th style="text-align:left">우리 팀': (30, 70), '할 일': (60, 20, 20)}   # 빈칸 표의 칸 너비(%)
CSS = """
.unit{break-inside:avoid}.blank td{height:8.2mm}
.lb{background:#eaf1f8!important;font-weight:700}table.long{break-inside:auto}table.long tr{break-inside:avoid}pre.md{break-inside:auto;font-size:8pt}
h4{color:#4b5563;font-size:10pt;margin:4mm 0 1.2mm;break-after:avoid}.doc{border-left:.8mm solid #9db7d1;padding-left:4mm;margin:0 0 5mm}.doc h3{margin-top:4mm}.draw{border:1px dashed #9aa5b1;height:75mm;margin:2mm 0 4mm;break-inside:avoid}
figure img[src*="%EB%B0%9C%ED%91%9C"]{max-height:205mm}.one{padding-left:7mm}
"""
def chapters_html(src, got):
    """원고 하나를 [(장 제목, HTML)] 로 바꾼다. 웹 교안(build_site.py)도 같이 쓴다."""
    at = lambda n: got[n]
    def doc(which, title):
        d = next(v for (stem, folder), v in got.items() if folder == f"예시_{which}" and v.title == title)
        return f'<div class="ex">작성 예시 - {title} ({which})</div><div class="doc">{"".join(d.b)}</div>'
    full, small = at(("00_진행 안내_전체판", ROOT.name)), at(("0_진행 안내", "최소판")); r = HDoc("", ""); docs.api_rule(r)
    api = next(v for (s, f), v in got.items() if f == "예시_쇼핑몰" and v.title == "API 명세서")
    fixed = {"문서흐름": flow, "그릴칸": lambda: '<div class="draw"></div>', "주소규칙": lambda: r.tables[0], "연결설정": lambda: full.codes[0], "서버차이": lambda: next(t for t in api.tables if "FastAPI" in t and "Spring Boot</th>" in t)}
    def part(n):     # 최소판 설계서 예시의 n번째 부분
        b = "".join(at(("1_프로젝트 설계서_예시(게시판)", "최소판")).b); x = re.split(r"(?=<h3>)", b)[n]
        return f'<div class="ex">작성 예시 - 프로젝트 설계서 (게시판)</div><div class="doc">{x}</div>'
    def fill(m):
        a = m[1].split(":")
        if a[0] in fixed: return fixed[a[0]]()
        if a[0] == "안내": return (full if a[1] == "전체판" else small).tables[int(a[2][1:])-1]
        if a[0] == "설계서": return part(int(a[2]))
        return readme(a[1]) if a[0] == "README" else doc(*a)
    md = (ROOT / "docs" / src).read_text(encoding="utf-8")
    chs = [(m[1], m[2]) for m in re.finditer(r"^# (.+?)\n(.*?)(?=^# \d+장|^# 부록|\Z)", md, re.M | re.S)]
    out = []
    for n, (t, txt) in enumerate(chs):
        h = re.sub(r"<p(?: class=\"?keep\"?)?>\{\{(.+?)\}\}</p>", fill, P.convert(txt, f"c{n}")); assert "{{" not in h, t
        for col, w in WIDE.items(): h = h.replace(f'<table><thead><tr><th style="text-align:left">{col}</th>', f'<table><colgroup>{"".join(f"<col style=width:{x}%>" for x in w)}</colgroup><thead><tr><th style="text-align:left">{col}</th>')
        h = h.replace("아래의 연결 설정을 넣고", ("4-2" if "최소판" in src else "6-2") + "의 연결 설정을 넣고")
        out.append((t, h))
    return out

def build(src, OUT, TITLE, name, sub, files, got):
    P.SHORT = TITLE; chs = chapters_html(src, got)
    css = P.CSS + CSS + (".toc a{padding-top:.75mm;padding-bottom:.75mm}.toc a.c{padding:1.6mm 0 1mm}" if "최소판" in src else "") + "@page cover{size:A4;margin:0}\n" + P.page_css("toc", "목차"); body = ""; heads = []
    for n, (t, h) in enumerate(chs):
        css += P.page_css(f"c{n}", t)
        heads.append((1, t)); heads += [(2, re.sub("<.*?>", "", x)) for x in re.findall(r"<h2>(.*?)</h2>", h)]
        body += f'<section style="page:c{n}"><h1 class="ch">{t}</h1>{h}</section>'
    k = iter(range(1, 999)); body = re.sub(r'<(h1 class="ch"|h2)>', lambda m: f'<{m[1]} id="h{next(k)}">', body)
    ctoc = "".join(f"<div><span>{t.split('. ')[0]}</span>{t.split('. ', 1)[1]}</div>" for t, _ in chs if t[0].isdigit()) + "<div><span></span>부록&nbsp; " + " · ".join(t.split(". ", 1)[1] for t, _ in chs if t.startswith("부록")) + "</div>"
    cover = f'<div class="cover"><div class="top"><div class="badge">학습 교안</div><h1>{name}</h1><p>{sub}</p></div><div class="ctoc"><b>차례</b>{ctoc}</div><div class="foot"><div>양식과 예시 : 함께 제공되는 {files}<br>React, FastAPI 또는 Spring Boot, MySQL 기준 · {DATE}</div><b>강사 {AUTHOR}</b></div></div>'
    pages = {}
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as d:
        for _ in range(2):     # 첫 번째에서 목차 링크가 가리키는 쪽을 읽고, 두 번째에서 쪽 번호를 넣는다
            toc = "".join(f'<a href="#h{i}"{" class=c" if lv == 1 else ""}><span>{t}</span><i>{"." * 150}</i><span>{pages.get(i, "000")}</span></a>' for i, (lv, t) in enumerate(heads, 1))
            f = Path(d) / "b.html"; f.write_text(f'<!doctype html><html lang="ko"><meta charset="utf-8"><title>{TITLE}</title><style>{css}</style>{cover}<section style="page:toc"><h1 class="ch">목차</h1><div class="toc">{toc}</div></section>{body}</html>', encoding="utf-8"); tmp = Path(d) / "o.pdf"
            subprocess.run([P.browser(), "--headless=new", "--disable-gpu", "--no-first-run", f"--user-data-dir={d}/u", "--allow-file-access-from-files", "--no-pdf-header-footer", f"--print-to-pdf={tmp}", f.as_uri()], capture_output=True, timeout=100, check=True)
            with fitz.open(tmp) as x: links = [l["page"]+1 for p in x for l in p.get_links() if l["kind"] in (fitz.LINK_GOTO, fitz.LINK_NAMED) and l.get("page", -1) >= 0]; total = len(x)
            assert len(links) == len(heads), (len(links), len(heads)); old, pages = pages, dict(enumerate(links, 1))
        assert old == pages
        with fitz.open(tmp) as x: x.set_toc([[lv, t, pages[i]] for i, (lv, t) in enumerate(heads, 1)]); x.save(OUT, garbage=3, deflate=True)
    print(OUT.name, f"{total}쪽 {OUT.stat().st_size//1024}KB", [(t[:8], pages[i]) for i, (lv, t) in enumerate(heads, 1) if lv == 1])
if __name__ == "__main__":
    got = collect()
    for b in BOOKS: build(*b, got)
