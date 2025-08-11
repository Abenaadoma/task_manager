#Ask user to input their score as a number
#If score is between 90 to 100 (inclusive) print grade A
#If score is  between 80 to 89 (inclusive) print grade B
#If score is between 70 to 79 (inclusive) print grade C
#If score is between 60 to 69 (inclusive) print grade D
#If score is between 0 to 59 (inclusive) print grade F
number=input("enter score   :")
if int(number) >= 90 and int(number) <= 100:
    print("Grade A")
if int(number) >= 80 and int(number) <= 89:
     print("Grade B")
if int(number) >= 70 and int(number) <= 79:
     print("Grade C")
if int(number) >= 60 and int(number) <= 69:
     print("Grade D")
if int(number) >=0 and int(number) <= 59:
     print("Grade F")