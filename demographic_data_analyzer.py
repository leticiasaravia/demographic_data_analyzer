import pandas as pd

def calculate_demographic_data(print_data=True):
    # Ler os dados do arquivo CSV
    df = pd.read_csv("adult.data.csv")

    # 1. Quantidade de pessoas por raça
    race_count = df['race'].value_counts()

    # 2. Média de idade dos homens
    average_age_men = round(df[df['sex'] == 'Male']['age'].mean(), 1)

    # 3. Percentual de pessoas com diploma de Bacharelado (Bachelors)
    percentage_bachelors = round((df['education'].value_counts(normalize=True)['Bachelors'] * 100), 1)

    # 4. Educação avançada = Bachelors, Masters ou Doctorate
    higher_education = df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])
    lower_education = ~higher_education  # todo o resto

    # Percentual dos que ganham >50K
    higher_education_rich = round((df[higher_education]['salary'] == '>50K').mean() * 100, 1)
    lower_education_rich = round((df[lower_education]['salary'] == '>50K').mean() * 100, 1)

    # 5. Número mínimo de horas trabalhadas por semana
    min_work_hours = df['hours-per-week'].min()

    # 6. Percentual de ricos entre os que trabalham o mínimo
    num_min_workers = df[df['hours-per-week'] == min_work_hours]
    rich_percentage = round((num_min_workers['salary'] == '>50K').mean() * 100, 1)

    # 7. País com maior % de pessoas que ganham >50K
    country_stats = df.groupby('native-country')['salary'].value_counts(normalize=True).unstack()
    country_stats = (country_stats['>50K'] * 100).sort_values(ascending=False)

    highest_earning_country = country_stats.idxmax()
    highest_earning_country_percentage = round(country_stats.max(), 1)

    # 8. Ocupação mais comum na Índia para pessoas com >50K
    india_occupations = df[(df['native-country'] == 'India') & (df['salary'] == '>50K')]
    top_IN_occupation = india_occupations['occupation'].value_counts().idxmax()

    # Retorna os dados (usado nos testes automáticos)
    if print_data:
        print("Quantidade de cada raça:\n", race_count) 
        print("Média de idade dos homens:", average_age_men)
        print(f"Percentual com Bacharelado: {percentage_bachelors}%")
        print(f"Percentual com educação avançada que ganham >50K: {higher_education_rich}%")
        print(f"Percentual sem educação avançada que ganham >50K: {lower_education_rich}%")
        print(f"Mínimo de horas trabalhadas: {min_work_hours} horas/semana")
        print(f"Percentual de ricos entre quem trabalha menos: {rich_percentage}%")
        print("País com maior percentual de ricos:", highest_earning_country)
        print(f"Maior percentual de ricos em um país: {highest_earning_country_percentage}%")
        print("Ocupação mais comum na Índia para >50K:", top_IN_occupation)

    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_education_rich,
        'lower_education_rich': lower_education_rich,
        'min_work_hours': min_work_hours,
        'rich_percentage': rich_percentage,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage': highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }
