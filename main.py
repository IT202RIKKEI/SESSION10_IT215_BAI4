from fastapi import FastAPI, status, HTTPException, Request, Depends
from pydantic import BaseModel, Field
from database import Base, engine, get_db
from sqlalchemy.orm import Session
from models import Shipment
import service as sv

app = FastAPI()

# quét qua các Mapped Class nếu k có thì khởi tạo trong database
Base.metadata.create_all(bind=engine)


# ======================= QLVC ====================

# định tuyến dữ liệu đưa đến hợp xử lí logic hợp lí
@app.get('/shipments/{shipment_id}', tags=["QLVC"], status_code=status.HTTP_200_OK)
async def get_shipment(shipment_id: int, db: Session = Depends(get_db)):

    result = sv.get_shipment(db, shipment_id)

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Không tìm đơn hàng"
        )

    return {
        "message": "lấy dữ liệu thành công",
        "data": result
    }


# Phần 1: Phân tích Input/Output
# input : Input là shipment_id và Depency injection tạo vòng đời request và lấy ra database được định nghĩa sẵn
# dữ liệu khi tìm thấy
# mã lỗi 404

# Phần 2: So sánh & Lựa chọn giải pháp (Lập bảng)
# GIẢI PHÁP 1: tốc độ xử lí, rất chậm khi bảng ghi có nhiều dữ liệu, bối cảnh sử dụng là lấy ra tất cả dữ liệu nhưng nên cẩn trọng và nên sử dụng limit và offet để giới hạn số lượng phần tử lấy ra cho từng trang
# Giải pháp 2:, bản ghi tìm được, có limit là 1, rất nhanh vì được lập chỉ mục để tìm (Clustered Index) chỉ mục phân cụm, bối cảnh sử dụng khi cần lấy ra dữ liệu thỏa mản điều kiện

# kết luận: Nên sử dụng first() khi muốn tìm bản ghi duy nhất, vì khi tìm được thằng đầu tiên nó sẽ ngắt chương trình không quét nữa, và độ phức tạp logarit là o(log n) nên việc tìm hàng triệu bảng ghi chỉ mất mấy milisecond

