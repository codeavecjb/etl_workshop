import csv
import random
from datetime import datetime, timedelta

data = []
products = ['Laptop', 'Mouse', 'Keyboard', 'Monitor', 'Headphones']
customers = ['John Doe', 'jane smith', 'BOB JONES', 'Alice Brown', 'Charlie Wilson']

for i in range(50):
    sale_date = datetime.now() - timedelta(days=random.randint(1, 30))
    data.append({
        'sale_id': i + 1,
        'date': sale_date.strftime('%Y-%m-%d'),
        'customer': random.choice(customers),
        'product': random.choice(products),
        'quantity': random.randint(1, 5),
        'price': round(random.uniform(10, 500), 2)
    })
with open('sales_data.csv', 'w', newline='') as file:
    writer = csv.DictWriter(file, fieldnames=['sale_id', 'date', 'customer', 'product', 'quantity', 'price'])
    writer.writeheader()
    writer.writerows(data)

print("Sample data created: sales_data.csv")