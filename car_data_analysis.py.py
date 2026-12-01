''' Toulouse Business School MSc AIBA

Course: Python for Data Science -- PROJECT
Author: Edna RANGBA NAMSIO
Version: v1.0
'''

"""
PROJECT INSTRUCTIONS
---
Your project shoud :
- import the following packages:
    - matplotlib
    - pandas
- load the dataset into a pandas DataFrame
- have at least one variable defined and printed
- print a filtered dataframe with a comparison operator
- print a filtered dataframe with a boolean operator
- have a for-loop to create a new column to the DataFrame
- display a plot:
    - either a line-plot, a scatter-plot, or a histogram-plot
    - with x-axis and y-axis labels
    - with a title
- have some comments
"""

def main():
    print("Starting the project...")

    # Import packages
    import pandas as pd
    import matplotlib.pyplot as plt

    # Load the dataset into a pandas DataFrame
    cars = pd.read_csv("PYTHON_101/code/cars.csv", index_col=0)

    # Display the DataFrame
    print(cars)

    # Define and print a variable
    average_cars = cars["cars_per_cap"].mean()
    print("Average number of cars per capita:")
    print(average_cars)

    # Filter the DataFrame with a comparison operator
    # Select countries with more than 500 cars per capita
    high_cars = cars[cars["cars_per_cap"] > 500]

    print("Countries with more than 500 cars per capita:")
    print(high_cars)

    # Filter the DataFrame with a boolean operator
    # Select countries with cars per capita between 200 and 700
    selected_cars = cars[
        (cars["cars_per_cap"] > 200) &
        (cars["cars_per_cap"] < 700)
    ]

    print("Countries with cars per capita between 200 and 700:")
    print(selected_cars)

    # Create a new column using a for-loop
    categories = []

    for value in cars["cars_per_cap"]:
        if value > average_cars:
            categories.append("Above average")
        else:
            categories.append("Below average")

    cars["category"] = categories

    # Display the DataFrame with the new column
    print("DataFrame with the new category column:")
    print(cars)

    # Create a histogram
    plt.hist(cars["cars_per_cap"], bins=5)

    # Add labels and a title
    plt.xlabel("Cars per capita")
    plt.ylabel("Number of countries")
    plt.title("Distribution of cars per capita")

    # Display the plot
    plt.show()

    print("... project ended.")


if __name__ == '__main__':
    main()