class User:
    def __init__(self, user_id, name, age, steps):
        self.user_id = user_id
        self.name = name
        self.age = age
        self.steps = steps

    def display(self):
        return (
            f"ID: {self.user_id}, "
            f"Name: {self.name}, "
            f"Age: {self.age}, "
            f"Steps: {self.steps}"
        )