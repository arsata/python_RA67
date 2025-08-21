import numpy as np
import pandas as pd

# خواندن داده‌ها فقط با pandas
movies_df = pd.read_csv("movies.csv")
ratings_df = pd.read_csv("ratings.csv")

# ترکیب داده‌ها روی movieId
dataset = pd.merge(movies_df, ratings_df, on="movieId", how="inner")

# --- Task 1.1 ---
print(f"mean rating: {ratings_df['rating'].mean():.2f}")
print(f"median rating: {ratings_df['rating'].median():.2f}")
print(f"standard deviation: {ratings_df['rating'].std():.2f}")

# --- Task 1.2 ---
rating_threshold = float(input("movies rating above: "))
high_rated = ratings_df[ratings_df["rating"] > rating_threshold][["movieId", "rating"]]
print(high_rated)

search_term = input("Enter something about movie (genre, year, name): ")
print(movies_df[movies_df["title"].str.contains(search_term, case=False)])

# --- آماره‌ها بر اساس عنوان فیلم ---
calcu_title_r_status = dataset.groupby("title").agg(
    mean_rating=("rating", "mean"),
    median_rating=("rating", "median"),
    std_rating=("rating", "std")
).reset_index()

rating_threshold2 = float(input("movies rating above: "))
print(calcu_title_r_status[calcu_title_r_status["mean_rating"] > rating_threshold2][["title", "mean_rating"]])

find_term = input("search by year or title: ")
print(movies_df[movies_df["title"].str.contains(find_term, case=False)])

find_term1 = input("search by genre: ")
print(movies_df[movies_df["genres"].str.contains(find_term1, case=False)])

# --- Task 2.1 ---
print(calcu_title_r_status.sort_values("mean_rating", ascending=False)[["title", "mean_rating"]])

# --- فیلتر ژانر ---
movies_df["genre"] = movies_df["genres"].str.split('|')
movies_df_exploded = movies_df.explode("genre")
print(movies_df_exploded.sort_values("genre", ascending=False))

# --- Task 2.2 ---
dataset["year"] = dataset["title"].str.extract(r'\((\d{4})\)')
dataset["genre"] = dataset["genres"].str.split('|')
dataset = dataset.explode("genre")

print(dataset.groupby("year", as_index=False)["rating"].mean())
print(dataset.groupby("genre", as_index=False)["rating"].mean())
