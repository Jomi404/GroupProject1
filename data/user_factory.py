from data.user import User

class UserFactory:
    @staticmethod
    def custom_user(username: str, password: str, role: str = 'user') -> User:
        return User(username, password, role)
    
    @staticmethod
    def empty_user() -> User:
        return User(username = "", password = "", role = "user")