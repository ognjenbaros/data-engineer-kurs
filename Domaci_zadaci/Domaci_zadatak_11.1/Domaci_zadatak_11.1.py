import requests


# 1. Informacije o svemirskoj stanici

# Napisati funkciju get_space_station() -> dict
# koja preko Open Notify API-ja (http://api.open-notify.org/iss-now.json)
# preuzima trenutnu poziciju Međunarodne svemirske stanice (ISS) i vraća
# rečnik koji sadrži:
#     geografsku širinu (latitude),
#     geografsku dužinu (longitude)


def get_space_station():
    r = requests.get('http://api.open-notify.org/iss-now.json')
    return r.json()['iss_position']

print(get_space_station())

#Output: {'longitude': '-178.1153', 'latitude': '-38.2971'}


###--------------------------------------------------------------------###


# 2. Pretraga univerziteta

# Napisati funkciju get_universities(country: str) -> list
# koja preko Hipolabs API-ja (http://universities.hipolabs.com/search)
# preuzima univerzitete iz zadate države i vraća listu njihovih naziva.

# Koristiti params={'country': country} za prosleđivanje naziva države API-ju.


def get_universities(country: str):
    params = {'country': country}
    r = requests.get('http://universities.hipolabs.com/search', params = params)
    if r.status_code == 200:
        data = r.json()
    else:
        print(f'Error, status_code: {r.status_code}')
    universities = [university['name'] for university in data]
    print(universities)

get_universities('Serbia')

# Output: ['University of Fine Arts Belgrade', 'University of Belgrade', 
# 'European University', 'University of Kragujevac', 'Megatrend University of Applied Sciences', 
# 'Metropolitan University', 'University of Nis', 'Drzavni Univerzitet u Novom Pazaru', 
# 'University of Priština', 'Privredna Akademija (Business Academy)', 'Singidunum University',
# 'International University of Novi Pazar', 'University of Novi Sad']


###--------------------------------------------------------------------###


# 3. Informacije o kursu valuta

# Napisati funkciju get_exchange_rate(base: str, target: str) -> float
# koja preko Frankfurter API-ja (https://api.frankfurter.dev/v1/latest)
# preuzima kurs između dve valute.

# Funkcija treba da vrati koliko jedinica ciljne valute (target) se dobija
# za jednu jedinicu početne valute (base).


def get_exchange_rate(base: str, target: str):
    r = requests.get('https://api.frankfurter.dev/v1/latest', params = f'base: {base}').json()
    return r['rates'][target]

get_exchange_rate('EUR', 'USD')

#Output: 1.0989