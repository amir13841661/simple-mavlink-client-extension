from api import commands
from api.mavlink import client



#example code:

while True:
    
    
    msg=client.recv_match(type="GPS_RAW_INT")
    if msg:

        print(msg)

    commands.send_manual_control()

