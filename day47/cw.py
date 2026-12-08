# 1. შექმენით ფუნქცია სახელად greet, რომელსაც გადაეცემა მომხმარებლის სახელი. ფუნქციამ უნდა დააბრუნოს მისალმების ტექსტი,
# რომელშიც გამოყენებული იქნება გადაცემული სახელი.

# 2. შექმენით ფუნქცია სახელად sum_numbers, რომელსაც გადაეცემა ორი რიცხვი. ფუნქციამ უნდა შეკრიბოს ეს რიცხვები და დააბრუნო
# ს მიღებული შედეგი.

# 3. შექმენით ფუნქცია სახელად check_number, რომელსაც გადაეცემა ერთი რიცხვი. თუ რიცხვი დადებითია, ფუნქციამ დააბრუნოს ტექსტი
# "Positive", სხვა შემთხვევაში დააბრუნოს "Negative".

# 4. შექმენით ფუნქცია სახელად check_age, რომელსაც გადაეცემა მომხმარებლის ასაკი. თუ ასაკი 18 ან მეტია, ფუნქციამ დააბრუნოს "Adult",
# სხვა შემთხვევაში დააბრუნოს "Minor".

# 5. შექმენით ფუნქცია სახელად find_max, რომელსაც გადაეცემა სამი რიცხვი. ფუნქციამ უნდა შეამოწმოს if პირობით რომელი რიცხვია 
# ყველაზე დიდი და დააბრუნოს იგი.



#1.
def greet(name):
    return f"გამარჯობა, {name}!"

print(greet("გიორგი"))



#2.
def sum_numbers(a, b):
    return a + b

print(sum_numbers(5, 3))


#3.
def check_number(num):
    if num > 0:
        return "Positive"
    else:
        return "Negative"
    
print(check_number(10)) 
print(check_number(-5))



4.
def check_age(age):
    if age >= 18:
        return "Adult"
    else:
        return "Minor"

print(check_age(20)) 
print(check_age(15))



5.
def find_max(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c

print(find_max(10, 25, 15))






















