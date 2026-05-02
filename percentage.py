print("Enter Marks Obtained in 4 subjects:")
math = int(input("Math: "))
english = int(input("English: "))
science = int(input("Science: "))
hindi = int(input("Hindi: "))

sum =math+english+science+hindi
percentage = (sum/400)*100
print("sum of math,english,science and hindi = ",sum)

perc = (sum/400)*100

print(end="Percentage Mark =")
print(perc)
