from flask import Flask, render_template, request
import pickle
import pandas as pd

app = Flask(__name__)

# Load the popular books data
try:
    popular_df = pd.read_pickle('popular.pkl')
except FileNotFoundError:
    print("ERROR: 'popular.pkl' not found. Please run 'create_data.py' first.")
    popular_df = None
except Exception as e:
    print(f"ERROR loading popular.pkl: {e}")
    popular_df = None

@app.route('/')
def index():
    if popular_df is None:
        return "<h1>Error: Book data not loaded. Please check the console.</h1>"

    # Pass the lists of data to the HTML template
    return render_template('index.html',
                           book_name=list(popular_df['Book-Title'].values),
                           author=list(popular_df['Book-Author'].values),
                           image=list(popular_df['Image-URL-M'].values),
                           votes=list(popular_df['num_ratings'].values),
                           rating=list(popular_df['avg_rating'].round(2).values)
                           )

# Add a basic route for the recommendation page (currently without logic)
@app.route('/recommend')
def recommend_ui():
    return render_template('recommend.html')

if __name__ == '__main__':
    app.run(debug=True)