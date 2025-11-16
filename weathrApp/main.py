import requests
import json

city = input('Enter the city name: ')

url = f'http://api.weatherapi.com/v1/current.json?key=d3bffe50bcb14cf8ba3112418251311&q={city}'

r = requests.get(url)
# print(r.text)
wdict = json.loads(r.text)
print(wdict['current']['temp_c'])
