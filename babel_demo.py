from babel.numbers import format_decimal

number = 1234567789
print("In the Netherlands we write",
format_decimal(number, locale='en_US'),
"as", 
format_decimal(number, locale='nl_NL'))