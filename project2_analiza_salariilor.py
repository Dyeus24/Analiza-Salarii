# Analiza Salariilor
import pandas as pd
import matplotlib.pyplot as plt

def main():
    df = pd.DataFrame({
        'Oras': ['Bucuresti', 'Cluj', 'Timisoara'],
        'Salariu': [5500, 4800, 4500]
    })
    print(df.describe())

if __name__ == "__main__":
    main()
