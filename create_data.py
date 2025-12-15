import pandas as pd
import numpy as np
import pickle

# --- 1. Load Data ---
# IMPORTANT: These paths assume the CSV files are named 'Ratings.csv' and 'Books.csv'
# and are located in the same folder as this script.
try:
    # DEBUG CHECK: Added print statements for debugging purposes
    print("DEBUG CHECK: Attempting to read 'Ratings.csv'")
    ratings = pd.read_csv('Ratings.csv', encoding='latin-1')

    print("DEBUG CHECK: Attempting to read 'Books.csv'")
    # DtypeWarning is common here and can be ignored
    books = pd.read_csv('Books.csv', encoding='latin-1')

except FileNotFoundError:
    print("-------------------------------------------------------")
    print("FATAL ERROR: CSV files not found. Ensure 'Ratings.csv' and 'Books.csv' are in this directory.")
    print("-------------------------------------------------------")
    # Exit the script if files are not found
    exit()

# --- 2. Data Preparation and Aggregation ---

# A. Merge the ratings and books DataFrames on the common key: 'ISBN'.
# This is crucial to add the 'Book-Title' column to the ratings data for grouping.
ratings_with_titles = ratings.merge(books, on='ISBN')

# B. Group ratings by book title and count the number of ratings
# Now we can group by 'Book-Title' because it's available in the merged DataFrame
rating_counts = ratings_with_titles.groupby('Book-Title').count()['Book-Rating'].reset_index()
rating_counts.rename(columns={'Book-Rating': 'num_ratings'}, inplace=True)

# C. Calculate the average rating
avg_ratings = ratings_with_titles.groupby('Book-Title')['Book-Rating'].mean().reset_index()
avg_ratings.rename(columns={'Book-Rating': 'avg_rating'}, inplace=True)

# D. Merge the counts and averages
popular_df = rating_counts.merge(avg_ratings, on='Book-Title')

# E. Filter books: only include those with at least 250 ratings (a common threshold)
popular_df = popular_df[popular_df['num_ratings'] >= 250].sort_values('avg_rating', ascending=False)

# F. Merge with the main books DataFrame again to get the final Image-URL-M (Medium URL)
# Dropping duplicates by 'Book-Title' ensures we only keep one entry (the first one) for each book
popular_df = popular_df.merge(books, on='Book-Title').drop_duplicates('Book-Title', keep='first')

# G. Select and finalize the Top 50 books
popular_df = popular_df[['Book-Title', 'Book-Author', 'Image-URL-M', 'num_ratings', 'avg_rating']].head(50)

# IMPORTANT: Convert the 'avg_rating' column to a float and round for display
popular_df['avg_rating'] = popular_df['avg_rating'].astype(float).round(2)

# --- 3. Save the Final DataFrame using Pickle ---

try:
    # This line creates the 'popular.pkl' file in your project root
    with open('popular.pkl', 'wb') as file:
        pickle.dump(popular_df, file)

    print("-------------------------------------------------------")
    print(f"SUCCESS: 'popular.pkl' created with data for {len(popular_df)} books.")
    print("Next step: Run 'app.py' and check the web page.")
    print("-------------------------------------------------------")

except Exception as e:
    print(f"ERROR: Failed to save popular.pkl: {e}")


