import requests
from pprint import pprint
import json

url = 'https://jsonplaceholder.typicode.com/posts/1'

req_body = {'body': 'hello my friend',
 'title': 'Akash Kishore Mukhia'}

response = requests.get(url)
# data = json.loads(response.text)
# print(data[0])
d = json.loads(response.text)
print(d['userId'])





# response = requests.post(url, req_body)

# print(response.status_code)
# data = response.json()
# print(data)

# id = data['id']

# response = requests.get(url, params={'id': 1})

# print(response.status_code)
# # pprint(response.headers)
# pprint(response.json())

