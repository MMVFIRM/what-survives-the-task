from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics as pm
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from xml.sax.saxutils import escape
from pathlib import Path
for name,path in [('body','lora/Lora_400Regular'),('title','lora/Lora_700Bold'),('sans','inter/Inter_400Regular'),('bold','inter/Inter_700Bold'),('math','dejavu/DejaVuSans')]:
 p=Path('/usr/share/fonts/truetype/artifacts/'+path+'.ttf')
 if not p.exists():p=Path('/usr/share/fonts/truetype/dejavu/DejaVu'+('Serif' if name in ['title','body'] else 'Sans')+('-Bold' if name in ['bold','title'] else '')+'.ttf')
 pm.registerFont(TTFont(name,str(p)))
navy='#122e46';teal='#006e67';ink='#203646';gray='#43596e'
c=Canvas('What_Survives_the_Task.pdf',pagesize=(612,792))
c.setTitle("What survives the task? Learning rules, testing them and choosing how to learn")
c.setAuthor('Richard A. Aragon')
def txt(x,y,t,s=9,f='sans',cl=gray,right=False):
 c.setFillColor(HexColor(cl));c.setFont(f,s);(c.drawRightString if right else c.drawString)(x,y,t)
def par(t,size,lead,font,col,gap=8):
 global y
 if any(ord(v) not in pm.getFont(font).face.charWidths for v in t):font='math'
 p=Paragraph(escape(t),ParagraphStyle('p',fontName=font,fontSize=size,textColor=HexColor(col),leading=lead))
 h=p.wrap(506,790)[1];y-=h;p.drawOn(c,53,y);y-=gap
def table(t):
 global y
 rows=[[x.strip() for x in s.strip('|').split('|')] for s in t.splitlines() if not s.startswith('|---')]
 w=[max(pm.stringWidth(x,'bold',8.8) for x in a)+15 for a in zip(*rows)]
 assert sum(w)<506,w
 w[0]+=506-sum(w)
 for i,row in enumerate(rows):
  y-=20;c.setFillColor(HexColor(navy if i==0 else '#e9f2f3' if i%2 else '#f6f8fa'));c.rect(53,y,506,20,stroke=0,fill=1)
  x=53
  for j,v in enumerate(row):
   txt(x+w[j]-7 if j else x+7,y+6,v,8.8,'bold' if not i or v.startswith('Final learner') else 'sans',ink if i else '#ffffff',j>0);x+=w[j]
 y-=8
pages=Path('What_Survives_the_Task.md').read_text().strip().split('\n---\n')
for i,page in enumerate(pages,1):
 txt(53,755,'WHAT SURVIVES THE TASK?',8.4,'bold',teal)
 txt(559,755,'RICHARD A. ARAGON     ·     MMV FIRM',8.1,'bold',gray,True)
 c.setStrokeColor(HexColor('#aac4ca'));c.line(53,743,559,743);c.line(53,49,559,49)
 txt(53,31,'MMV Firm     /     Research manuscript                                            18 December 2026',8)
 txt(559,31,f'{i:02}    /    {len(pages):02}',9,'bold',teal,True)
 y=728
 for t in page.strip().split('\n\n'):
  if t.startswith('# '):
   c.bookmarkHorizontalAbsolute(t, y+6);c.addOutlineEntry(t[2:],t);par(t[2:],28 if t.startswith("# What") else 19,33 if t.startswith("# What") else 23,'title',navy,14)
  elif t.startswith('## '):par(t[3:],12.3,15.2,'bold',teal,6)
  elif t.startswith('**'):par(t.strip('*'),14 if i==1 else 11,18 if i==1 else 15,'bold',navy,12)
  elif t.startswith('= '):
   y-=26;c.setFillColor(HexColor('#edf5f5'));c.rect(53,y,506,26,stroke=0,fill=1);txt(63,y+9,t[2:],10.2,'math',teal);y-=10
  elif t.startswith('> '):par(t[2:],9.2,12.1,'sans',gray)
  elif t.startswith('!['):
   img=t.split('](')[1][:-1];h=175 if i==13 else 188;y-=h;c.drawImage(img,53,y,506,h,preserveAspectRatio=True);y-=6
  elif t.startswith('|'):table(t)
  elif t.startswith('Richard A.'):par(t,9.1,13,'sans',teal,16)
  elif i==19:
   import re
   pattern=r'(doi.org/[^ ]+|proceedings[^ ]+html)'
   if re.search(pattern,t):
    u=re.search(pattern,t).group()
    words=t.split(u)[0]
    par(words,10.1,13.3,'sans',ink,1)
    label=u if len(u)<75 else 'Conference proceedings · NeurIPS 2017'
    y-=11;txt(53,y,label,9,'sans',teal)
    c.linkURL('https://'+u,(53,y-2,53+pm.stringWidth(label,'sans',9),y+10),relative=0)
    y-=9
   else:par(t,10.1,13.6,'sans',ink,8)
  else:par(t,10.7,14.9,'body',ink)
 print(i,round(y));c.showPage()
c.save()
