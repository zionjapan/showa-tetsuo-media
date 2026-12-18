import sys, cv2, numpy as np, mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions
src,dst,task=sys.argv[1:4]
lm=vision.PoseLandmarker.create_from_options(vision.PoseLandmarkerOptions(base_options=BaseOptions(model_asset_path=task),running_mode=vision.RunningMode.VIDEO,num_poses=1,output_segmentation_masks=True,min_pose_detection_confidence=0.2,min_pose_presence_confidence=0.2,min_tracking_confidence=0.2))
cap=cv2.VideoCapture(src);fps=cap.get(5);W=int(cap.get(3));H=int(cap.get(4))
frames=[];boxes=[];masks=[];i=0
while True:
    ok,f=cap.read()
    if not ok:break
    r=lm.detect_for_video(mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(f,cv2.COLOR_BGR2RGB)),int(i*1000/fps))
    b=None;m=None
    if r.pose_landmarks:
        p=r.pose_landmarks[0]
        pts=np.array([(p[k].x*W,p[k].y*H) for k in range(11)])
        sw=abs(p[11].x-p[12].x)*W
        cx,cy=pts.mean(0); s=max(np.ptp(pts[:,0]),sw*0.4,20); b=(cx,cy,s)
        m=r.segmentation_masks[0].numpy_view().copy()
    frames.append(f);boxes.append(b);masks.append(m);i+=1
out=cv2.VideoWriter(dst,cv2.VideoWriter_fourcc(*'mp4v'),fps,(W,H))
def near(lst,k,rad=6):
    for d in range(rad+1):
        for j in (k-d,k+d):
            if 0<=j<len(lst) and lst[j] is not None: return lst[j]
    return None
for k,f in enumerate(frames):
    m=near(masks,k)
    if m is not None:
        mm=cv2.GaussianBlur((m>0.4).astype(np.float32),(0,0),6)
        mm=np.clip(cv2.dilate(mm,np.ones((25,25),np.uint8))*1.0,0,1)[...,None]
        bg=cv2.GaussianBlur(f,(0,0),35)
        f=(f*mm+bg*(1-mm)).astype(np.uint8)
    b=near(boxes,k)
    if b:
        cx,cy,s=b
        x0,y0,x1,y1=int(cx-s*1.5),int(cy-s*2.6),int(cx+s*1.5),int(cy+s*1.3)
        x0,y0=max(0,x0),max(0,y0);x1,y1=min(W,x1),min(H,y1)
        if x1-x0>4 and y1-y0>4:
            bs=max(10,(x1-x0)//6);roi=f[y0:y1,x0:x1]
            f[y0:y1,x0:x1]=cv2.resize(cv2.resize(roi,(max(1,(x1-x0)//bs),max(1,(y1-y0)//bs)),interpolation=cv2.INTER_AREA),(x1-x0,y1-y0),interpolation=cv2.INTER_NEAREST)
    out.write(f)
out.release();print(i,sum(x is None for x in boxes))
