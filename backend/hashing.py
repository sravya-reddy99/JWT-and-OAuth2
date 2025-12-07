from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["argon2"], deprecated="auto")

class Hashing:
    def hashed_password(self, password: str) -> str:
        return pwd_context.hash(password)
    
    def verify_password(self, real_val, hashed_val):
        return pwd_context.verify(real_val, hashed_val)


