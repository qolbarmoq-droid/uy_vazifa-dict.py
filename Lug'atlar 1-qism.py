# -*- coding: utf-8 -*-
"""
Created on Sun Apr 12 21:16:20 2026

@author: Aslbek
"""

car_0 = {'model':'ferrari','rang':'qizil','nomer':'AB 777 BCD','Ishlab chiqarilgan yili':'2020','narh':'25000'}
print(car_0['model'], car_0['rang'], car_0['nomer'], car_0['Ishlab chiqarilgan yili'], car_0['narh'])
print(car_0)
print(car_0['rang'])
ing_uzb={'apple':'olma', 'remember':'yodlash', 'bread': 'non', 'develoment':'dasturlovchi', 'oqimoq':'reading'}
print(ing_uzb ['apple'], ing_uzb ['remember'], ing_uzb ['oqimoq'])

#Lug'atdagi qiymatlar son (int, float), matn (string), ro'yxat (list, tuple) va hatto boshqa lug'at ham bolishi mumkin.

oqituvchi_0 = {'ism':'rasul israilov', 'yosh': 35, 't_yil':19888}
print(f"{oqituvchi_0['ism'].title()},{oqituvchi_0['t_yil']}-yilda tug'ilgan, {oqituvchi_0['yosh']} yoshda")


oquvchi_1 = {}

oquvchi_1['ism'] = ' azimjon '
oquvchi_1['familiya'] = ' ahrorov '
oquvchi_1['sinf'] = 10
oquvchi_1['yosh'] = 14
oquvchi_1['qiziqish'] = ' IT va Robototexnika '
oquvchi_1['qon guruhi'] = 3
print(oquvchi_1)
print(f"O'quvchi {oquvchi_1['ism'].title()} {oquvchi_1['yosh']} yoshda {oquvchi_1['sinf']}-sinfda o'qiydi ")



oquvchi_1['sinf'] =11
del oquvchi_1['qon guruhi']
print(oquvchi_1)
print(f"O'quvchi {oquvchi_1['ism'].title()} {oquvchi_1['yosh']} yoshda {oquvchi_1['sinf']} sinfda o'qiydi")


oquvchi_1 = {'ism':'Xayrullo Erkinjonov','yosh':15,'t_yil':2008,'Kochasi':'Naftunkor'}
print(oquvchi_1)
del oquvchi_1['t_yil']
print(oquvchi_1)

oquvchi_1['Qiziqish']= ' IT va robototexnika '
oquvchi_1['qon guruhi'] = 3
print(oquvchi_1)
print(f"O'quvchi {oquvchi_1['ism'].title()} {oquvchi_1['yosh']} yoshda {oquvchi_1['sinf']}-sinfda o'qiydi")

oquvchi_1['sinf'] =11
del oquvchi_1['qon guruhi']
print(oquvchi_1)
print(f"O'quvchi {oquvchi_1['ism'].title()} {oquvchi_1['yosh']} yoshda {oquvchi_1['sinf']}-sinfda o'qiydi ")

oquvchi_1={'ism':'Xayrullo Erkinov','yosh':15,'t_yil':2008,'kochasi':'Maftunkor' }
print(oquvchi_1)
del oquvchi_1['t_yil']
print(oquvchi_1)


telefonlar = {
    'ahtem':' iphone x'

    
    }
    
print(telefonlar)
print(telefonlar['ahtem'])


phone = telefonlar['ahtem']
# print(telefon['xasan])


phone = telefonlar['ahtem']
print(f"Ahtem telefoni {phone}")

telefon = telefonlar.get('mirzohid','Bunday ism mavjud emas')

print(telefon)

phone = telefonlar.get('mustafo')
print(telefon)

phone = telefon.get('mustafo')
print(phone)



telefonlar = {
    'ahtem':'redmi a5'}
phone = telefonlar.get('ahtem')
print(phone)


   







