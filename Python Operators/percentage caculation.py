print("Enter your marks")
maths = int(input("Maths: "))
english = int(input("English: "))
science = int(input("Science: "))
ss = int(input("Social Science: "))

sum = maths + english + science + ss
print("Total Marks: ",sum)

percentage = (sum/400)*100
print("Percentage: ",percentage,"%")67