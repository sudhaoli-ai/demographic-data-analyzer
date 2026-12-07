from pathlib import Path

import pandas as pd


def calculate_demographic_data(print_data=True):
    df = pd.read_csv(Path(__file__).with_name("adult.data.csv"))
    earns_over_50k = df["salary"].eq(">50K")

    race_count = df["race"].value_counts()
    average_age_men = round(df.loc[df["sex"].eq("Male"), "age"].mean(), 1)
    education = df["education"]
    percentage_bachelors = round(100 * education.eq("Bachelors").mean(), 1)

    higher_education = education.isin(["Bachelors", "Masters", "Doctorate"])
    higher_education_rich = round(100 * earns_over_50k[higher_education].mean(), 1)
    lower_education_rich = round(100 * earns_over_50k[~higher_education].mean(), 1)

    hours = df["hours-per-week"]
    min_work_hours = hours.min()
    rich_percentage = round(100 * earns_over_50k[hours.eq(min_work_hours)].mean(), 1)

    country = df["native-country"]
    income_rate_by_country = earns_over_50k.groupby(country).mean()
    highest_earning_country = income_rate_by_country.idxmax()
    highest_earning_country_percentage = round(
        100 * income_rate_by_country.loc[highest_earning_country], 1
    )

    occupations_in_india = df.loc[country.eq("India") & earns_over_50k, "occupation"]
    top_IN_occupation = occupations_in_india.value_counts().idxmax()

    # DO NOT MODIFY BELOW THIS LINE

    if print_data:
        print("Number of each race:\n", race_count) 
        print("Average age of men:", average_age_men)
        print(f"Percentage with Bachelors degrees: {percentage_bachelors}%")
        print(f"Percentage with higher education that earn >50K: {higher_education_rich}%")
        print(f"Percentage without higher education that earn >50K: {lower_education_rich}%")
        print(f"Min work time: {min_work_hours} hours/week")
        print(f"Percentage of rich among those who work fewest hours: {rich_percentage}%")
        print("Country with highest percentage of rich:", highest_earning_country)
        print(f"Highest percentage of rich people in country: {highest_earning_country_percentage}%")
        print("Top occupations in India:", top_IN_occupation)

    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_education_rich,
        'lower_education_rich': lower_education_rich,
        'min_work_hours': min_work_hours,
        'rich_percentage': rich_percentage,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage':
        highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }
