import re
from datetime import datetime

class UserValidation:
    
    @staticmethod
    def validate_email(email: str) -> bool:
        """Validates if the provided email is in a proper format."""
        if email is None:
            return False
        
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return bool(re.match(pattern, email))
    
    @staticmethod
    def validate_username(username: str) -> bool:
        """Validates username (3-20 chars, letters/numbers/underscore only)."""
        if username is None:
            return False
        
        pattern = r'^[a-zA-Z0-9_]{3,20}$'
        return bool(re.match(pattern, username))
    
    @staticmethod
    def validate_phone_number(phone: str) -> bool:
        """Validates Egyptian phone number."""
        if phone is None:
            return False
        
        phone = phone.replace(' ', '').replace('-', '')
        
        if not phone.isdigit():
            return False
        
        if len(phone) == 11:
            valid_prefixes = ['010', '011', '012', '015']
            return any(phone.startswith(prefix) for prefix in valid_prefixes)
        
        elif len(phone) == 12:
            if phone.startswith('20'):
                second_prefix = phone[2:5]  
                valid_second_prefixes = ['010', '011', '012', '015']
                return any(second_prefix == prefix for prefix in valid_second_prefixes)
        
        return False
    
    @staticmethod
    def validate_national_id(nationalid: str) -> bool:
        """Validates Egyptian national ID (14 digits with valid date and governorate code)."""
        if nationalid is None:
            return False
        
        if not nationalid.isdigit() or len(nationalid) != 14:
            return False
        
        centurycode = nationalid[0]
        if centurycode not in ['2', '3']:
            return False
        
        year = nationalid[1:3]
        month = nationalid[3:5]
        day = nationalid[5:7]
        
        if not (1 <= int(month) <= 12):
            return False
        
        if not (1 <= int(day) <= 31):
            return False
        
        governoratecode = nationalid[7:9]
        if not (1 <= int(governoratecode) <= 88):
            return False
        
        return True