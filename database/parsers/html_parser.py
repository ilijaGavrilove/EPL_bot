from csv_parser import get_player_names
import requests
from lxml import html, etree
from time import sleep
from unidecode import unidecode
import re
from pathlib import Path

qualities = ["gold", "silver", "bronze"]
alter_name_countries = ["Brazil", "Spain", "Portugal", "Korea Republic", "China PR"]
pattern_player_name = r"class\=\"table-player-name\">(?P<PLAYER_NAME>[^<]+)"
pattern_futbin_rating = r">(?P<FUTBIN_RATING>\d\d\.\d)<"
pattern_country = r"<div class=\"playercard-s-26-img-column\">.*?class=\"nation\".*?title=\"(?P<COUNTRY>\w+)\""
pattern_alter_name = r"<div class=\"playercard-26 playercard-s pointer-events-none extra-small-card\".*?><img\salt=.*?><img\salt=\"(?P<ALTER_NAME>[^\"]+)"
result = {}


def parseHtml():
    for quality in qualities:
        page = 1
        while True:
            response = requests.get(f"https://www.futbin.com/players?page={page}&league=13%2C53%2C31%2C19%2C16&version={quality}&position=LB%2CCB%2CRB%2CCAM%2CCM%2CCDM%2CRM%2CLM%2CST%2CRW%2CLW&pos_type=all")
            sleep(3)
            print(response)
            while response.status_code == 429:
                sleep(3)
                response = requests.get(f"https://www.futbin.com/players?page={page}&league=13%2C53%2C31%2C19%2C16&version={quality}&position=LB%2CCB%2CRB%2CCAM%2CCM%2CCDM%2CRM%2CLM%2CST%2CRW%2CLW&pos_type=all")    

            try:
                player_names = re.findall(pattern_player_name, response.text, flags=re.MULTILINE)
                futbin_ratings = re.findall(pattern_futbin_rating, response.text, flags=re.MULTILINE)
                countries = re.findall(pattern_country, response.text, flags=re.MULTILINE)
                alter_names = re.findall(pattern_alter_name, response.text, flags=re.MULTILINE)

                print(player_names)
                print(futbin_ratings) 
                for i in range(len(player_names)):
                    futbin_rating = float(futbin_ratings[i])
                    if countries[i] in alter_name_countries:
                        player_name = alter_names[i]
                    else:
                        player_name = player_names[i]    
                    result[player_name] = futbin_rating     
                        
            except Exception as e:
                print(e, player_name, futbin_rating)

            print(quality, page)
            page += 1
            if not('class="table-player-name">' in response.text):
                break

    script_dir = Path(__file__).parent
    file_path = script_dir / "futbin_ratings.txt"    
    with open (file_path, "a") as file:
        file.write(str(result))





"""
pattern = r"\<div class=\"playercard-26-futbin-rating\"\>(?P<futbinRating>\d\d\.\d)"
player_names = get_player_names()
serialized_player_names = []
for i in range(len(player_names)):
    serialized_player_names.append(unidecode(player_names[i].replace(" ", "-").replace("'", "").lower()))

correct_card_types = ["Gold Rare", "Gold Non-rare", "Silver Rare", "Silver Non-rare", "Bronze Rare", "Bronze Non-rare"]


for i in range(57, len(player_names)):
    for j in range(248, 50000):
        response = requests.get(f'https://www.futbin.com/26/player/{j}/{serialized_player_names[i]}.html')
        print(j, response.status_code, player_names[i])
        while response.status_code == 429:
            response = requests.get(f'https://www.futbin.com/26/player/{j}/{serialized_player_names[i]}.html')
            print(j, response.status_code, player_names[i])
        correct = False
        for correct_card_type in correct_card_types:
            if correct_card_type in response.text:
                correct = True
                break    
        if response.status_code == 200 and player_names[i] in response.text and correct:
            try:
                futbin_rating = re.search(pattern, response.text).groupdict()["futbinRating"]
                print(player_names[i], j, futbin_rating)
            except AttributeError:
                futbin_rating = None
                print(player_names[i], j, futbin_rating)

            script_dir = Path(__file__).parent
            file_path = script_dir / "futbin_ratings.txt"    
            with open (file_path, "a") as file:
                file.write(f"{player_names[i]}|{j}|{futbin_rating}\n")
            break
            
"""

parseHtml()