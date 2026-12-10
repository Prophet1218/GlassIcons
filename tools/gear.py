import math
def gear(cx,cy,ro,ri,n,hole):
    pts=[]
    for i in range(n*4):
        a=2*math.pi*i/(n*4)-math.pi/2
        r = ro if (i%4 in (1,2)) else ri
        pts.append((cx+r*math.cos(a),cy+r*math.sin(a)))
    d="M"+" L".join(f"{x:.1f} {y:.1f}" for x,y in pts)+" Z"
    d+=f" M{cx+hole} {cy} A{hole} {hole} 0 1 0 {cx-hole} {cy} A{hole} {hole} 0 1 0 {cx+hole} {cy} Z"
    return d
def aperture(cx,cy,r,n=6):
    out=[]
    for i in range(n):
        a=2*math.pi*i/n
        x1=cx+r*math.cos(a); y1=cy+r*math.sin(a)
        a2=a+2*math.pi/n
        x2=cx+r*math.cos(a2); y2=cy+r*math.sin(a2)
        # blade line offset toward center
        xm=cx+0.42*r*math.cos(a+math.pi/2.2); ym=cy+0.42*r*math.sin(a+math.pi/2.2)
        out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{xm:.1f}" y2="{ym:.1f}"/>')
    return "".join(out)
def squircle(s, inset=0, n=5):
    c=s/2; r=s/2-inset; pts=[]
    for i in range(180):
        t=2*math.pi*i/180
        ct,st=math.cos(t),math.sin(t)
        x=c+r*math.copysign(abs(ct)**(2/n),ct); y=c+r*math.copysign(abs(st)**(2/n),st)
        pts.append(f"{x:.1f} {y:.1f}")
    return "M"+" L".join(pts)+" Z"
