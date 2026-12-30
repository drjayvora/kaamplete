"""Original illustrations for the articles, drawn in code with the Kaamplete palette."""
B,S,P,K,W,G,L,M='#0071e3','#d9e9ff','#eaf3ff','#1d1d1f','#fff','#e2e2e7','#a9d0ff','#f5f5f7'
def r(x,y,w,h,f=W,rx=20,o=''):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" {o}/>'
def c(x,y,q,f=B,o=''):return f'<circle cx="{x}" cy="{y}" r="{q}" fill="{f}" {o}/>'
def ln(d,s=B,w=10,o=''):return f'<path d="{d}" fill="none" stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {o}/>'
def tick(x,y,z=1,s=B,w=11):return f'<g transform="translate({x} {y}) scale({z})">'+ln('M-17 1L-6 12L17 -18',s,w)+'</g>'
def bt(x,y,q=46,f=B,s=W):return c(x,y,q,f)+tick(x,y+2,q/40,s)
def card(x,y,w,h,f=W,rx=22,o=''):return r(x,y+16,w,h,'#003a7a',rx,'opacity=".08"')+r(x,y,w,h,f,rx,o)
def rows(x,y,w,n,gap=30,f=G,h=12,ws=(1,.8,.92,.6)):return ''.join(r(x,y+i*gap,w*ws[i%len(ws)],h,f,h/2) for i in range(n))
def doc(x,y,w=170,h=220,f=W,n=4,l=G):return card(x,y,w,h,f,18)+r(x+24,y+28,w*.42,14,B if f==W else W,7)+rows(x+24,y+66,w-48,n,30,l)
def per(x,y,z=1,f=K,b=B):return f'<g transform="translate({x} {y}) scale({z})">'+c(0,-46,34,f)+f'<path d="M-62 62C-62 12-34 -2 0 -2S62 12 62 62Z" fill="{b}"/></g>'
def g(t,*a):return f'<g transform="{t}">'+''.join(a)+'</g>'
def bub(x,y,w,h,f=W,left=True):
    t=f'M{x+30} {y+h-4}v40l44-40z' if left else f'M{x+w-30} {y+h-4}v40l-44-40z'
    return r(x,y,w,h,f,34)+f'<path d="{t}" fill="{f}"/>'
C={}
C['business-process-automation-explained']=(S,g('rotate(-9 230 200)',doc(150,90))+g('rotate(6 260 440)',doc(180,350,170,200))+g('rotate(-4 400 330)',doc(330,220,150,190))
 +ln('M520 200C640 200 610 338 730 338M520 338H730M520 470C640 470 610 338 730 338',B,9)+card(800,250,250,250,L,26)+card(780,225,250,250,'#c4dfff',26)+card(760,200,250,250,W,26)+bt(885,325,76))
C['which-process-to-automate-first']=(M,''.join(card(x,y,220,150,W)+rows(x+28,y+38,150,3,32) for x,y in((250,90),(250,270),(250,450),(490,270),(490,450),(730,450)))
 +r(490,90,460,150,G,22)+r(730,270,220,150,G,22)+g('rotate(5 730 170)',card(560,60,330,210,B,28)+r(600,105,130,18,W,9)+rows(600,150,170,2,36,'#8cc4ff',14)+bt(815,165,46,W,B)))
C['ai-assistant-vs-chatbot']=(P,bub(110,200,330,200,G)+''.join(c(205+i*70,300,16,'#8e8e93') for i in range(3))
 +bub(560,130,420,250,B,False)+rows(605,180,300,3,42,'#8cc4ff',16,(1,.86,.6))+c(935,335,0)+doc(1010,70,130,160,W,2)+doc(1010,265,130,160,W,2)+ln('M980 200H1010M980 320H1010',B,8)
 +card(610,470,390,110,W,30)+r(650,515,210,16,G,8)+bt(945,525,34))
import math
dots=''.join(c(110+(i*53)%330,120+(i*97)%440,11+(i%3)*4,L if i%3 else B) for i in range(46))
up=''.join(c(790+i*42,500-i*i*4.6+((j*61)%90)-40,11+(j%3)*4,B if (i+j)%3 else L) for i in range(9) for j in range(3))
C['what-281-firms-taught-me-about-ai']=(S,dots+card(505,190,220,300,W,34)+tick(615,340,3.1,B,11)+ln('M455 340H490M740 340H775',B,10)+up)
grid=''.join(r(130+i*106,130+j*72,98,64,W,8) for i in range(5) for j in range(6))
C['when-spreadsheets-stop-working']=(M,r(114,114,552,456,G,22)+grid+''.join(r(130,130+j*72,98,64,S,8) for j in range(6))+r(342,274,98,64,K,8)+ln('M372 262l22 34-20 14 24 40',W,7)
 +ln('M700 340H790M765 312l28 28-28 28',B,10)+''.join(card(850+(i%2)*130,210+(i//2)*130,116,116,f,22) for i,f in enumerate((B,W,W,L)))+tick(908,268,1.5,W)+tick(1038,398,1.5,W))
def cube(x,y,s,a,b,d):
    h=s*.5;return f'<path d="M{x} {y-s}L{x+s*.87} {y-h}L{x} {y}L{x-s*.87} {y-h}Z" fill="{a}"/><path d="M{x-s*.87} {y-h}L{x} {y}V{y+s}L{x-s*.87} {y+h}Z" fill="{b}"/><path d="M{x+s*.87} {y-h}L{x} {y}V{y+s}L{x+s*.87} {y+h}Z" fill="{d}"/>'
big=cube(820,350,210,'#8cc4ff',B,'#005bb8')
C['erp-implementation-checklist']=(S,cube(200,180,80,W,L,'#8cc4ff')+cube(390,300,80,W,L,'#8cc4ff')+cube(200,420,80,W,L,'#8cc4ff')+cube(390,530,80,W,L,'#8cc4ff')
 +ln('M500 350H590M565 322l28 28-28 28',B,10)+big+g('matrix(.87 .5 0 1 730 398)',ln('M-34 10L-10 34L38 -26',W,18)))
C['why-leads-go-cold']=(M,''.join(bub(90+i*200,240,170,130,f)+rows(120+i*200,280,110,2,34,k,12) for i,(f,k) in enumerate(((B,'#8cc4ff'),('#5aa6f0','#b5d8fb'),(L,W),(G,W),('#ececf0',W))))
 +ln('M140 500H860',G,10)+c(140,500,20)+c(340,500,14,'#5aa6f0')+c(540,500,14,L)+c(740,500,14,G)+g('rotate(-7 1010 180)',card(900,90,210,170,W,30)+bt(1005,175,50)))
C['invoice-approval-automation']=(S,ln('M60 440H1140',W,14)+doc(110,200,150,200,W,3)+doc(300,200,150,200,W,3)+r(560,110,34,330,K,17)+r(760,110,34,330,K,17)+r(560,110,234,34,K,17)+bt(677,250,52)
 +doc(890,200,150,200,W,3)+bt(965,340,26)+g('rotate(8 480 560)',card(400,500,190,120,B,20)+r(428,530,80,14,W,7)+rows(428,562,130,2,24,'#8cc4ff',10))+ln('M677 460V560H620M640 540l-22 20 22 20',B,9))
cal=''.join(c(170+(i%7)*62,215+(i//7)*68,20,G if i%7==6 else (L if i in(9,10,18) else B)) for i in range(28))
C['hr-and-payroll-automation']=(P,card(110,100,500,440,W,30)+r(140,130,170,20,K,10)+cal+ln('M655 320H745M718 292l28 28-28 28',B,10)+card(800,110,290,420,W,28)+per(945,250,1)+rows(850,345,190,3,34)+r(800,455,290,75,B,28)+r(800,455,290,30,B,0)+tick(945,494,1.1,W))
C['elearning-portal-for-staff-training']=(S,''.join(card(90+i*190,430-i*85,170,200+i*85,W if i<4 else B,20) for i in range(5))+f'<path d="M150 480l50 30-50 30z" fill="{B}"/>'+rows(310,395,110,3,34)
 +''.join(c(520+0*i,330+i*46,13,B if i==1 else G)+r(546,324+i*46,60,12,G,6) for i in range(3))+per(745,290,.75)+card(845,40,220,170,W,20)+c(955,115,46,B)+tick(955,117,1.2,W)+f'<path d="M930 155l-8 50 33-18 33 18-8-50z" fill="{B}"/>')
C['manuals-into-training-with-ai']=(M,card(110,160,330,370,K,18)+r(150,160,300,350,W,12)+rows(190,210,210,8,36)+r(190,210,90,14,B,7)+ln('M500 340C580 340 560 170 650 170M500 340H650M500 340C580 340 560 520 650 520',B,9)
 +card(690,70,370,180,B,26)+c(875,160,46,W)+f'<path d="M860 134l42 26-42 26z" fill="{B}"/>'+card(690,275,370,140,W,26)+c(745,320,15,B)+r(775,312,220,16,G,8)+c(745,370,15,G)+r(775,362,180,16,G,8)+card(690,440,370,150,W,26)+rows(730,480,230,3,30)+bt(1000,515,34))
env=lambda x,y,a,f=W,s=L:g(f'rotate({a} {x} {y})',r(x-90,y-58,180,116,f,14),ln(f'M{x-72} {y-38}L{x} {y+14}L{x+72} {y-38}',s,8))
C['helpdesk-vs-shared-inbox']=(P,env(210,200,-14,W)+env(370,270,11,W)+env(190,360,7,W)+env(350,440,-9,W)+env(280,310,-3,B,W)+env(250,520,4,W)+ln('M530 340H620M593 312l28 28-28 28',B,10)
 +''.join(card(700,110+i*120,390,98,W,22)+c(755,159+i*120,24,[B,K,'#5aa6f0',L][i])+r(800,140+i*120,150,14,G,7)+r(800,168+i*120,100,12,G,6)+(tick(1040,160+i*120,1.1) if i<3 else r(1005,148+i*120,60,22,S,11)) for i in range(4)))
C['dashboards-that-get-used']=(S,g('translate(80 190) scale(.62)',card(0,0,560,440,W,30),''.join(c(90+i*130,100,44,G)+c(90+i*130,100,22,W) for i in range(4)),''.join(r(40+i*62,360-h,34,h,'#d2d2d7',6) for i,h in enumerate((60,120,40,150,90,70,130,50))),ln('M40 220l80-40 70 60 90-70 80 40 70-60 80 50','#d2d2d7',8))
 +card(510,90,600,480,W,36)+r(555,135,190,22,K,11)+r(555,172,120,14,G,7)+''.join(r(560+i*84,500-h,54,h,B if i==5 else L,12) for i,h in enumerate((130,170,150,205,185,270)))+ln('M555 515H1065',G,6)+bt(1050,150,30))
C['build-vs-buy-custom-app']=(M,r(120,360,960,200,S,0)+f'<path d="M120 360H380V460H560V360H700V430Q760 500 840 430V360H1080V570H120Z" fill="{B}"/>'+r(120,560,960,20,'#005bb8',0)
 +f'<path d="M380 130H560V230H380Z" fill="{K}"/>'+r(404,154,60,14,'#8e8e93',7)+f'<path d="M700 110H840V200Q760 270 700 200Z" fill="{W}" stroke="{L}" stroke-width="8" stroke-linejoin="round"/>'+tick(770,160,1.4)+ln('M470 260V330M446 308l24 24 24-24',K,9)+ln('M770 270V330M746 308l24 24 24-24',B,9))
def arc(cx,cy,q,a,b):
    f=lambda t:(cx+q*math.cos(math.radians(t)),cy+q*math.sin(math.radians(t)));x,y=f(a);u,v=f(b);return f'M{x:.0f} {y:.0f}A{q} {q} 0 {int(b-a>180)} 1 {u:.0f} {v:.0f}'
C['keeping-a-person-in-the-loop']=(S,ln(arc(600,337,220,-62,242),B,20)+''.join(card(x-52,y-42,104,84,W,20)+rows(x-28,y-14,56,2,22,L,10) for x,y in((820,337),(600,557),(380,337)))+c(600,128,96,W)+per(600,152,1.05)+tick(600,350,3,B,11))
C['digital-transformation-roadmap']=(P,ln('M-20 600C260 600 220 440 420 440S600 300 780 300 900 130 1090 130',W,86)+ln('M-20 600C260 600 220 440 420 440S600 300 780 300 900 130 1090 130',L,6,'stroke-dasharray="26 26"')
 +''.join(ln(f'M{x} {y}V{y-105}',K,9)+card(x-46,y-185,92,84,f,24)+(''.join(c(x-(n-1)*11+i*22,y-143,7,W if f==B else B) for i in range(n))) for n,(x,y,f) in enumerate(((190,572,W),(430,440,W),(690,310,W),(860,262,B)),1))+bt(1080,130,66))
def cover(k):
    bg,b=C[k];return f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="675" viewBox="0 0 1200 675"><rect width="1200" height="675" fill="{bg}"/>{b}</svg>'
