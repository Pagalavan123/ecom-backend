from sqlalchemy import Column, String, Integer, Text
from .database import Base

class User(Base):
    __tablename__ = "customer"  # Table name

    cust_id = Column(Integer, primary_key=True, index=True)
    cust_name = Column(String(100), nullable=False)
    cust_mail = Column(String(100), unique=True, nullable=False)
    cust_mobile = Column(String(15), nullable=False)
    cust_password = Column(Text, nullable=False)
