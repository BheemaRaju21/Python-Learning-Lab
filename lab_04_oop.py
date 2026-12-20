"""Lab 4: Object-Oriented Programming

Complete the classes below, then run:
    python labs/lab_04_oop.py
"""


def check(label, func, expected):
    try:
        got = func()
    except Exception as e:
        print(f"FAIL  {label} -> error: {type(e).__name__}: {e}")
        return
    if got == expected:
        print(f"PASS  {label}")
    else:
        print(f"FAIL  {label} -> got {got!r}, expected {expected!r}")


def check_raises(label, func, exc_type):
    try:
        func()
    except exc_type:
        print(f"PASS  {label}")
    except Exception as e:
        print(f"FAIL  {label} -> raised {type(e).__name__}, expected {exc_type.__name__}")
    else:
        print(f"FAIL  {label} -> no error was raised")


# Exercise 1: BankAccount
class BankAccount:
    """A simple bank account.

    - __init__(owner, balance=0) stores owner and balance
    - deposit(amount) adds to the balance
    - withdraw(amount) subtracts; raise ValueError("Insufficient funds") if amount > balance
    - __str__ returns "<owner>: Rs.<balance>"
    """
    pass


# Exercise 2: Student
class Student:
    """A student with marks.

    - __init__(name) stores the name and starts with an empty list of marks
    - add_mark(mark) appends a mark
    - average() returns the average mark (0 if there are no marks)
    """
    pass


# Exercise 3: Inheritance
class Animal:
    """- __init__(name) stores the name
    - speak() returns "<name> makes a sound"
    """
    pass


class Dog:  # TODO: make Dog inherit from Animal
    """speak() returns "<name> says Woof!" """
    pass


class Cat:  # TODO: make Cat inherit from Animal
    """speak() returns "<name> says Meow!" """
    pass


# Helper scenarios used by the checks (read them, they show how your classes are used)
def scenario_deposit():
    acc = BankAccount("Asha", 100)
    acc.deposit(50)
    return acc.balance


def scenario_withdraw():
    acc = BankAccount("Asha", 100)
    acc.withdraw(30)
    return acc.balance


def scenario_overdraw():
    BankAccount("Asha", 100).withdraw(500)


def scenario_str():
    return str(BankAccount("Asha", 100))


def scenario_default_balance():
    return BankAccount("Ravi").balance


def scenario_average():
    s = Student("Ravi")
    s.add_mark(80)
    s.add_mark(90)
    return s.average()


def scenario_no_marks():
    return Student("Ravi").average()


if __name__ == "__main__":
    check("1. deposit", scenario_deposit, 150)
    check("1. withdraw", scenario_withdraw, 70)
    check_raises("1. withdraw too much raises ValueError", scenario_overdraw, ValueError)
    check("1. __str__", scenario_str, "Asha: Rs.100")
    check("1. default balance", scenario_default_balance, 0)
    check("2. Student average", scenario_average, 85.0)
    check("2. Student with no marks", scenario_no_marks, 0)
    check("3. Animal.speak", lambda: Animal("Leo").speak(), "Leo makes a sound")
    check("3. Dog.speak", lambda: Dog("Bruno").speak(), "Bruno says Woof!")
    check("3. Cat.speak", lambda: Cat("Misty").speak(), "Misty says Meow!")
    check("3. Dog is an Animal", lambda: isinstance(Dog("Bruno"), Animal), True)
