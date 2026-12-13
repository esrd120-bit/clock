from PIL import Image, ImageDraw
import math
S=1024
img=Image.new('RGB',(S,S))
d=ImageDraw.Draw(img)
for y in range(S):
    t=y/S
    c=(int(15+(7-15)*t),int(42+(15-42)*t),int(92+(34-92)*t))
    d.line([(0,y),(S,y)],fill=c)
cx=cy=S//2; R=300
d.ellipse([cx-R-22,cy-R-22,cx+R+22,cy+R+22],fill=(255,201,74))
d.ellipse([cx-R,cy-R,cx+R,cy+R],fill=(250,250,252))
for i in range(12):
    a=math.radians(i*30); r1=R-30; r2=R-(70 if i%3==0 else 50); w=18 if i%3==0 else 9
    d.line([(cx+r1*math.sin(a),cy-r1*math.cos(a)),(cx+r2*math.sin(a),cy-r2*math.cos(a))],fill=(15,42,92),width=w)
def hand(deg,L,w,col):
    a=math.radians(deg); d.line([(cx,cy),(cx+L*math.sin(a),cy-L*math.cos(a))],fill=col,width=w)
hand(300,160,30,(15,42,92)); hand(60,230,20,(15,42,92)); hand(180,240,8,(214,60,40))
d.ellipse([cx-26,cy-26,cx+26,cy+26],fill=(255,201,74))
for s,n in [(512,'icon-512.png'),(192,'icon-192.png'),(180,'apple-touch-icon.png')]:
    img.resize((s,s),Image.LANCZOS).save('./'+n)
