"""외부 라이브러리 없이 Word 파일을 만드는 작은 도구."""
import re, struct, zipfile
from xml.sax.saxutils import escape
NAVY, GRAY, W = "1F4E79", "7F7F7F", 9638   # W: 본문 폭(twip), A4에서 좌우 2cm
NS = ('xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
      'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
      'xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" '
      'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
      'xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture"')
HEAD = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'

def run(t, color=None, bold=False, mono=False):
    pr = ('<w:rFonts w:ascii="Consolas" w:hAnsi="Consolas"/>' if mono else "") + ("<w:b/>" if bold else "") \
         + (f'<w:color w:val="{color}"/>' if color else "")
    return f'<w:r>{"<w:rPr>"+pr+"</w:rPr>" if pr else ""}<w:t xml:space="preserve">{escape(t)}</w:t></w:r>'
def runs(t, color=None, bold=False):
    return "".join(run(s, color, bold or i % 2 == 1) for i, s in enumerate(re.split(r"\*\*", t)) if s)
def para(t, style=None, extra="", **k):
    pr = (f'<w:pStyle w:val="{style}"/>' if style else "") + extra
    return f'<w:p>{"<w:pPr>"+pr+"</w:pPr>" if pr else ""}{runs(t, **k)}</w:p>'

class Doc:
    def __init__(s, title, header):
        s.title, s.header, s.b, s.media = title, header, [], []
    def h(s, t, lv=1): s.b.append(para(t, f"Heading{lv}"))
    def p(s, t, keep=False, **k): s.b.append(para(t, extra="<w:keepNext/>" if keep else "", **k))
    def guide(s, t): s.b.append(para("**작성 방법** " + t, "Guide"))
    def ul(s, items): s.b += [para(t, "ListBullet") for t in items]
    def code(s, t): s.b += [f'<w:p><w:pPr><w:pStyle w:val="Code"/></w:pPr>{run(l, mono=True)}</w:p>' for l in t.split("\n")]
    def gap(s): s.b.append('<w:p><w:pPr><w:spacing w:before="0" w:after="0" w:line="160" w:lineRule="exact"/></w:pPr></w:p>')
    def table(s, widths, head, rows, hint=False, height=0, labels=()):
        tot = sum(widths); ws = [round(W * w / tot) for w in widths]; ws[-1] += W - sum(ws)
        whole = len(rows) <= 6      # 짧은 표는 쪽이 나뉘지 않게 한다
        def cell(t, w, fill=None, keep=False, **k):
            fill = f'<w:shd w:val="clear" w:color="auto" w:fill="{fill}"/>' if fill else ""
            ps = "".join(para(x, "Cell", "<w:keepNext/>" if keep else "", **k) for x in str(t).split("\n"))
            return f'<w:tc><w:tcPr><w:tcW w:w="{w}" w:type="dxa"/>{fill}<w:vAlign w:val="center"/></w:tcPr>{ps}</w:tc>'
        x = ('<w:tbl><w:tblPr><w:tblW w:w="%d" w:type="dxa"/><w:tblBorders>' % W + "".join(
             f'<w:{e} w:val="single" w:sz="4" w:space="0" w:color="BFC9D4"/>' for e in ("top","left","bottom","right","insideH","insideV"))
             + '</w:tblBorders><w:tblLayout w:type="fixed"/><w:tblCellMar><w:top w:w="50" w:type="dxa"/><w:left w:w="100" w:type="dxa"/>'
             '<w:bottom w:w="50" w:type="dxa"/><w:right w:w="100" w:type="dxa"/></w:tblCellMar></w:tblPr><w:tblGrid>'
             + "".join(f'<w:gridCol w:w="{w}"/>' for w in ws) + "</w:tblGrid>")
        if head:
            x += '<w:tr><w:trPr><w:cantSplit/><w:tblHeader/></w:trPr>' + "".join(cell(t, w, NAVY, True, color="FFFFFF", bold=True) for t, w in zip(head, ws)) + "</w:tr>"
        for i, r in enumerate(rows):
            assert len(r) == len(ws), (s.title, r)
            h = f'<w:trHeight w:val="{height}" w:hRule="atLeast"/>' if height else ""
            g = GRAY if hint and i == 0 else None; kp = i < len(rows) - 1 and (whole or i == 0)
            x += f'<w:tr><w:trPr><w:cantSplit/>{h}</w:trPr>' + "".join(
                cell(t, w, "EAF1F8", kp, bold=True) if j in labels else cell(t, w, None, kp, color=g) for j, (t, w) in enumerate(zip(r, ws))) + "</w:tr>"
        s.b.append(x + "</w:tbl>"); s.gap()
    def img(s, path, cm, alt, keep=False):
        d = open(path, "rb").read(); w, h = struct.unpack(">II", d[16:24])
        s.media.append(d); n = len(s.media); cx = int(cm * 360000); cy = int(cx * h / w); a = escape(alt, {'"': "&quot;"})
        s.b.append(f'<w:p><w:pPr>{"<w:keepNext/>" if keep else ""}<w:spacing w:before="60" w:after="120"/><w:jc w:val="center"/></w:pPr><w:r><w:drawing><wp:inline distT="0" distB="0" distL="0" distR="0">'
          f'<wp:extent cx="{cx}" cy="{cy}"/><wp:docPr id="{n}" name="그림 {n}" descr="{a}"/><a:graphic><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">'
          f'<pic:pic><pic:nvPicPr><pic:cNvPr id="{n}" name="img{n}.png"/><pic:cNvPicPr/></pic:nvPicPr><pic:blipFill><a:blip r:embed="rIdi{n}"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill>'
          f'<pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr></pic:pic></a:graphicData></a:graphic></wp:inline></w:drawing></w:r></w:p>')
    def save(s, path):
        s.b[-1] = s.b[-1].replace('w:line="160"', 'w:line="20"')   # 끝에 빈 쪽이 생기지 않게 한다
        def st(i, name, ppr="", rpr="", based="Normal", ui=""):
            b = f'<w:basedOn w:val="{based}"/>' if based else ""
            return f'<w:style w:type="paragraph" {"w:default=%s1%s " % (chr(34),chr(34)) if i=="Normal" else ""}w:styleId="{i}"><w:name w:val="{name}"/>{b}<w:qFormat/><w:pPr>{ppr}</w:pPr><w:rPr>{rpr}</w:rPr></w:style>'
        sp = lambda b, a, l=276: f'<w:spacing w:before="{b}" w:after="{a}" w:line="{l}" w:lineRule="auto"/>'
        sz = lambda n: f'<w:sz w:val="{n}"/><w:szCs w:val="{n}"/>'
        styles = (HEAD + f'<w:styles {NS}><w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="맑은 고딕" w:hAnsi="맑은 고딕" w:eastAsia="맑은 고딕" w:cs="맑은 고딕"/>{sz(21)}<w:lang w:val="en-US" w:eastAsia="ko-KR"/></w:rPr></w:rPrDefault></w:docDefaults>'
          + st("Normal", "Normal", '<w:autoSpaceDE w:val="0"/><w:autoSpaceDN w:val="0"/>' + sp(0, 100), based="")
          + st("Title", "Title", sp(0, 160), f'<w:b/><w:color w:val="{NAVY}"/>{sz(40)}')
          + st("Heading1", "heading 1", "<w:keepNext/>" + sp(280, 100) + '<w:outlineLvl w:val="0"/>', f'<w:b/><w:color w:val="{NAVY}"/>{sz(28)}')
          + st("Heading2", "heading 2", "<w:keepNext/>" + sp(200, 80) + '<w:outlineLvl w:val="1"/>', f'<w:b/><w:color w:val="2E75B6"/>{sz(23)}')
          + st("Guide", "Guide", '<w:keepNext/><w:pBdr><w:left w:val="single" w:sz="24" w:space="8" w:color="E08A00"/></w:pBdr><w:shd w:val="clear" w:color="auto" w:fill="FFF6E5"/>' + sp(40, 140) + '<w:ind w:left="200"/>', sz(19))
          + st("Cell", "Cell", sp(0, 0, 252), sz(19))
          + st("Code", "Code", '<w:keepLines/><w:shd w:val="clear" w:color="auto" w:fill="F3F5F8"/>' + sp(0, 0, 252), sz(18))
          + st("ListBullet", "List Bullet", '<w:numPr><w:ilvl w:val="0"/><w:numId w:val="1"/></w:numPr>' + sp(0, 50) + '<w:ind w:left="400" w:hanging="240"/>')
          + st("Header", "header", '<w:tabs><w:tab w:val="right" w:pos="%d"/></w:tabs>' % W, f'<w:color w:val="595959"/>{sz(16)}') + "</w:styles>")
        num = HEAD + f'<w:numbering {NS}><w:abstractNum w:abstractNumId="0"><w:lvl w:ilvl="0"><w:start w:val="1"/><w:numFmt w:val="bullet"/><w:lvlText w:val="•"/><w:lvlJc w:val="left"/></w:lvl></w:abstractNum><w:num w:numId="1"><w:abstractNumId w:val="0"/></w:num></w:numbering>'
        hdr = HEAD + f'<w:hdr {NS}><w:p><w:pPr><w:pStyle w:val="Header"/></w:pPr>{run(s.header)}<w:r><w:tab/></w:r>{run(s.title)}</w:p></w:hdr>'
        ftr = HEAD + f'<w:ftr {NS}><w:p><w:pPr><w:pStyle w:val="Header"/><w:jc w:val="center"/></w:pPr><w:fldSimple w:instr=" PAGE "><w:r><w:t>1</w:t></w:r></w:fldSimple></w:p></w:ftr>'
        sect = '<w:sectPr><w:headerReference w:type="default" r:id="rId3"/><w:footerReference w:type="default" r:id="rId4"/><w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="1247" w:right="1134" w:bottom="1134" w:left="1134" w:header="567" w:footer="510" w:gutter="0"/></w:sectPr>'
        body = HEAD + f'<w:document {NS}><w:body>{para(s.title, "Title")}{"".join(s.b)}{sect}</w:body></w:document>'
        R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"; P = "http://schemas.openxmlformats.org/package/2006"
        M = "application/vnd.openxmlformats-officedocument.wordprocessingml."
        rel = "".join(f'<Relationship Id="{i}" Type="{R}/{t}" Target="{f}"/>' for i, t, f in
              [("rId1","styles","styles.xml"),("rId2","numbering","numbering.xml"),("rId3","header","header1.xml"),("rId4","footer","footer1.xml")]
              + [(f"rIdi{i}","image",f"media/img{i}.png") for i in range(1, len(s.media)+1)])
        with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
            z.writestr("[Content_Types].xml", HEAD + f'<Types xmlns="{P}/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Default Extension="png" ContentType="image/png"/><Override PartName="/word/document.xml" ContentType="{M}document.main+xml"/>'
              + "".join(f'<Override PartName="/word/{f}.xml" ContentType="{M}{t}+xml"/>' for f, t in [("styles","styles"),("numbering","numbering"),("header1","header"),("footer1","footer")]) + "</Types>")
            z.writestr("_rels/.rels", HEAD + f'<Relationships xmlns="{P}/relationships"><Relationship Id="rId1" Type="{R}/officeDocument" Target="word/document.xml"/></Relationships>')
            z.writestr("word/_rels/document.xml.rels", HEAD + f'<Relationships xmlns="{P}/relationships">{rel}</Relationships>')
            for n, c in [("document", body), ("styles", styles), ("numbering", num), ("header1", hdr), ("footer1", ftr)]: z.writestr(f"word/{n}.xml", c)
            for i, d in enumerate(s.media, 1): z.writestr(f"word/media/img{i}.png", d)
