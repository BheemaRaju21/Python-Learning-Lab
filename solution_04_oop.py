"""Solution 4: Object-Oriented Programming

Run:
    python solutions/solution_04_oop.py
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


class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amount

    def __str__(self):
        return f"{self.owner}: Rs.{self.balance}"


class Student:
    def __init__(self, name):
        self.name = name
        self.marks = []

    def add_mark(self, mark):
        self.marks.append(mark)

    def average(self):
        if not self.marks:
            return 0
        return sum(self.marks) / len(self.marks)


class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return f"{self.name} makes a sound"


class Dog(Animal):
    def speak(self):
        return f"{self.name} says Woof!"


class Cat(Animal):
    def speak(self):
        return f"{self.name} says Meow!"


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
