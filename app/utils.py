from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_pwd(password: str):
    hashed_pwd = pwd_context.hash(password)
    return hashed_pwd


def verify_pwd(plain_pass: str, hashed_password: str):
    return pwd_context.verify(plain_pass, hashed_password)

