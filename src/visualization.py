import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/traffic_accidents_dataset.csv")

plt.figure(figsize=(8,5))
sns.countplot(x="Severity",data=df)
plt.title("Accident Severity Distribution")
plt.show()