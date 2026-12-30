from requests import get

url = 'https://api.github.com/users/torvalds'

response = get(url)

data = response.json()

print(data["name"])