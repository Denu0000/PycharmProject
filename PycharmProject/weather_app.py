import requests

api_avain = '523c007f799c71f01648358d8d703908'

while True:
        kaupunki = input("Enter City (Press enter to exit): ")
        print()

        if kaupunki == '':
            break

        try:
            url = f'http://api.openweathermap.org/data/2.5/weather?q={kaupunki}&appid={api_avain}'

            vastaus = requests.get(url)
            data = vastaus.json()

            lampotila = data["main"]["temp"] - 273.15
            lampotila = round(lampotila, 2)
            kosteus = data["main"]["humidity"]
            saa = data["weather"][0]["description"]
            saa = saa.title()

            print(f'{kaupunki}: {lampotila} °C, {kosteus:} %, {saa}\n')

        except KeyError:
            print("Enter a valid City")
            continue