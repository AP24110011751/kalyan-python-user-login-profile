name=input("Enter ur username: ")
email=input("Enter ur email: ")
number=input("Enter ur phone number: ")
age = input("Enter ur age: ")
userprofile = False
if name.count(" ") >= 1 and name[0] != " " and name[-1] != " ":
 userprofile=True
 if email.count("@")==1 and email.count(".")>=1  and email[0]!="@" :
   userprofile=True
if number.isdigit() and len(number)==10 and number[0]!=0:
 userprofile=True
if age.isdigit()  :
    age2=int(age)
if age2 >= 18 and age2 <= 60 :
 userprofile=True
if userprofile:
    print("userprofile valid")
else:
    print("userprofile invalid")