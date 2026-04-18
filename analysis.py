import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="mobile_money_db"
)

cursor = conn.cursor()

from faker import Faker

fake = Faker()

for _ in range(50):
    cursor.execute(
        "INSERT INTO users (name, country, created_at) VALUES (%s, %s, NOW())",
        (fake.name(), fake.country())
    )

conn.commit()

import random

for user_id in range(1, 51):
    balance = random.randint(100, 5000)
    
    cursor.execute(
        "INSERT INTO accounts (user_id, balance) VALUES (%s, %s)",
        (user_id, balance)
    )

conn.commit()

for _ in range(500):
    account_id = random.randint(1, 50)

    if random.random() < 0.1:
        # FRAUDE
        amount = random.randint(1000, 5000)
        location = fake.country()
    else:
        # NORMAL
        amount = random.randint(10, 200)
        location = "DRC"

    cursor.execute(
        "INSERT INTO transactions (account_id, amount, type, location, created_at) VALUES (%s, %s, %s, %s, NOW())",
        (account_id, amount, "transfer", location)
    )

conn.commit()

import pandas as pd

query = "SELECT * FROM transactions"
df = pd.read_sql(query, conn)

print(df.head())

print(df['amount'].describe())


#visualiation
import matplotlib.pyplot as plt

#les données pour le graphique
normales = df[df['amount'] <= 1000]
fraudes = df[df['amount'] > 1000]

#Création du graphique
labels = ['Normales', 'Suspectes']
counts = [len(normales), len(fraudes)]

plt.figure(figsize=(8, 6))
plt.bar(labels, counts, color=['skyblue', 'red'])

plt.title('Répartition des Transactions (Normales vs Suspectes)')
plt.ylabel('Nombre de transactions')
plt.show()

