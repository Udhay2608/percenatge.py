print("Enter Marks Obtained in 4 Subjects: ")
history = int(input("history:"))
english=int(input("english:"))
pe=int(input("pe:"))
geography=int(input("geography:"))

sum=history+english+pe+geography
print("The total marks in english ,history,pe,geography=",sum)

percentage=(sum/400)*100

print("Percenatge mark = ",percentage)
