from fastapi import FastAPI, HTTPException
import grpc_client

# สร้างแอพ FastAPI สำหรับ Service B
app = FastAPI(title="Service B - gRPC Client", description="A FastAPI service that calls Service A via gRPC")

@app.get("/")
def read_root():
    return {"message": "Hello from Service B. Go to /user/{id} to test gRPC."}

# API Endpoint รับ user_id
@app.get("/user/{user_id}")
def read_user(user_id: int):
    print(f"Requesting user {user_id} from Service A...")
    
    # เรียกใช้ฟังก์ชัน gRPC client เพื่อดึงข้อมูลจาก Service A
    response = grpc_client.get_user(user_id)
    
    if response:
        # ถ้าได้ข้อมูลกลับมา ส่งกลับเป็น JSON
        return {
            "id": response.id,
            "name": response.name,
            "email": response.email,
            "role": response.role
        }
    else:
        # ถ้าเกิดข้อผิดพลาด หรือไม่พบข้อมูล
        raise HTTPException(status_code=500, detail="gRPC call failed")

if __name__ == "__main__":
    import uvicorn
    # รัน FastAPI Server ที่ port 8000
    uvicorn.run(app, host="127.0.0.1", port=8000)
