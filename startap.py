import os

import requests,json,csv
from bs4 import BeautifulSoup

header = {
    "Accept":"*/*",
"User-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 Edg/144.0.0.0"
}
for y in range(1,7):
    print('итераций страницы:', y)
    folder_name = f"startaps_{y}"
    if os.path.exists(folder_name):
        print('папка есть')
    else:
        os.mkdir(folder_name)
    url = f"https://unicornbase.ru/startups?page={y}"
    req = requests.get(url,headers=header)
    with open("startap.html","w",encoding="utf-8") as file:
        file.write(req.text)


    count = 0
    with open(f"startap.html","r",encoding="utf-8") as file:
        src = file.read()
    names = []
    silki = []
    soup = BeautifulSoup(src,"lxml")
    start_silka = soup.find_all("div",class_="node widget-element widget hvr-grow-mini css39")
    print(url)
    blocks_startap = soup.find_all("div",class_="node widget-elements widget css37 css38")
    for i in blocks_startap:
        names_startap = i.find_all("div",class_="btn-content")
        for name in names_startap:
            name = name.text.strip()
            for word in name:
                if word in ['/',' ','\"']:
                    name = name.replace(word,'_')
            names.append(name)
    for i in start_silka:
        count+=1
        silka = i.find("a").get("href")
        for j in silka:
            if j in ['(']:
                silka = silka.replace(j,'%28')
            elif j in[')']:
                silka = silka.replace(j,'%29')
        silki.append("https://unicornbase.ru/"+silka)
    info_start = []
    for i in range(count):
        print('Начался итерация:',i+1)
        info_start = []
        req = requests.get(silki[i],headers=header)
        with open(f"{folder_name}/{names[i]}_startap.html","w",encoding="utf-8") as file:
            file.write(req.text)
        with open(f"{folder_name}/{names[i]}_startap.html","r",encoding="utf-8") as file:
            src = file.read()
        soup = BeautifulSoup(src,"lxml")
        name = soup.find_all("div", class_="node widget-text cr-text widget css32")
        opisan = name[0].text.strip()
        opis_cont = name[1].text.strip()
        problem = name[3].text.strip()
        desc_probl = name[4].text.strip()


        info_start.append({
            "opisan":opisan,
            "opis_cont":opis_cont,
            "problem":problem,
            "desc_probl":desc_probl,
            "silka": silki[i],
        })
        with open(f"{folder_name}/{names[i]}_startapp.json","w",encoding="utf-8") as file:
            json.dump(info_start,file,ensure_ascii=False,indent=4)
        print("Итерация завершена,осталось итераций:",count - (i+1))











