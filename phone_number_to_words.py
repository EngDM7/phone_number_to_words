phone = input("Phone number: ")
phone_number_word = ""
numbers = {
    "0" : "zero ",
    "1" : "one ",
    "2" : "two ",
    "3" : "three ",
    "4" : "four ",
    "5" : "five ",
    "6" : "six ",
    "7" : "seven ",
    "8" : "eight ",
    "9" : "nine "

}

for digit in phone :
    digit_word = numbers.get(digit)
    phone_number_word+=digit_word

print(phone_number_word)