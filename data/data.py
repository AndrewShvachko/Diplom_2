import random
import string


class DataHelper:
    @staticmethod
    def generate_random_string(length):
        letters = string.ascii_lowercase
        return ''.join(random.choice(letters) for i in range(length))
    
    @staticmethod
    def generate_email():
        return f"test_{DataHelper.generate_random_string(10)}@example.com"
    
    @staticmethod
    def generate_password():
        return DataHelper.generate_random_string(10)
    
    @staticmethod
    def generate_name():
        return f"TestUser_{DataHelper.generate_random_string(8)}"
    

    @staticmethod
    def get_valid_ingredients():
        return [
            "61c0c5a71d1f82001bdaaa6d",  
            "61c0c5a71d1f82001bdaaa6f",  
            "61c0c5a71d1f82001bdaaa72",  
        ]
    
    @staticmethod
    def get_invalid_ingredients():
        return ["invalid_id_123", "wrong_hash_456"]




class ResponseMessages:
    
    USER_EXISTS = "User already exists"
    REQUIRED_FIELDS = "Email, password and name are required fields"
    INVALID_CREDENTIALS = "email or password are incorrect"
    UNAUTHORIZED = "You should be authorised"
    INGREDIENTS_REQUIRED = "Ingredient ids must be provided"

    