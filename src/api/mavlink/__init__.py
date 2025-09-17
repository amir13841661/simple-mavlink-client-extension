from . import ardupilotmega as mavlink
from . import connection

base_mode = mavlink.MAV_MODE_FLAG_CUSTOM_MODE_ENABLED | mavlink.MAV_MODE_FLAG_MANUAL_INPUT_ENABLED


client=connection.mavlink_connection(
    device="udpin:0.0.0.0:14551",
    source_system=mavlink.MAV_TYPE_GCS,
    source_component=mavlink.MAV_COMP_ID_AUTOPILOT1,
)
print("waiting heartbeat....")
client.wait_heartbeat(True)
print("connected.")

client.mav.set_mode_send(base_mode=base_mode,target_system=mavlink.MAV_TYPE_SUBMARINE,custom_mode=mavlink.SUB_MODE_AUTO)