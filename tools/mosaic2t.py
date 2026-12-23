import sys, cv2, numpy as np, mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions
src,dst,task=sys.argv[1:4]
def mk(): return vision.PoseLandmarker.create_from_options(vision.PoseLandmarkerOptions(base_options=BaseOptions(model_asset_path=task),running_mode=vision.RunningMode.VIDEO,num_poses=2,min_pose_detection_confidence=0.2,min_pose_presence_confidence=0.2,min_tracking_confidence=0.2))
lmA=mk(); lmL=mk(); lmR=mk()
cap=cv2.VideoCapture(src);fps=cap.get(5);W=int(cap.get(3));H=int(cap.get(4))
def det(lm,img,ts,xoff,w):
    r=lm.detect_for_video(mp.Image(image_format=mp.ImageFormat.SRGB,data=np.ascontiguousarray(img)),ts); bs=[]
    for p in r.pose_landmarks:
        pts=np.array([(p[k].x*w+xoff,p[k].y*H) for k in range(11)])
        sw=abs(p[11].x-p[12].x)*w
        cx,cy=pts.mean(0); s=max(np.ptp(pts[:,0]),sw*0.4,15)
        if cy<H*0.68: bs.append([cx,cy,s])
    return bs
tracks=[] # [cx,cy,s,age]
out=cv2.VideoWriter(dst,cv2.VideoWriter_fourcc(*'mp4v'),fps,(W,H));i=0
while True:
    ok,f=cap.read()
    if not ok:break
    rgb=cv2.cvtColor(f,cv2.COLOR_BGR2RGB); ts=int(i*1000/fps); hw=int(W*0.6)
    ds=det(lmA,rgb,ts,0,W)+det(lmL,rgb[:,:hw],ts,0,hw)+det(lmR,rgb[:,W-hw:],ts,W-hw,hw)
    # merge duplicates
    m=[]
    for d in ds:
        for e in m:
            if abs(d[0]-e[0])<max(d[2],e[2])*1.2 and abs(d[1]-e[1])<max(d[2],e[2])*1.5:
                e[2]=max(e[2],d[2]); break
        else: m.append(list(d))
    for t in tracks: t[3]+=1
    for d in m:
        best=None
        for t in tracks:
            dist=abs(t[0]-d[0])
            if dist<max(t[2],d[2])*2.5 and (best is None or dist<abs(best[0]-d[0])): best=t
        if best: best[:3]=d; best[3]=0
        else: tracks.append(d+[0])
    tracks=[t for t in tracks if t[3]<=36][:3]
    for cx,cy,s,a in tracks:
        x0,y0,x1,y1=int(cx-s*1.7),int(cy-s*2.7),int(cx+s*1.7),int(cy+s*1.5)
        x0,y0=max(0,x0),max(0,y0);x1,y1=min(W,x1),min(H,y1)
        if x1-x0>4 and y1-y0>4:
            bs=min(45,max(8,(x1-x0)//6));roi=f[y0:y1,x0:x1]
            f[y0:y1,x0:x1]=cv2.resize(cv2.resize(roi,(max(1,(x1-x0)//bs),max(1,(y1-y0)//bs)),interpolation=cv2.INTER_AREA),(x1-x0,y1-y0),interpolation=cv2.INTER_NEAREST)
    out.write(f);i+=1
out.release();print(i)
