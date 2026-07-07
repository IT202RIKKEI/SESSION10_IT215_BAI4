# module xử lí logic
from sqlalchemy.orm import Session
from models import Shipment


def get_shipment(db: Session, shipment_id: int):

    return db.query(Shipment).filter(Shipment.shipment_id == shipment_id).first()
