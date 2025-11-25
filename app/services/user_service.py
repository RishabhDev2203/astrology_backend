import random
import string
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from app.db.models import User, OTP
from app.core.config import settings


def generate_otp(length: int = None) -> str:
    """Generate random OTP code"""
    length = length or settings.OTP_LENGTH
    return ''.join(random.choices(string.digits, k=length))


def create_otp(db: Session, mobile_number: str) -> str:
    """Create and store OTP in database"""
    # Invalidate any existing unused OTPs for this mobile number
    db.query(OTP).filter(
        OTP.mobile_number == mobile_number,
        OTP.is_used == False,
        OTP.expires_at > datetime.utcnow()
    ).update({"is_used": True})
    
    # Generate new OTP
    otp_code = generate_otp()
    expires_at = datetime.utcnow() + timedelta(minutes=settings.OTP_EXPIRE_MINUTES)
    
    # Store OTP
    otp_record = OTP(
        mobile_number=mobile_number,
        otp_code=otp_code,
        expires_at=expires_at
    )
    db.add(otp_record)
    db.commit()
    db.refresh(otp_record)
    
    return otp_code


def verify_otp(db: Session, mobile_number: str, otp_code: str) -> bool:
    """Verify OTP code"""
    otp_record = db.query(OTP).filter(
        OTP.mobile_number == mobile_number,
        OTP.otp_code == otp_code,
        OTP.is_used == False,
        OTP.expires_at > datetime.utcnow()
    ).first()
    
    if otp_record:
        # Mark OTP as used
        otp_record.is_used = True
        db.commit()
        return True
    
    return False


def send_otp_sms(mobile_number: str, otp_code: str) -> bool:
    """Send OTP via SMS (TODO: Integrate with SMS service provider)"""
    print(f"[OTP] Sending OTP to {mobile_number}: {otp_code}")
    return True


def get_user_by_mobile(db: Session, mobile_number: str) -> User:
    """Get user by mobile number"""
    return db.query(User).filter(User.mobile_number == mobile_number).first()


def create_user(db: Session, mobile_number: str) -> User:
    """Create new user"""
    user = User(mobile_number=mobile_number, is_verified=True)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def get_or_create_user(db: Session, mobile_number: str) -> User:
    """Get existing user or create new one"""
    user = get_user_by_mobile(db, mobile_number)
    if not user:
        user = create_user(db, mobile_number)
    else:
        # Mark as verified if not already
        if not user.is_verified:
            user.is_verified = True
            db.commit()
            db.refresh(user)
    return user
