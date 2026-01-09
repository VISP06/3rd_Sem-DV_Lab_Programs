
import time

greeting=input("Enter your name: ")
print(f"Hello {greeting}, welcome to python")

percentage=float(input("Percentage scorded by you in 10th grade: "))
if percentage >= 85 :
    print(f"{percentage}, not bad.")
else:
    print(f"Only {percentage}? You need to improve.")

ext_marks = [45, 67, 89, 76, 98]
inter_marks = [34, 44, 48, 29, 36]

for i in range(len(ext_marks)):  # Looping through indices
    total = ext_marks[i] + inter_marks[i] 
    print(total)

for i in range(10, 0, -1):
    time.sleep(1)
    print(i)
    
print("Happy new year!")

ext_marks = [45, 67, 89, 76, 98]
inter_marks = [34, 44, 48, 29, 36]

for i in range(len(ext_marks)):  # Looping through indices
    total = ext_marks[i] + inter_marks[i]  # Adding corresponding elements
    print(total)
Weather= str(input("How is the weather today? "))
if(Weather=="Rainy"):
    print("All plans have been cancelled")
else:  
    print("All plans will proceed as schedueled")

age=19
while(age>=18):
    print("You are of age, you are allowed to buy this.")
    break
if age<18:
    print("Come back when you are 18!")
    