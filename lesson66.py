import warnings

class AgeError(Exception):
    pass

print("добро пожаловать в кофейню в можете здесь работать !")
age = int(input("введите возраст: "))

if (age < 18 and age >= 16):
    warnings.warn("вы можете работать молодцы", UserWarning)
if (age < 16):
    raise AgeError("вы не можете работать") 


print("тепер вы можете работать")