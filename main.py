son1=float(input("Son kiriting: "))
son2=float(input("Son kiriting: "))
if  son1 > 0:
    print("Bu musbat son.")
elif son2 < 0:
    print("Bu manfiy son.")
else:
    print("Bu nolga teng.")
yosh=int(input("Yoshingizni kiriting: "))
if yosh > 18:
    print("Xush kelibsiz!.")
elif yosh < 18:
    print("Yoshingiz yetarli emas.")
son3=float(input("Son yozing: "))
son4=float(input("Son yozing: "))
if son3 > 0 and son4 > 0:
    if son3 > son4:
        print("Son3 son4 ga qaraganda katta")
    if son3 < son4:
        print("Son3 son4 ga qaraganda kichik")
    if son3 == son4:
        print("Son3 son4 ga teng")
else:
    print("ikkala sondan biri manfiy.")
loginparol=(input("login parolingizni kiriting: "))
parol=int(input("parolingizni kiriting: "))
if loginparol=="Sevara" and parol==20130410:
    print("Tizimga xush kelibsiz!")
else:
    print("Xato login yoki parol")
