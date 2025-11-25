from pydantic import BaseModel, Field, validator


def clean_mobile_number(v: str) -> str:
    """Clean and validate mobile number"""
    cleaned = v.replace(" ", "").replace("-", "").replace("+", "")
    if not cleaned.isdigit():
        raise ValueError("Mobile number must contain only digits")
    if len(cleaned) < 10 or len(cleaned) > 15:
        raise ValueError("Mobile number must be between 10 and 15 digits")
    return cleaned


class OTPRequest(BaseModel):
    mobile_number: str = Field(..., description="Mobile number with country code")
    
    @validator("mobile_number")
    def validate_mobile_number(cls, v):
        return clean_mobile_number(v)


class OTPResponse(BaseModel):
    message: str
    expires_in: int


class OTPVerifyRequest(BaseModel):
    mobile_number: str = Field(...)
    otp_code: str = Field(..., min_length=4, max_length=8)
    
    @validator("mobile_number")
    def validate_mobile_number(cls, v):
        return clean_mobile_number(v)
    
    @validator("otp_code")
    def validate_otp_code(cls, v):
        if not v.isdigit():
            raise ValueError("OTP code must contain only digits")
        return v


class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    user_id: int
    mobile_number: str

