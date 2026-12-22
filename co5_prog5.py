import csv
persons=[
    {'name':'Lata','age':22,'marks':45},
    {'name':'Anil','age':21,'marks':56},
    {'name':'John','age':20,'marks':60}
]
fields=list(persons[0].keys())

with open("persons.csv",'w',newline='') as csvfile:
    obj=csv.DictWriter(csvfile,fieldnames=fields)
    obj.writeheader()
    obj.writerows(persons)

with open("persons.csv","r",newline='') as csvfile:
    reader=csv.DictReader(csvfile)
    for row in reader:
        print(row)
