d={}
while True:
    user_input=input().strip()
    if user_input =="done":
        break
    name,price=user_input.split(',')
    price=float(price.strip())
    d[name]=price

for name,price in d.items():
    print(f"{name}: {price}")