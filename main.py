people=[]

# حفظ المدعوين و غير المدعوين في متغيرات
confirmed=[]
not_confirmed=[]


friends=input("-Enter the names of attendess friends :").split(" ,")
people.extend(friends)
for x in people:
  print(f"\n{x}")
  a=input("\nIs this person attending (Yes/No) ?").capitalize()
  if a=="Yes":
    # confirmed تخزين المدعو في 
    confirmed.append(x)
    print("Attendance confirmed.")
    print("----")
    print("")
  elif a=="No":
    # not confirmed تخزين المدعو في 
    not_confirmed.append(x)
    print("Attendence not confirmed.")
    print("----")
    print("")

# الاشخاص المدعوين
print(f"-Invited people :{confirmed}")
# الاشخاص الغير المدعوين
print(f"-uninvited people :{not_confirmed}")


print("\nThanks for use the application.")