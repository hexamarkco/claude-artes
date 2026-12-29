from PIL import Image,ImageDraw,ImageFont
S=4
src='kifer.saude/2027-02/prazer-nick/03.jpg'
im=Image.open(src).convert('RGB'); d=ImageDraw.Draw(im)
f=ImageFont.truetype('/mnt/project-files/.kifer-assets/Sora-800.ttf',66*S)
def num(t,left,top,h):
    global im
    # size so that digits match the original height
    sz=66*S
    ff=f
    for _ in range(4):
        b=ff.getbbox('5'); sz=round(sz*h*S/(b[3]-b[1])); ff=ImageFont.truetype(f.path,sz)
    m=Image.new('L',(260*S,90*S),0); dd=ImageDraw.Draw(m); x=10*S
    for c in t:
        dd.text((x,10*S),c,font=ff,fill=255); x+=ff.getlength(c)-.06*sz
    bb=m.getbbox(); m=m.crop(bb); m=m.resize((round(m.width/S),round(m.height/S)),Image.LANCZOS)
    im.paste((253,246,236),(left,top),m); print(t,sz/S,m.size)
for x0,x1 in((168,338),(453,620),(738,985)): d.rectangle((x0,1106,x1,1166),fill=(138,47,20))
num('264',173,1112,49); num('107',459,1112,49); num('+2.140',745,1112,49)
d=ImageDraw.Draw(im); d.rectangle((738,1178,985,1236),fill=(138,47,20))
L=Image.new('L',(250*S,40*S),0); p=ImageFont.truetype('/mnt/project-files/.kifer-assets/Poppins-600.ttf',round(22.7*S)); ImageDraw.Draw(L).text((0,4*S),'vidas atendidas',font=p,fill=255,stroke_width=1,stroke_fill=255)
bb=L.getbbox(); L=L.crop(bb); L=L.resize((round(L.width/S),round(L.height/S)),Image.LANCZOS); im.paste((246,214,178),(743,1183),L); print(L.size)
im.save('/mnt/project-files/post-nick-numeros/03.jpg',quality=95,subsampling=0)
im.crop((140,1070,1080,1270)).resize((1880,400)).save('/tmp/c.png')
