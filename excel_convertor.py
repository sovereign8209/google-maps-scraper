import sqlite3
import pandas as pd

conn = sqlite3.connect("leads.db")

query = "SELECT name, phone, website, rating, reviews, city FROM leads"

df = pd.read_sql_query(query, conn)

df.to_excel("dentist_leads.xlsx", index=False)

conn.close()