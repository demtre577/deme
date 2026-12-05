# 1) შექმენი Dictionary სახელად student, რომელშიც შეინახავ მოსწავლის სახელს, ასაკს და კლასს. შემდეგ დაამატე ახალი Key city,
# რომელშიც შეინახავ ქალაქის სახელს. დაბეჭდე განახლებული Dictionary.

# 2) შექმენი Dictionary სახელად car, რომელშიც შეინახავ მანქანის ბრენდს, მოდელს, გამოშვების წელს და ფერს. შემდეგ წაშალე 
# Dictionary-დამ color Key და დაბეჭდე განახლებული Dictionary.

# 3) შექმენი Dictionary სახელად book, რომელშიც შეინახავ წიგნის სათაურს, ავტორს და გვერდების რაოდენობას. მომხმარებელს შემოატანინე 
# ინფორმაცია და შეამოწმე in ოპერატორის გამოყენებით, არსებობს თუ არა მის მიერ შეყვანილი Key ობიექტში. დაბეჭდე შესაბამისი შეტყობინება.

# 4) შექმენი Dictionary სახელად phone, რომელშიც შეინახავ ტელეფონის ბრენდს, მოდელს და ფასს. შემდეგ შეცვალე ტელეფონის ფასი
# და მოდელი ახალი მნიშვნელობებით. დაბეჭდე განახლებული Dictionary.

# 5) შექმენი Dictionary სახელად game, რომელშიც შეინახავ თამაშის სახელს, ჟანრს და რეიტინგს. შემდეგ:
# დაამატე ახალი Key developer, რომელშიც შეინახავ თამაშის შემქმნელის სახელს.
# შეამოწმე in ოპერატორით, არსებობს თუ არა rating Key.
# წაშალე genre Key.
# შეცვალე თამაშის სახელი.
# დაბეჭდე საბოლოო ობიექტი.




#1)
student = {
    "name": "გიორგი",
    "age": 15,
    "grade": 10
}
student["city"] = "ახალციხე"
print(student)



#2)
car = {
    "brand": "Toyota",
    "model": "Camry",
    "year": 2020,
    "color": "შავი"
}
del car["color"]
print(car)




#3)
book = {
    "title": "ვეფხისტყაოსანი",
    "author": "შოთა რუსთაველი",
    "pages": 350
}

key = input("შეიყვანეთ შესამოწმებელი key (მაგ: title, author, pages): ")
if key in book:
    print("ეს key არსებობს ობიექტში.")
else:
    print("ეს key არ არსებობს ობიექტში.")



#4)
phone = {
    "brand": "Samsung",
    "model": "Galaxy S23",
    "price": 2000
}
phone["model"] = "Galaxy S24"
phone["price"] = 2500
print(phone)



#5)
game = {
    "name": "The Witcher 3",
    "genre": "RPG",
    "rating": 9.8
}
game["developer"] = "CD Projekt Red"
if "rating" in game:
    print("rating key არსებობს.")
else:
    print("rating key არ არსებობს.")
del game["genre"]
game["name"] = "Cyberpunk 2077"
print(game)






























