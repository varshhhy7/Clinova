from pydantic import BaseModel

class SignupModeL(BaseModel):
    username: str
    email: str
    password: str