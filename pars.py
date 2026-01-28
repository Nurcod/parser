import csv

from bs4 import BeautifulSoup
import requests, json

header = {
    "Accept": "*/*",
"User-agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 Edg/144.0.0.0"
          }
#
# url = "https://health-diet.ru/table_calorie/?utm_source=leftMenu&utm_medium=table_calorie"
# req = requests.get(url, headers=header)

# with open('pars.html',"w",encoding='utf-8') as file:
#     file.write(req.text)


dicta = {}
with open("pars.html", "r",encoding='utf-8') as file:
    src = file.read()
soup = BeautifulSoup(src,"lxml")
name = soup.find_all(class_="mzr-tc-group-item-href")
# for i in name:
#     category_name = i.text
#     category_silka = "https://health-diet.ru" + i.get('href')
#     for j in category_name:
#         if j in [',',' ','-','\'']:
#             category_name = category_name.replace(j,'_')
#     dicta[category_name] = category_silka

# with open('hran.json','w',encoding='utf-8') as file:
#     s = json.dump(dicta,file,indent = 4,ensure_ascii = False)

with open('hran.json','r',encoding='utf-8') as file:
    jos = json.load(file)
count = 0
for name,href in jos.items():
    req = requests.get(href,headers=header)
    print(name)

    with open('indexation.html','w',encoding='utf-8') as file:
        file.write(str(req.text))
    with open('indexation.html','r',encoding='utf-8') as file:
        src = file.read()
    soup = BeautifulSoup(src,"lxml")
    title = soup.find('table').find_all('th')
    alert = soup.find(class_="uk-alert-danger")
    if alert is not None:
        continue

    with open(f"food/{count}_{name}.csv",'w',encoding='utf-8') as file:
        writer = csv.writer(file,delimiter=',',lineterminator='\n')
        writer.writerow((title[0].text,
            title[1].text,
            title[2].text,
            title[3].text,
            title[4].text))
    data = soup.find('table',class_="uk-table mzr-tc-group-table uk-table-hover uk-table-striped uk-table-condensed").find('tbody').find_all('tr')
    prod_info = []
    for i in data:
        datas = i.find_all('td')
        title = datas[0].text
        kalor = datas[1].text
        belk = datas[2].text
        fat = datas[3].text
        uglyvod = datas[4].text

        prod_info.append({
            "title": title,
            "kalor": kalor,
            "belk": belk,
            "fat":fat,
            "uglyvod":uglyvod,
        })
        with open(f"food/{count}_{name}.json","w",encoding='utf-8') as file:
            json.dump(prod_info,file,ensure_ascii=False,indent=4)
        with open(f"food/{count}_{name}.csv",'a',encoding='utf-8') as file:
            writer = csv.writer(file,delimiter=',',lineterminator='\n')
            writer.writerow((title,kalor,belk,fat,uglyvod))


    count +=1
