from .mavlink import client
import time
from .mavlink import ardupilotmega as mavlink

def send_manual_control(x,y,z,r,s,t):
    # print("sent")
    client.mav.manual_control_send(x=x,y=y,z=z,r=r,s=s,t=t,target=mavlink.MAV_COMP_ID_AUTOPILOT1,buttons=0)
    time.sleep(0.05)
    
