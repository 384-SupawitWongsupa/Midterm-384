import grpc
import os
import sys

# ตั้งค่า path เพื่อให้ import ไฟล์ที่ generate จาก proto ได้ถูกต้อง
current = os.path.dirname(os.path.realpath(__file__))
parent = os.path.dirname(current)
sys.path.append(current)

from proto import user_pb2
from proto import user_pb2_grpc

def get_user(user_id: int):
    # เชื่อมต่อกับ Service A ที่ port 50051
    # ใช้ insecure_channel เพราะเราไม่ได้ทำ SSL/TLS ในโปรเจกต์นี้
    channel = grpc.insecure_channel('localhost:50051')
    
    # สร้าง Stub (ตัวแทน Client) เพื่อเรียกใช้ฟังก์ชันฝั่ง Server
    stub = user_pb2_grpc.UserServiceStub(channel)
    try:
        # เรียกใช้ฟังก์ชัน GetUser ไปที่ Server โดยส่ง UserRequest ที่มี id ไปด้วย
        response = stub.GetUser(user_pb2.UserRequest(id=user_id))
        return response
    except grpc.RpcError as e:
        # กรณีเกิด Error ในการเชื่อมต่อหรือเรียกใช้งาน
        print(f"RPC failed: {e}")
        return None
