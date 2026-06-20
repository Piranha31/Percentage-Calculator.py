print("enter the marks of four subjects below out of 100:")
maths = int(input("maths :"))
science = int(input("science :"))
computer = int(input("computer :"))
english = int(input("english :"))

sum = maths + english + science + computer
print("sum of all subjects is :", sum)
perc = (sum/100)*100
print(end = "percentage mark :")
print(perc)