student=[{"id":1,"name":"a","standard":1},{"id":2,"name":"b","standard":2}]
std=int(input("enter  the standard"))
print("student in standar",std,":")
for i in student:
    if i["standard"]==std:
        print(i["name"])
        