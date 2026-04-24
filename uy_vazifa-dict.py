#1-savol

malumotlar ={
    'ism' : 'aslbek',
    'familiya' : 'xusanboyev',
    'kasb' : 'IT',
    'yosh' : 14
}

print(malumotlar)




# 2-savol



del malumotlar['yosh']

malumotlar['yosh']=15
print(malumotlar)



# 3-savol


malumotlar['manzil'] ='sirdaryo'
print(malumotlar)



# 4-savol



del malumotlar['kasb']
print(malumotlar)




# 5-savol

malumotlar_2 ={'ismi':'',
               'familiyasi':'',
               'yoshi':''}
ism = input("Ismingizni kiriting: ")
familiya = input("Familiyangizni kiriting: ")
yosh = input("Yoshingizni kiriting: ")

malumotlar_2['ismi'] = ism
malumotlar_2['familiyasi'] = familiya
malumotlar_2['yoshi'] = yosh


print(malumotlar_2)


# 6-savol

mahsulotlar ={
    'olma':15000,
    'non':3000,
    'gosht':150000,
    "yog'":18000,
    'guruch':20000
    }

foidalanuvchi = input("Mahsulot nomini kiriting: ")

if foidalanuvchi =='olma':
    print(mahsulotlar['olma'])


elif foidalanuvchi =='non':
    print(mahsulotlar['non'])
    

elif foidalanuvchi =='gosht':
    print(mahsulotlar['gosht'])


elif foidalanuvchi =='yog':
    print(mahsulotlar["yog'"])
    

elif foidalanuvchi =='guruch':
    print(mahsulotlar['guruch'])  
    
else:
    print(f"Afsuski {foidalanuvchi} mavjud emas")   
    
    
    


#7-savol

fanlar ={
    'matematika':90,
    'informatika':85,
    'fizika':78
    }

umumiy_ball = 0

for ball in fanlar.values():
    
    umumiy_ball += ball

print("Umumiy ball:" , umumiy_ball)


print("Eng yuqori qiymatli fan ",max(fanlar))


#9.2-savol

a = {'ism':'Ali'}
b = {'yosh':15}

print(a,b)


#10-savol

