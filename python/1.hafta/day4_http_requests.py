import requests

# GET isteği
res = requests.get("https://jsonplaceholder.typicode.com/posts")
print("Durum:", res.status_code)
print(res.json()[:2])  # İlk iki post

# POST isteği
new_post = {"title": "Merhaba", "body": "Bu bir test", "userId": 1}
res = requests.post("https://jsonplaceholder.typicode.com/posts", json=new_post)
print(res.status_code, res.json())
