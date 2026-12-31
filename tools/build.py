"""Draws every picture in the profile README (light and dark).

Fonts (both OFL, from github.com/google/fonts): save the variable files as
tools/fonts/Archivo.ttf and tools/fonts/JetBrainsMono.ttf, then:
    uv run --with uharfbuzz python tools/build.py
points.json comes from embed.py.
"""
import json,random,sys,math
import uharfbuzz as hb
from pathlib import Path
HERE=Path(__file__).resolve().parent
D=f"{HERE}/fonts/";OUT=f"{HERE.parent}/assets/"
faces={"a":hb.Face(hb.Blob.from_file_path(D+"Archivo.ttf")),"m":hb.Face(hb.Blob.from_file_path(D+"JetBrainsMono.ttf"))}
ST={"name":("a",dict(wght=720,wdth=112)),"h":("a",dict(wght=680,wdth=106)),"b":("a",dict(wght=430,wdth=100)),"s":("a",dict(wght=600,wdth=100)),"m":("m",dict(wght=500))}
FN={}
for k,(f,v) in ST.items():
    x=hb.Font(faces[f]);x.set_variations(v);FN[k]=x
class S:
    def __init__(s,W,H,c,label): s.W,s.H,s.c,s.label,s.o,s.g,s.css=W,H,c,label,[],{},""
    def glyph(s,k,gid):
        key=f"{k}{gid}"
        if key not in s.g:
            p=[];r=lambda v:f"{v:.0f}"
            df=hb.DrawFuncs()
            df.set_move_to_func(lambda x,y,d:p.append(f"M{r(x)} {r(-y)}"));df.set_line_to_func(lambda x,y,d:p.append(f"L{r(x)} {r(-y)}"))
            df.set_quadratic_to_func(lambda a,b,x,y,d:p.append(f"Q{r(a)} {r(-b)} {r(x)} {r(-y)}"));df.set_cubic_to_func(lambda a,b,e,f,x,y,d:p.append(f"C{r(a)} {r(-b)} {r(e)} {r(-f)} {r(x)} {r(-y)}"))
            df.set_close_path_func(lambda d:p.append("Z"));FN[k].draw_glyph(gid,df,None);s.g[key]="".join(p)
        return key
    def measure(s,t,k,z):
        b=hb.Buffer();b.add_str(t);b.guess_segment_properties();hb.shape(FN[k],b);u=faces[ST[k][0]].upem
        return b,sum(p.x_advance for p in b.glyph_positions)*z/u,z/u
    def t(s,x,y,txt,k="b",z=22,fill="ink",anchor="l",halo=False):
        b,w,sc=s.measure(txt,k,z)
        if anchor=="r":x-=w
        if anchor=="c":x-=w/2
        o=[];cx=0
        for i,p in zip(b.glyph_infos,b.glyph_positions):
            key=s.glyph(k,i.codepoint)
            if s.g[key]:o.append(f'<use href="#{key}" x="{cx+p.x_offset}" y="{-p.y_offset}"/>')
            cx+=p.x_advance
        h=f' stroke="{s.c["bg"]}" stroke-width="{7/sc:.0f}" stroke-linejoin="round" paint-order="stroke"' if halo else ''
        s.o.append(f'<g transform="translate({x:.1f} {y:.1f}) scale({sc:.5f})" fill="{s.c.get(fill,fill)}"{h}>{"".join(o)}</g>');return w
    def r(s,x): s.o.append(x)
    def save(s,name):
        defs="".join(f'<path id="{k}" d="{d}"/>' for k,d in s.g.items() if d)
        open(OUT+name,"w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.W} {s.H}" width="{s.W}" height="{s.H}" role="img" aria-label="{s.label}"><title>{s.label}</title><style>{s.css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.mv{{display:none}}}}</style><defs>{defs}</defs>{"".join(s.o)}</svg>')
TH={"dark":dict(bg="#0d1117",ink="#f0f3f6",sub="#a3acb6",line="#30363d",grid="#21262d",mute="#59626d",blue="#338ced",orange="#e76624",aqua="#00a888"),
    "light":dict(bg="#ffffff",ink="#14181d",sub="#57606a",line="#d1d9e0",grid="#e8ecf0",mute="#a9b2bc",blue="#257de0",orange="#f47230",aqua="#00b894")}
data=json.load(open(HERE/"points.json"))["rows"]

def hero(n,c):
    s=S(1280,600,c,"Pham Tien Dat, AI engineer in Hanoi. Map of 209 Vietnamese messages inside the vi-scam model: scams, gambling ads and legitimate messages fall into separate groups.")
    rnd=random.Random(4)
    # orientation of a t-SNE map is arbitrary: turned so its long side is horizontal
    X=lambda r:606+(18.26-r["xy"][1])/40.3*664
    Y=lambda r:62+(r["xy"][0]+13.85)/27.35*440
    s.css=".p{animation:i 2.4s cubic-bezier(.16,.8,.2,1) both}@keyframes i{from{transform:translate(var(--a),var(--b));opacity:0}}.c{animation:k 18s infinite;opacity:0}.c1{opacity:1}.c2{animation-delay:6s}.c3{animation-delay:12s}@keyframes k{0%{opacity:0}2%,31%{opacity:1}33.3%,100%{opacity:0}}"
    key=[("CSGT: Xe cua ban co loi","Traffic police: unpaid fine,","pay at this link or it doubles","scam","fake police","orange"),
         ("Tao trúng số mày ơi!","“Dude, I won the lottery! Only","100k, but drinks are on me”","legitimate","",  "blue"),
         ("Buu ta khong giao duoc","Courier: address incomplete,","pay a small redelivery fee","scam","fake delivery","orange")]
    for i,(q,l1,l2,v,ty,col) in enumerate(key):
        r=next(r for r in data if q in r["text"]);x,y=X(r),Y(r)
        s.r(f'<g class="c c{i+1}"><path d="M396 494H440L{x:.0f} {y:.0f}" fill="none" stroke="{c["sub"]}" stroke-width="1.5"/></g>')
    order=sorted(data,key=lambda r:"SCAM" in r["labels"])
    for r in order:
        col="orange" if "SCAM" in r["labels"] else "aqua" if "SPAM_AD" in r["labels"] else "blue"
        x,y=X(r),Y(r);a=rnd.gauss(930,150)-x;b=rnd.gauss(270,130)-y
        s.r(f'<circle class="p" cx="{x:.1f}" cy="{y:.1f}" r="6.5" fill="{c[col]}" stroke="{c["bg"]}" stroke-width="1.5" style="--a:{a:.0f}px;--b:{b:.0f}px;animation-delay:{rnd.random()*.7:.2f}s"/>')
    for i,(q,l1,l2,v,ty,col) in enumerate(key):
        r=next(r for r in data if q in r["text"]);x,y=X(r),Y(r);p=r["p"][0]
        s.r(f'<g class="c c{i+1}"><circle cx="{x:.1f}" cy="{y:.1f}" r="14" fill="none" stroke="{c["ink"]}" stroke-width="2.5"/>')
        s.t(0,470,l1,"b",25);s.t(0,502,l2,"b",25)
        s.r(f'<circle cx="8" cy="535" r="7" fill="{c[col]}"/>')
        s.t(26,543,f"{v}{', '+ty if ty else ''}","s",25);s.t(0,578,f"P(scam) = {p:.2f}","m",21,"sub")
        s.r('</g>')
    for x,y,t,a in LAB: s.t(x,y,t,"s",22,"sub",a)
    s.t(-6,92,"Pham","name",106);s.t(-3,192,"Tien Dat","name",106)
    s.t(0,244,"AI engineer, Hanoi","b",30,"sub")
    s.t(0,310,"I train models, build search","b",32);s.t(0,350,"and agents on them, and","b",32);s.t(0,390,"measure what comes out.","b",32)
    lx=1280
    s.t(lx,590,"209 Vietnamese messages as my vi-scam model sees them (t-SNE of its last layer)","b",20,"sub","r")
    s.save(f"hero-{n}.svg")
LAB=[]
def card(n,c,name,title,sub,label,body,foot):
    s=S(640,470,c,label);s.r(f'<rect x="1" y="1" width="638" height="468" rx="14" fill="none" stroke="{c["line"]}" stroke-width="1.6"/>')
    s.t(32,58,title,"h",32);s.t(32,92,sub,"b",22,"sub");body(s,c)
    for i,l in enumerate(foot): s.t(32,416+i*28,l,"b",20,"sub")
    s.save(f"{name}-{n}.svg")
def bar(s,x,y,w,h,f):
    r=min(5,w);s.r(f'<path d="M{x} {y}h{w-r:.1f}q{r} 0 {r} {r}v{h-2*r}q0 {r} -{r} {r}h-{w-r:.1f}z" fill="{f}"/>')
def law(s,c):
    for i,(l,v) in enumerate([("BM25",.261),("Dense",.609),("Both, fused",.435),("+ reranker",.565),("+ legal rank",.870)]):
        y=126+i*51;m=i==4;s.t(32,y+24,l,"s" if m else "b",22,"ink" if m else "sub");bar(s,196,y+3,v*400,28,c["blue"] if m else c["mute"]);s.t(196+v*400+12,y+25,f"{v+1e-6:.2f}","s",22,"ink" if m else "sub")
def fetal(s,c):
    for i,(l,v) in enumerate([("Cervix",.00455),("Brain",.0085),("Thorax",.084),("Abdomen",.226),("Femur",.270),("Non-standard",.92)]):
        y=122+i*43;m=i==5;s.t(32,y+22,l,"s" if m else "b",22,"ink" if m else "sub");bar(s,196,y+3,max(v*370,4),24,c["blue"] if m else c["mute"]);s.t(196+max(v*370,4)+12,y+23,f"{v*100:.0f}%" if v>.01 else f"{v*100:.1f}%","s",22,"ink" if m else "sub")
def rew(s,c):
    def slope(x,t,a,b,top,la,lb,col):
        y=lambda v:216+(1-v/top)*130
        s.t(x,146,t,"s",22);s.r(f'<path d="M{x+8} 346H{x+232}" stroke="{c["line"]}" stroke-width="1.5"/><path d="M{x+30} {y(a):.0f}L{x+200} {y(b):.0f}" stroke="{c[col]}" stroke-width="4" stroke-linecap="round"/>')
        for xx,v,l in((x+30,a,la),(x+200,b,lb)):
            s.r(f'<circle cx="{xx}" cy="{y(v):.0f}" r="8" fill="{c[col]}" stroke="{c["bg"]}" stroke-width="2.5"/>');s.t(xx,y(v)-18,l,"s",22,"ink","c")
        s.t(x+30,374,"before","b",20,"sub","c");s.t(x+200,374,"after","b",20,"sub","c")
    slope(32,"Validation loss",4.567,1.586,4.567,"4.57","1.59","mute");slope(352,"Recall@1",.213,.123,.213,"0.21","0.12","blue")
def agents(s,c):
    k=0
    ys=[138,220,302]
    for i,y in enumerate(ys):
        d=f"M206 253C250 253 236 {y+33} 282 {y+33}" if y+33!=253 else "M206 253H282"
        s.r(f'<path id="q{i}" d="{d}" fill="none" stroke="{c["mute"]}" stroke-width="2"/><path d="M470 {y+33}H494" stroke="{c["mute"]}" stroke-width="2"/>')
        s.r(f'<circle class="mv" r="5" fill="{c["blue"]}"><animateMotion dur="3.6s" begin="-{i*1.2}s" repeatCount="indefinite" keyPoints="0;1;1;0;0" keyTimes="0;0.3;0.55;0.85;1" calcMode="linear"><mpath href="#q{i}"/></animateMotion></circle>')
    s.r(f'<rect x="32" y="203" width="174" height="100" rx="12" fill="{c["bg"]}" stroke="{c["blue"]}" stroke-width="2.5"/>')
    s.t(119,248,"Planner","s",25,"ink","c");s.t(119,277,"splits the job","b",20,"sub","c")
    for y,a,b in zip(ys,("Researcher","Operator","Reviewer"),("RAG, search","MCP, APIs","evals")):
        s.r(f'<rect x="282" y="{y}" width="188" height="66" rx="12" fill="{c["bg"]}" stroke="{c["line"]}" stroke-width="2"/>');s.t(376,y+41,a,"s",23,"ink","c");s.t(504,y+40,b,"b",21,"sub")
def models(n,c):
    s=S(1280,430,c,"F1 of my Vietnamese guardrail models against the best alternative tested: vi-injection 0.93 vs 0.74, vi-scam 0.98 vs 0.77 and 0.86 on real SMS, vi-grounding 0.81 vs 0.66, vi-pii 0.97 with no comparison")
    X=lambda v:520+(v-.6)/.4*700
    for g in(.6,.7,.8,.9,1): s.r(f'<path d="M{X(g):.0f} 62V372" stroke="{c["grid"]}" stroke-width="1.5"/>');s.t(X(g),406,f"{g:.1f}","b",21,"sub","c")
    s.r(f'<circle cx="9" cy="20" r="9" fill="{c["blue"]}"/>');s.t(28,28,"my model","b",22)
    s.r(f'<circle cx="169" cy="20" r="9" fill="{c["mute"]}"/>');s.t(188,28,"best alternative I tested","b",22)
    s.r(f'<circle cx="469" cy="20" r="8" fill="{c["bg"]}" stroke="{c["blue"]}" stroke-width="3"/>');s.t(488,28,"my model on real SMS","b",22);s.t(1280,28,"F1, higher is better","b",22,"sub","r")
    for i,(m,w,a,b,e) in enumerate([("vi-pii","personal data",.971,None,None),("vi-injection","prompt injection",.933,.741,None),("vi-scam","scam messages",.982,.771,.857),("vi-grounding","unsupported claims",.81,.66,None)]):
        y=100+i*78;s.t(0,y+9,m,"h",29);s.t(212,y+8,w,"b",23,"sub")
        if b: s.r(f'<path d="M{X(b):.0f} {y}H{X(a):.0f}" stroke="{c["mute"]}" stroke-width="3"/><circle cx="{X(b):.0f}" cy="{y}" r="11" fill="{c["mute"]}" stroke="{c["bg"]}" stroke-width="3"/>');s.t(X(b)-20,y+8,f"{b:.2f}","b",23,"sub","r")
        if e: s.r(f'<circle cx="{X(e):.0f}" cy="{y}" r="9" fill="{c["bg"]}" stroke="{c["blue"]}" stroke-width="3.5"/>');s.t(X(e),y-20,f"{e:.2f}","b",22,"sub","c")
        s.r(f'<circle cx="{X(a):.0f}" cy="{y}" r="12" fill="{c["blue"]}" stroke="{c["bg"]}" stroke-width="3"/>');s.t(X(a)+20,y+9,f"{a:.2f}","s",26)
    s.save(f"models-{n}.svg")
LAB=[(724,42,"task jobs","c"),(638,134,"investment","r"),(900,84,"delivery","l"),(690,412,"bank, police","c"),(985,540,"gambling ads","c"),(1160,240,"legitimate","c")]
import os;os.makedirs(OUT,exist_ok=True)
for n,c in TH.items():
    hero(n,c);models(n,c)
    card(n,c,"law","phapluat-rag","Vietnamese law, cited to the exact article","phapluat-rag: recall at 1 by retrieval setup, BM25 0.26, dense 0.61, fused 0.44, with reranker 0.57, with legal rank 0.87",law,["Recall@1 over 242,063 articles, 23 hand-checked questions.","On 125 harder ones the full system gets 0.38."])
    card(n,c,"fetal","FetalVision","Finds ultrasound views that do not belong","FetalVision: share of test images flagged as non-standard, 92 percent of non-standard views, 0.5 to 27 percent of standard views",fetal,["Share flagged as non-standard, 1,843 test images.","ROC-AUC 0.980. No patient is in two splits."])
    card(n,c,"rewriter","Legal query rewriter","The fine-tune I did not ship","Legal query rewriter: validation loss fell from 4.57 to 1.59 while recall at 1 fell from 0.21 to 0.12",rew,["The loss looked great. Search got 42% worse.","The model card explains why."])
    card(n,c,"agents","AI agents","One plans, the others own a narrow job","AI agents: a planner hands work to a researcher, an operator and a reviewer",agents,["Multi-agent systems with MCP tools, and automation","with n8n, Dify and Langflow."])
