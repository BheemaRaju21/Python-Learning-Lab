# Lesson 4: Object-Oriented Programming (OOP)

## The big idea
A **class** is a blueprint. An **object** is something built from that blueprint. Objects bundle data (attributes) and actions (methods) together.

```python
class Dog:
    def __init__(self, name):
        self.name = name          # attribute

    def bark(self):               # method
        return f"{self.name} says Woof!"

d = Dog("Bruno")
print(d.bark())    # Bruno says Woof!
```

## Key words
- `__init__`: the constructor, runs when the object is created.
- `self`: the object itself. It is always the first parameter of a method.
- **Attribute**: a variable that belongs to the object (`self.name`).
- **Method**: a function that belongs to the class.

## Default values and changing state

```python
class Counter:
    def __init__(self, start=0):
        self.value = start

    def increase(self):
        self.value += 1

c = Counter()
c.increase()
print(c.value)   # 1
```

## `__str__`: how an object prints

```python
class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __str__(self):
        return f"({self.x}, {self.y})"

print(Point(2, 3))   # (2, 3)
```

## Inheritance
A child class reuses and extends a parent class.

```python
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return f"{self.name} makes a sound"

class Cat(Animal):
    def speak(self):                 # override
        return f"{self.name} says Meow!"

print(Cat("Misty").speak())
```

`isinstance(Cat("Misty"), Animal)` is `True`.

## Raising errors inside methods

```python
def withdraw(self, amount):
    if amount > self.balance:
        raise ValueError("Insufficient funds")
    self.balance -= amount
```

## The four ideas to remember
1. **Encapsulation**: keep data and the methods that use it together.
2. **Abstraction**: hide details, show a simple interface.
3. **Inheritance**: reuse code from a parent class.
4. **Polymorphism**: the same method name behaves differently in different classes.

## Common mistakes
- Forgetting `self` in method definitions or when using attributes.
- Forgetting the brackets when creating an object: `Dog("Bruno")`, not `Dog`.

## Lab
Open `labs/lab_04_oop.py` and complete the exercises.
