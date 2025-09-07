import cv2
import numpy as np
import time
import handmodule as hm
import math
from ctypes import cast,POINTER
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities,IAudioEndpointVolume
wcam,hcam=640,480

cap= cv2.VideoCapture(0)
cap.set(3, wcam)
cap.set(4, hcam)
pTime=0
detector=hm.HandDetector(detectionCon=0.8)


device = AudioUtilities.GetSpeakers()
interface= device.Activate(IAudioEndpointVolume._iid_,CLSCTX_ALL,None)
volume =cast(interface,POINTER(IAudioEndpointVolume))
volrange=volume.GetVolumeRange()
    
minvol=volrange[0]
maxvol=volrange[1]
while True:
    success,img = cap.read()
    img=detector.findHands(img)
    lmlist=detector.findpositions(img,)
    if len(lmlist) !=0:
        #print(lmlist[4],lmlist[8])
        x1,y1=lmlist[4][1],lmlist[4][2]
        x2,y2=lmlist[8][1],lmlist[8][2]
        cx,cy=(x1+x2) // 2, (y1+y2) // 2
        length=math.hypot(x2-x1,y2-y1)
        #print(length)
        
        vol=np.interp(length,[20,210],[minvol,maxvol])
        print(int(length) ,vol)
        volume.SetMasterVolumeLevel(vol,None)
        
        cv2.circle(img,(x1,y1),10,(255,0,255),cv2.FILLED,)
        cv2.circle(img,(x2,y2),10,(255,0,255),cv2.FILLED)
        cv2.line(img,(x1,y1),(x2,y2),(0,0,255),4)
        cv2.circle(img,(cx,cy),10,(255,0,255),cv2.FILLED)
    cTime = time.time()
    fps = 1 / (cTime - pTime)
    pTime = cTime
    
    
    #volume.getMute()
    #volume.getMasterVolumeLevel()
    
    
    
    
    cv2.putText(img,f'fps: {int(fps)}', (48, 50),cv2.FONT_HERSHEY_COMPLEX,1,(255,0,255),3)
    
    cv2.imshow("image",img)
    cv2.waitKey(1)
    