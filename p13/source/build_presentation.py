"""Rebuild the P13 deck from verified repository evidence and local screenshots."""
from pathlib import Path
from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "Team 08 - Score Companion.pptx"
ASSETS = ROOT / "assets" / "screenshots"
SCREEN = ROOT / "assets" / "screenshots" / "deck-crops"
SCREEN.mkdir(exist_ok=True)

INK = RGBColor(52, 40, 64)
VIOLET = RGBColor(104, 54, 189)
MUTED = RGBColor(93, 83, 105)
CREAM = RGBColor(255, 253, 250)
LAV = RGBColor(248, 244, 255)
PALE = RGBColor(238, 229, 250)
LIME = RGBColor(228, 246, 163)
GREEN = RGBColor(34, 98, 62)
LINE = RGBColor(219, 210, 231)

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
blank = prs.slide_layouts[6]

def rect(slide, x, y, w, h, fill, line=None, radius=False):
    shp = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE,
                                  Inches(x), Inches(y), Inches(w), Inches(h))
    shp.fill.solid(); shp.fill.fore_color.rgb = fill
    shp.line.fill.background() if line is None else None
    if line is not None: shp.line.color.rgb = line
    if radius:
        try: shp.adjustments[0] = 0.14
        except Exception: pass
    return shp

def txt(slide, value, x, y, w, h, size=24, color=INK, bold=False, font="Aptos", align=None):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame; tf.clear(); tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.02)
    tf.margin_top = tf.margin_bottom = Inches(0.01)
    p = tf.paragraphs[0]; p.text = value
    if align is not None: p.alignment = align
    p.space_before = p.space_after = Pt(0)
    for run in p.runs:
        run.font.name = font; run.font.size = Pt(size); run.font.bold = bold; run.font.color.rgb = color
    return box

def line(slide, x1, y1, x2, y2, color=LINE, width=1.5):
    s = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    s.line.color.rgb = color; s.line.width = Pt(width)
    return s

def new(title=None, number=None, background=CREAM):
    slide = prs.slides.add_slide(blank)
    slide.background.fill.solid(); slide.background.fill.fore_color.rgb = background
    if title:
        txt(slide, title, .58, .34, 12.1, .62, 32, INK, True, "Georgia")
    if number is not None:
        txt(slide, f"{number:02d} / 08", 11.9, 7.10, .85, .2, 10, MUTED, align=PP_ALIGN.RIGHT)
    return slide

def crop(source, name, box):
    with Image.open(ASSETS / source) as im:
        im.crop(box).save(SCREEN / name)
    return SCREEN / name

def photo(slide, path, x, y, w, h):
    slide.shapes.add_picture(str(path), Inches(x), Inches(y), width=Inches(w), height=Inches(h))
    frame = rect(slide, x, y, w, h, CREAM, LINE)
    frame.fill.background()

def label(slide, n, text, x, y, w):
    txt(slide, f"{n}. {text}", x, y, w, .34, 15, VIOLET, True)

def notes(slide, text):
    try:
        slide.notes_slide.notes_text_frame.text = text
    except Exception:
        pass

# 1: Cover
s = new(background=INK)
txt(s, "♫", .72, .65, 1.15, 1.1, 70, LIME, font="Georgia")
txt(s, "Score Companion", .70, 1.75, 11.8, 1.0, 54, CREAM, True, "Georgia")
txt(s, "A measure to remember. A place to practice.", .75, 2.9, 11.2, .55, 25, LIME)
line(s, .75, 4.12, 12.55, 4.12, PALE, 1.8)
txt(s, "TEAM 08  •  CMPS 453", .75, 4.43, 7, .4, 16, PALE, True)
txt(s, "Ankit Joshi    Jonathan Dempsey    Logan Broussard    Matthew Pisani", .75, 5.02, 11.9, .52, 21, CREAM)
notes(s, "Team member introductions only. Product story starts on the next slide.")

# 2: Idea
s = new("The idea", 2, LAV)
rows = [
    ("FOR WHOM", "Ensemble musicians preparing a difficult passage after rehearsal feedback."),
    ("THE PROBLEM", "A fast restart can leave no time to write the correction or find it later."),
    ("HOW", "Score Companion saves a note on the measure and brings it back in Practice Review."),
]
for i,(head,body) in enumerate(rows):
    yy = 1.36 + i*1.69
    txt(s, head, .73, yy, 2.15, .34, 17, VIOLET, True)
    txt(s, body, 2.95, yy-.12, 9.5, 1.18, 28, INK, font="Georgia")
    if i<2: line(s, .72, yy+1.26, 12.53, yy+1.26)
notes(s, "Interview 7 documents the rehearsal timing problem. The current app saves measure-linked practice records and notes.")

# 3: Screenshots of real app
s = new("The product: save the measure, return to it", 3)
crops = [
    crop("01-library.png", "01-library-crop.png", (150, 400, 2010, 1000)),
    crop("02-reader.png", "02-reader-crop.png", (0, 275, 2160, 1000)),
    crop("03-marker.png", "03-marker-crop.png", (170, 390, 1990, 980)),
    crop("05-practiced.png", "05-practiced-crop.png", (160, 480, 2000, 1060)),
]
items = [
    (1,"Add a score",.62,1.35), (2,"Open a measure",6.83,1.35),
    (3,"Save a note",.62,4.15), (4,"Review and mark practiced",6.83,4.15),
]
for (n,caption,x,y),p in zip(items,crops):
    label(s,n,caption,x,y,5.85)
    photo(s,p,x,y+.4,5.82,2.25)
highlight=rect(s,3.02,5.76,.77,.36,CREAM,VIOLET,True)
highlight.fill.background()
highlight.line.width=Pt(2.3)
txt(s, "Usability change: the unclear star became a labeled “Save for practice” action.",
    .68, 6.93, 11.9, .32, 15, VIOLET, True)
notes(s, "All four images come from the current local app at 1440×900. P8 participants did not understand the unlabeled star and got lost after saving. The current UI labels the action.")

# 4: Customer and market
s = new("A correction can disappear between repetitions", 4, LAV)
txt(s, "“Often we don’t have enough time to pick up our pencils, write it down, and get ready to play again.”",
    .70, 1.38, 7.2, 2.15, 30, INK, font="Georgia")
txt(s, "Interview 7 · marching band section leader", .72, 3.69, 6.7, .35, 15, MUTED)
line(s, 8.18, 1.34, 8.18, 6.36, LINE, 2)
txt(s, "~8 million", 8.55, 1.53, 4.15, 1.02, 48, VIOLET, True, "Georgia")
txt(s, "U.S. adults played an instrument with others in 2022", 8.57, 2.72, 4.1, 1.13, 23, INK)
txt(s, "Basis: 3.0% NEA survey × about 259M adults (Census).", 8.57, 4.31, 4.05, .75, 16, MUTED)
txt(s, "Broad pool, not a buyer count. Sheet music use and rehearsal note needs are unknown.",
    8.57, 5.45, 4.05, .75, 16, INK)
txt(s, "Sources: P4 Interview 7; NEA 2022 SPPA; U.S. Census 2022 population estimate.",
    .72, 6.89, 11.9, .27, 12, MUTED)
notes(s, "NEA Arts Participation Patterns in 2022 p. 12, 3.0% of adults played an instrument with one or more partners, a band, orchestra, or music group. Census 2022 population 333,287,557 and 22.2% under 18 imply 259,293,719 adults, times 3% = 7,778,812. Estimate is a broad pool, not addressable market.")

# 5: System
s = new("The system", 5)
txt(s, "A saved practice note follows an owner and a measure", .64, 1.05, 11.7, .43, 19, MUTED)
nodes = [("Browser",.7),("Firebase Hosting",3.22),("Django on Cloud Run",6.06),("Private data",9.41)]
for title,x in nodes:
    rect(s,x,1.77,2.25 if x<9 else 3.18,1.05,PALE,LINE,True)
    txt(s,title,x+.12,2.06,2.05 if x<9 else 2.93,.48,19,INK,True,align=PP_ALIGN.CENTER)
for x in [3.0,5.89,9.19]:
    line(s,x,2.30,x+.27,2.30,VIOLET,2.5)
    txt(s,"›",x+.08,2.13,.28,.35,25,VIOLET,True)
txt(s,"save measure + note",.9,2.93,2.25,.29,12,MUTED)
txt(s,"/api rewrite",3.66,2.93,2.25,.29,12,MUTED)
txt(s,"owner check",6.61,2.93,2.25,.29,12,MUTED)
txt(s,"Firestore + private GCS",9.5,2.93,3.2,.29,12,MUTED)
txt(s,"DATA MODEL",.72,3.56,2.0,.30,15,VIOLET,True)
for title,sub,x,w in [("Score","owner · source",.72,3.0),("Passage","score · section · measure",4.24,3.78),("PracticeMark","owner · passage · note · practiced",8.53,4.07)]:
    rect(s,x,4.03,w,1.03,CREAM,LINE,True)
    txt(s,title,x+.14,4.17,w-.25,.34,20,INK,True)
    txt(s,sub,x+.14,4.54,w-.24,.30,13,MUTED)
for x in [3.79,8.10]:
    line(s,x,4.54,x+.36,4.54,VIOLET,2)
    txt(s,"›",x+.14,4.36,.3,.35,24,VIOLET)
txt(s,"1 score has many passages; one passage can have one practice mark per owner.",
    .72,5.32,11.9,.39,17,INK)
line(s,.72,5.90,12.61,5.90)
txt(s,"STACK  React / Vite  ·  Django / Audiveris  ·  Firestore Datastore mode  ·  GCS  ·  GitLab CI",.72,6.04,11.95,.40,14,MUTED,True)
url="https://music-companion-513717.web.app"
box=txt(s,url,.72,6.54,11.9,.40,18,VIOLET,True)
try: box.click_action.hyperlink.address=url
except Exception: pass
notes(s, "Story to explain: production identity uses verified Google ID token and a hashed subject as owner key. Score, Passage and PracticeMark access is owner checked. Firebase rewrites short API calls; a signed owner-and-score ticket permits long recognition directly on Cloud Run. Data model from backend/scoreapi/models.py and architecture.md.")

# 6: Learning
s = new("What we learned", 6, LAV)
learn = [
    ("WHAT WAS NEW · ANKIT", "I can now trace a deployed request from Google sign-in through a private score record and verify the live release."),
    ("ASSUMPTION THAT BROKE · LOGAN", "Completing the prototype task did not mean the path was clear: a tester missed the star and returned to the library."),
    ("WHAT WE WOULD DROP · MATTHEW", "I would drop the browser-only marker handoff, because review could not reliably share its saved state until we moved it to the API."),
]
for i,(head,body) in enumerate(learn):
    yy=1.34+i*1.75
    txt(s,head,.75,yy,11.6,.35,16,VIOLET,True)
    txt(s,body,.75,yy+.45,11.5,1.0,25,INK,font="Georgia")
    if i<2: line(s,.75,yy+1.55,12.55,yy+1.55)
notes(s, "These are proposed first-person reflections inferred from documented work. Ankit, Logan and Matthew must approve the wording before presenting. Evidence: P11 team contributions, P8 session record, P9 marker note, P10 integrated report.")

# 7: AI
s = new("How we used AI", 7)
txt(s,"WHERE IT HELPED",.74,1.33,4.7,.36,18,VIOLET,True)
txt(s,"AI helped organize the P10 integration plan and surfaced API handoff gaps.",
    .74,1.84,11.7,1.08,30,INK,font="Georgia")
line(s,.74,3.31,12.52,3.31)
txt(s,"WHERE WE TOOK IT BACK",.74,3.65,6.7,.36,18,VIOLET,True)
txt(s,"We corrected a uniqueness error into the intended validation response and added a two-user isolation test.",
    .74,4.14,11.7,1.2,29,INK,font="Georgia")
rect(s,.73,6.25,11.86,.61,LIME,None,True)
txt(s,"NEXT: test first-use comprehension of marking and review with new musicians.",
    1.00,6.39,11.2,.33,17,INK,True)
notes(s, "P10 integrated MVP report, AI usage section. Human owners retain responsibility for correctness, user understanding, access control and release verification. Next-step priority follows P8 user-testing report.")

# 8: Closing
s = new(background=INK)
txt(s,"Questions",.66,2.58,12.0,1.05,60,CREAM,True,"Georgia",PP_ALIGN.CENTER)
url="https://music-companion-513717.web.app"
box=txt(s,url,1.42,4.43,10.5,.54,23,LIME,False,align=PP_ALIGN.CENTER)
try: box.click_action.hyperlink.address=url
except Exception: pass

assert len(prs.slides)==8
prs.save(OUT)
print(OUT)
