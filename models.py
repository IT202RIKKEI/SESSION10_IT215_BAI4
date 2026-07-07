# khởi tạo các mapped class để ánh xạ đến database
from sqlalchemy import String, Column, Integer
from database import Base


class Shipment(Base):
    __tablename__ = "shipments"

    shipment_id = Column(Integer, primary_key=True, autoincrement=True)
    shipment_name = Column(String(100), nullable=False)
