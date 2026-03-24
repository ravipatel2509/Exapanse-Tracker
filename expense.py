class Expense:
    """
    A simple class to represent an Expense.
    Using a class satisfies the requirement for 'class and object'.
    """
    def __init__(self, date, category, amount, description, student_name):
        self.date = date
        self.category = category
        self.amount = amount
        self.description = description
        self.student_name = student_name

    def to_dict(self):
        """
        Converts the expense object to a dictionary.
        This makes it easy to store in a list of dictionaries.
        """
        return {
            "date": self.date,
            "category": self.category,
            "amount": self.amount,
            "description": self.description,
            "student_name": self.student_name
        }
