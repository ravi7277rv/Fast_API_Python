# controllers/user_controller.py


def get_users():
    return [{"id": 1, "name": "Alice"}, {"id": 2, "name": "Bob"}]


def create_user(user: dict):
    return {"message": "User created", "user": user}
