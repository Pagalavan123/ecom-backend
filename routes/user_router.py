from fastapi import APIRouter,Depends,HTTPException,Request ,Body
from sqlalchemy.orm import Session
from .. import model, schemas, database
from passlib.context import CryptContext
import uuid
from fastapi.security import OAuth2PasswordRequestForm
from datetime import datetime, timedelta
from jose import jwt,JWTError
router = APIRouter()
pwd_context = CryptContext(schemes=["bcrypt"],deprecated="auto")

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()



SECRET_KEY = "your_secret_key"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60

def create_access_token(data: dict, expires_delta: timedelta | None = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


@router.post("/decodejwt")
async def decode(req: dict = Body(...)):
        decode_data = req["jwtdata"]
        decoded_data = jwt.decode(decode_data, SECRET_KEY, algorithms=[ALGORITHM],options={"verify_sub": False} )
        return { "decoded": decoded_data}


@router.post("/register", response_model=schemas.UserOut)
def customer_create(user:schemas.UserCreate,db:Session = Depends(get_db)):

    existing_user = db.query(model.User).filter(model.User.cust_mail==user.cust_mail).first()

    if existing_user:
        raise HTTPException(status_code=400,detail="Email Already Exists")
    
    hashed_pass = pwd_context.hash(user.cust_password)

    new_user = model.User(
        cust_name=user.cust_name,
        cust_mail=user.cust_mail,
        cust_mobile=user.cust_mobile,
        cust_password=hashed_pass
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(model.User).filter(model.User.cust_mail == form_data.username).first()
    if not user or not pwd_context.verify(form_data.password, user.cust_password):
        raise HTTPException(status_code=400, detail="Invalid Email or Password")

    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.cust_id},
        expires_delta=access_token_expires
    )

    return {
        "status": "success",
        "message": "Login successful",
        "user": user.cust_mail,
        "access_token": access_token,
        "token_type": "bearer"
    }
