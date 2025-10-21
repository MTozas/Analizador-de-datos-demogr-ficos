# demographic_data_analyzer.py

import pandas as pd

# Definimos nombres de columnas según el dataset
column_names = [
    "age", "workclass", "fnlwgt", "education", "education-num",
    "marital-status", "occupation", "relationship", "race", "sex",
    "capital-gain", "capital-loss", "hours-per-week", "native-country", "salary"
]

# Cargamos el CSV
df = pd.read_csv("adult.data.csv", names=column_names, skipinitialspace=True)

# 1. Cantidad de personas por raza
race_count = df['race'].value_counts()

# 2. Edad media de los hombres
average_age_men = round(df[df['sex'] == 'Male']['age'].mean(), 1)

# 3. Porcentaje de personas con licenciatura
percentage_bachelors = round((df['education'] == 'Bachelors').mean() * 100, 1)

# 4. Porcentaje de personas con educación avanzada que ganan >50K
advanced_education = ['Bachelors', 'Masters', 'Doctorate']
higher_education = df[df['education'].isin(advanced_education)]
higher_education_rich = round((higher_education['salary'] == '>50K').mean() * 100, 1)

# 5. Porcentaje de personas sin educación avanzada que ganan >50K
lower_education = df[~df['education'].isin(advanced_education)]
lower_education_rich = round((lower_education['salary'] == '>50K').mean() * 100, 1)

# 6. Número mínimo de horas trabajadas por semana
min_work_hours = df['hours-per-week'].min()

# 7. Porcentaje de personas que trabajan el mínimo de horas y ganan >50K
num_min_workers = df[df['hours-per-week'] == min_work_hours]
rich_percentage = round((num_min_workers['salary'] == '>50K').mean() * 100, 1)

# 8. País con mayor porcentaje de personas que ganan >50K
country_stats = df.groupby('native-country')['salary'].apply(lambda x: (x=='>50K').mean())
highest_earning_country = country_stats.idxmax()
highest_earning_country_percentage = round(country_stats.max() * 100, 1)

# 9. Ocupación más popular de quienes ganan >50K en India
top_IN_occupation = df[(df['native-country'] == 'India') & (df['salary'] == '>50K')]['occupation'].mode()[0]
