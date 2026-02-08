import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress
import numpy as np

def draw_plot():
    df = pd.read_csv('epa-sea-level.csv')

    df = df.dropna(subset=['Year', 'CSIRO Adjusted Sea Level'])

    fig, ax = plt.subplots(figsize=(10, 6))

    ax.scatter(df['Year'], df['CSIRO Adjusted Sea Level'], color='blue', s=10, label='Actual Data')

    slope_all, intercept_all, r, p, se = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    
    years_all = np.arange(1880, 2051)
    
    ax.plot(years_all, slope_all * years_all + intercept_all, color='red', linewidth=2, label='Linear Fit (1880-2050)', zorder=3)

    
    df_recent = df[df['Year'] >= 2000]
    
    slope_rec, intercept_rec, r_r, p_r, se_r = linregress(df_recent['Year'], df_recent['CSIRO Adjusted Sea Level'])
    
    years_rec = np.arange(2000, 2051)
    
    ax.plot(years_rec, slope_rec * years_rec + intercept_rec, color='green', linewidth=2, label='Recent Fit (2000-2050)', zorder=4)


    ax.set_xlabel('Year')
    ax.set_ylabel('Sea Level (inches)')
    ax.set_title('Rise in Sea Level')
    ax.legend()

    
    plt.savefig('sea_level_plot.png')
    plt.show()
    
    return ax

if __name__ == "__main__":
    draw_plot()