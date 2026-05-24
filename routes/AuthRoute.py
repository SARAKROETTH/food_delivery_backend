from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import datetime


from Database import get_db

from Core.utils.jwt import create_access_token

from repository.AuthRepository import AuthRepository




from models.code_otp import CodeOtp


from schema.AuthSchema import (
    SendOtpRequest,
    VerifyOtpRequest,
    LoginResponse,
    LoginData,
    UserResponse
)

router = APIRouter(
    prefix="/Auth",
    tags=["Auth OTP"]
)

@router.post("/send_otp")
def send_otp(
    request: SendOtpRequest,
    db: Session = Depends(get_db)
):
    #Clear expored otp 
    AuthRepository.delete_expired_otps(db=db)

    # find the User 
    user = AuthRepository.find_user_by_phone(db=db,phone_number=request.phone_number)

    AuthRepository.delete_user_active_otps(db=db,user_id=user.id)
    
    # Create New User if Use not Exiting
    if not user: AuthRepository.create_user(db=db,phone_number=user.phone_number,code_country=user.code_country)
    
    # find otp code 
    old_otps = db.query(CodeOtp).filter(
        CodeOtp.user_id == user.id,
        CodeOtp.is_used == False
    ).all()

    # if it was have chagne state is_used = true
    for otp in old_otps:
        otp.is_used = True


    code_otp = AuthRepository.create_otp(db=db,user_id=user.id)

    # Later you can send this code by SMS.
    # For development, return OTP code in response.

    return {
        "success": True,
        "message": "OTP code sent successfully",
        "data": {
            "phone_number": user.phone_number,
            "code_country": user.code_country,
            "otp_code_for_test": code_otp.code,
            "expired_in_minutes": 5
        }
    }

@router.post("/verify-otp")
def verify_otp(
    request: VerifyOtpRequest,
    db: Session = Depends(get_db)
):
    AuthRepository.delete_expired_otps(db)

    user = AuthRepository.find_user_by_phone(
        db=db,
        phone_number=request.phone_number
    )

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "success": False,
                "message": "User not found"
            }
        )

    otp = AuthRepository.get_latest_active_otp(
        db=db,
        user_id=user.id
    )

    if not otp:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={
                "success": False,
                "message": "OTP not found or already expired"
            }
        )

    if otp.expired_at < datetime.utcnow():
        AuthRepository.delete_otp(db, otp)

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={
                "success": False,
                "message": "OTP expired"
            }
        )

    if otp.code != request.code:
        AuthRepository.increase_attempt(db, otp)

        if otp.attempt_count >= 3:
            AuthRepository.delete_otp(db, otp)

            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={
                    "success": False,
                    "message": "OTP deleted because wrong code 3 times"
                }
            )

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={
                "success": False,
                "message": "Invalid OTP code",
                "remaining_attempts": 3 - otp.attempt_count
            }
        )

    AuthRepository.delete_otp(db, otp)

    access_token = create_access_token({
        "sub": str(user.id),
        "phone_number": user.phone_number
    })

    return LoginResponse(
        success=True,
        message="Login successfully",
        data=LoginData(
            access_token=access_token,
            token_type="bearer",
            user=UserResponse(
                id=user.id,
                name=user.name,
                phone_number=user.phone_number,
                code_country=user.code_country,
            )
        )

    )