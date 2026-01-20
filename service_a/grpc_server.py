import grpc
from concurrent import futures
import time
from proto import user_pb2
from proto import user_pb2_grpc

# สร้าง Class UserService ที่สืบทอดมาจาก UserServiceServicer (ที่ generate มาจาก proto)
class UserService(user_pb2_grpc.UserServiceServicer):
    def GetUser(self, request, context):
        # ฟังก์ชันนี้จะถูกเรียกเมื่อ Client เรียกใช้ GetUser
        print(f"Received request for user id: {request.id}") # แสดง log ว่ามี request เข้ามา
        
        # จำลองการดึงข้อมูลจาก Database
        # ส่งค่า UserResponse กลับไปหา Client
        return user_pb2.UserResponse(
            id=request.id,
            name=f"User {request.id}",
            email=f"user{request.id}@example.com",
            role="User"
        )

def serve():
    # สร้าง Server gRPC โดยใช้ ThreadPoolExecutor (รองรับได้สูงสุด 10 threads พร้อมกัน)
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    
    # ลงทะเบียน UserService เข้ากับ Server
    user_pb2_grpc.add_UserServiceServicer_to_server(UserService(), server)
    
    # กำหนดให้ Server รันที่ port 50051 (insecure คือไม่มี SSL/TLS)
    server.add_insecure_port('[::]:50051')
    print("gRPC Server started on port 50051")
    
    # เริ่มต้น Server
    server.start()
    
    # รอจนกว่า Server จะถูกสั่งหยุด
    server.wait_for_termination()
