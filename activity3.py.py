hieght = int(input("What is your hieght in centemeteres"))
wieght = int(input("What is your wieght in kilograms"))
bmi = wieght/(hieght/100)**2
if  bmi <=18.4  :
  print("you are under wieght.")
elif  bmi < 24.9:
  print("you are healthy")
elif  bmi < 29.9:
  print("you are overwieght")
elif bmi < 34.9 :
    print("you are severly overwieght")
elif bmi < 39.9 :
    print("you are obese")
else :
    print("you are severly obese")
  