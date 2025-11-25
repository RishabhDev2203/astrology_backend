from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.utils.jwt_handler import create_access_token, create_refresh_token
from app.schemas.user_schema import OTPRequest, OTPResponse, OTPVerifyRequest, TokenResponse
from app.services.user_service import create_otp, verify_otp, send_otp_sms, get_or_create_user
from app.core.config import settings

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/send-otp", response_model=OTPResponse, status_code=status.HTTP_200_OK)
async def send_otp(
    request: OTPRequest,
    db: Session = Depends(get_db)
):
    """Send OTP to mobile number"""
    # Generate and store OTP
    otp_code = create_otp(db, request.mobile_number)
    
    # Send OTP via SMS
    send_otp_sms(request.mobile_number, otp_code)
    
    return OTPResponse(
        message="OTP sent successfully",
        expires_in=settings.OTP_EXPIRE_MINUTES * 60
    )


@router.post("/verify-otp", response_model=TokenResponse, status_code=status.HTTP_200_OK)
async def verify_otp_endpoint(
    request: OTPVerifyRequest,
    db: Session = Depends(get_db)
):
    """Verify OTP and return JWT tokens"""
    # Verify OTP
    is_valid = verify_otp(db, request.mobile_number, request.otp_code)
    
    if not is_valid:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid or expired OTP"
        )
    
    # Get or create user
    user = get_or_create_user(db, request.mobile_number)
    
    # Create JWT tokens
    token_data = {"sub": user.id, "mobile_number": user.mobile_number}
    access_token = create_access_token(data=token_data)
    refresh_token = create_refresh_token(data=token_data)
    
    return TokenResponse(
        access_token=access_token,
        refresh_token=refresh_token,
        token_type="bearer",
        user_id=user.id,
        mobile_number=user.mobile_number
    )

