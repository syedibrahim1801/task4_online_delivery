import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("Dataset.csv")

total_restaurants = len(df)

# 1️⃣ Percentage of restaurants offering online delivery
online_delivery_count = df['Has Online delivery'].value_counts()
online_delivery_percentage = (online_delivery_count / total_restaurants) * 100

print("Percentage of Restaurants Offering Online Delivery:")
print(online_delivery_percentage)

# 2️⃣ Average ratings comparison
average_ratings = df.groupby('Has Online delivery')['Aggregate rating'].mean()
print("\nAverage Ratings Comparison:")
print(average_ratings)

# Bar chart
plt.figure()
average_ratings.plot(kind='bar')
plt.title("Average Rating: Online Delivery vs No Online Delivery")
plt.xlabel("Online Delivery")
plt.ylabel("Average Rating")
plt.show()
