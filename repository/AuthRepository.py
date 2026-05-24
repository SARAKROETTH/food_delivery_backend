from sqlalchemy.orm import Session
from datetime import datetime, timedelta
import random

from models.user import User
from models.code_otp import CodeOtp

class AuthRepository:

    # Random Otp Code
    @staticmethod
    def generate_otp_code():
        return str(random.randint(100000, 999999))
    
    #Find User by Phone Number
    @staticmethod
    def find_user_by_phone(
        db: Session,
        phone_number: str
    ):
        return db.query(User).filter(
            User.phone_number == phone_number
        ).first()
    
    #Create User
    @staticmethod
    def create_user(
        db: Session,
        phone_number: str,
        code_country: str
    ):
        user = User(
            name="New User",
            phone_number=phone_number,
            code_country=code_country,
            email_bind=None,
            image_url=None
        )

        db.add(user)
        db.commit()
        db.refresh(user)

        return user
    
    #Delete exprired otp
    @staticmethod
    def delete_expired_otps(db: Session):
        db.query(CodeOtp).filter(
            CodeOtp.expired_at < datetime.utcnow()
        ).delete(
            synchronize_session=False
        )

        db.commit()

    # Delete User otp active 
    @staticmethod
    def delete_user_active_otps(
        db: Session,
        user_id
    ):
        db.query(CodeOtp).filter(
            CodeOtp.user_id == user_id,
            CodeOtp.is_used == False
        ).delete(
            synchronize_session=False
        )

        db.commit()
    #Create Otp
    @staticmethod
    def create_otp(
        db: Session,
        user_id
    ):
        otp_code = AuthRepository.generate_otp_code()

        otp = CodeOtp(
            user_id=user_id,
            code=otp_code,
            start_date=datetime.utcnow(),
            expired_at=datetime.utcnow() + timedelta(minutes=5),
            is_used=False,
            attempt_count=0
        )

        db.add(otp)
        db.commit()
        db.refresh(otp)

        return otp

    #Get Last Active Otp
    @staticmethod
    def get_latest_active_otp(
        db: Session,
        user_id
    ):
        return db.query(CodeOtp).filter(
            CodeOtp.user_id == user_id,
            CodeOtp.is_used == False
        ).order_by(
            CodeOtp.start_date.desc()
        ).first()

    #Increase Attemp
    @staticmethod
    def increase_attempt(
        db: Session,
        otp: CodeOtp
    ):
        otp.attempt_count += 1
        db.commit()
        db.refresh(otp)

        return otp
    
    #delete Otp
    @staticmethod
    def delete_otp(
        db: Session,
        otp: CodeOtp
    ):
        db.delete(otp)
        db.commit()

    
    
