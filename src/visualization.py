import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

def plot_energy_distribution(df, energy_col='energy'):
    plt.figure(figsize=(8, 5))
    sns.histplot(df[energy_col], bins=30, kde=True)
    plt.title('Docking Energy Score Distribution')
    plt.xlabel('Energy (kcal/mol)')
    plt.ylabel('Count')
    plt.tight_layout()
    plt.show()

def plot_clustering(df, cluster_col='cluster', energy_col='energy'):
    plt.figure(figsize=(8, 5))
    sns.boxplot(x=cluster_col, y=energy_col, data=df)
    plt.title('Energy by Cluster')
    plt.xlabel('Cluster')
    plt.ylabel('Energy (kcal/mol)')
    plt.tight_layout()
    plt.show()
