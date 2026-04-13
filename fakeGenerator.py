import pandas as pd
from faker import Faker
import random

fake = Faker()
Faker.seed(42)

# Generate 100 Customers
customers = []
for i in range(1, 101):
    customers.append({
        'customer_id': f'C{str(i).zfill(3)}',
        'first_name': fake.first_name(),
        'last_name': fake.last_name(),
        'email': fake.email(),
        'ssn': fake.ssn()
    })
df_customers = pd.DataFrame(customers)
df_customers.to_csv('customers.csv', index=False)
print("Customers generated!")
# (You can use similar logic for Payments and Orders)