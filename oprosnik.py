import requests
import re

from bs4 import BeautifulSoup
with open('index.html',encoding="utf-8") as f:
    src = f.read()

soup = BeautifulSoup(src, 'lxml')
date = soup.find_all("a", class_="row-item link link-hover")
slovar = {}
slovar2 = {}
weather = soup.find("div",class_="values")
count = 0;
maxi = []
mini = []
print(soup.title)
for  i in weather:
    maxim = i.find('div',class_='maxt').find('temperature-value').get('value')
    minim = i.find('div',class_='mint').find('temperature-value').get('value')
    maxi.append(maxim)
    mini.append(minim)
del slovar
mass = ["вт","ср","чт","пт","сб","вс","пн"]

count = 27
j = 0
for i in range(len(maxi)):
    print(mass[j],":",count)
    print('высокая',maxi[i])
    print('низкая',mini[i])
    count += 1
    j += 1
    if j == 7:
        j = 0
    if count == 32:
        count = 1

