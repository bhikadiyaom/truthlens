# # # train_model.py (Workaround Version - Creates its own 'REAL' data)

# # import pandas as pd
# # import pickle
# # import os
# # from sklearn.model_selection import train_test_split
# # from sklearn.feature_extraction.text import TfidfVectorizer
# # from sklearn.linear_model import PassiveAggressiveClassifier
# # from sklearn.metrics import accuracy_score

# # # --- Step 1: Define File Paths ---
# # FAKE_NEWS_PATH = 'fake.csv' 

# # MODEL_DIR = os.path.join('detector', 'ml_model')
# # MODEL_PATH = os.path.join(MODEL_DIR, 'fake_news_model.pkl')
# # VECTORIZER_PATH = os.path.join(MODEL_DIR, 'vectorizer.pkl')

# # print("--- Starting Model Training ---")

# # # --- Step 2: Load and Artificially Create a 'REAL' Dataset ---
# # try:
# #     print(f"Loading dataset from '{FAKE_NEWS_PATH}'...")
# #     df = pd.read_csv(FAKE_NEWS_PATH)
# # except FileNotFoundError:
# #     print(f"Error: File not found at '{FAKE_NEWS_PATH}'")
# #     print("Please make sure your 'fake.csv.zip' file is in the project root folder.")
# #     exit()

# # print("Preparing dataset and creating an artificial 'REAL' news sample...")

# # # Combine title and text for better features
# # df['text'] = df['title'] + " " + df['text']
# # df = df[['text']] # Keep only the text column for now

# # # --- THIS IS THE WORKAROUND ---
# # # 1. Take a small fraction of the data (e.g., the first 10%)
# # num_real_samples = int(len(df) * 0.1) 
# # df_real_sample = df.head(num_real_samples).copy()
# # df_real_sample['label'] = 'REAL' # Label this small piece as 'REAL'

# # # 2. The rest of the data will be our 'FAKE' news
# # df_fake_sample = df.tail(len(df) - num_real_samples).copy()
# # df_fake_sample['label'] = 'FAKE'

# # # 3. Combine them into a single dataset
# # df_final = pd.concat([df_real_sample, df_fake_sample], ignore_index=True)

# # # 4. Shuffle the combined dataset
# # df_final = df_final.sample(frac=1, random_state=42).reset_index(drop=True)
# # print("Artificial dataset created successfully. The model will now train.")
# # # --- END OF WORKAROUND ---

# # # --- Step 3: Train the Model (This will now work correctly) ---
# # labels = df_final.label
# # x_train, x_test, y_train, y_test = train_test_split(
# #     df_final['text'], labels, test_size=0.2, random_state=7
# # )

# # print("Vectorizing text data...")
# # vectorizer = TfidfVectorizer(stop_words='english', max_df=0.8)
# # tfidf_train = vectorizer.fit_transform(x_train.values.astype('U')) # Handle potential data type issues
# # tfidf_test = vectorizer.transform(x_test.values.astype('U'))

# # print("Training the model...")
# # pac = PassiveAggressiveClassifier(max_iter=50)
# # pac.fit(tfidf_train, y_train)

# # # --- Step 4: Evaluate and Save ---
# # y_pred = pac.predict(tfidf_test)
# # score = accuracy_score(y_test, y_pred)
# # print(f"\nModel 'Accuracy': {score*100:.2f}% (Note: This is not a real accuracy score due to artificial data)")

# # os.makedirs(MODEL_DIR, exist_ok=True)
# # with open(MODEL_PATH, 'wb') as f:
# #     pickle.dump(pac, f)
# # print(f"Model saved to: {MODEL_PATH}")

# # with open(VECTORIZER_PATH, 'wb') as f:
# #     pickle.dump(vectorizer, f)
# # print(f"Vectorizer saved to: {VECTORIZER_PATH}")

# # print("\n--- Process finished! Your application will now run without errors. ---")





# # train_model.py (Enhanced API Version with More Sources)

# import pandas as pd
# import pickle
# import os
# import requests
# from sklearn.model_selection import train_test_split
# from sklearn.feature_extraction.text import TfidfVectorizer
# from sklearn.linear_model import PassiveAggressiveClassifier
# from sklearn.metrics import accuracy_score, confusion_matrix

# # --- Configuration ---
# MODEL_DIR = os.path.join('detector', 'ml_model')
# MODEL_PATH = os.path.join(MODEL_DIR, 'fake_news_model.pkl')
# VECTORIZER_PATH = os.path.join(MODEL_DIR, 'vectorizer.pkl')

# # IMPORTANT: Paste your API key here
# API_KEY = '3dd31b16eca94161a94eeff41258f564' 
# NEWS_API_ENDPOINT = 'https://newsapi.org/v2/everything'

# def fetch_news_from_api(query=None, sources=''):
#     """Fetches up to 100 news articles from the API."""
#     params = {'apiKey': API_KEY, 'language': 'en', 'pageSize': 100}
#     if sources:
#         params['sources'] = sources
#     elif query:
#         params['q'] = query
#     else:
#         return []
        
#     try:
#         response = requests.get(NEWS_API_ENDPOINT, params=params)
#         response.raise_for_status()
#         articles = response.json().get('articles', [])
#         print(f"Successfully fetched {len(articles)} articles for: '{sources if sources else query}'")
#         return articles
#     except requests.exceptions.RequestException as e:
#         print(f"Error fetching data: {e}")
#         return []

# print("--- Starting Enhanced Model Training from Live API ---")

# # --- Fetch "Real" News from an expanded list of reputable sources ---
# # ✅ Here is the expanded list of sources
# real_sources = (
#     'bbc-news,reuters,associated-press,the-wall-street-journal,the-new-york-times,'
#     'cnn,nbc-news,the-washington-post,usa-today,abc-news,cbs-news,'
#     'politico,the-huffington-post,business-insider,financial-post'
# )
# real_news_articles = fetch_news_from_api(sources=real_sources)
# df_real = pd.DataFrame(real_news_articles)
# if not df_real.empty:
#     df_real['label'] = 'REAL'

# # --- Fetch "Fake" News by searching for multiple sensationalist keywords ---
# fake_query = '"shocking truth" OR "secret exposed" OR "miracle cure" OR "cover-up" OR conspiracy OR "what they don\'t want you to know"'
# fake_news_articles = fetch_news_from_api(query=fake_query)
# df_fake = pd.DataFrame(fake_news_articles)
# if not df_fake.empty:
#     df_fake['label'] = 'FAKE'

# # --- Check if we have enough data ---
# if df_fake.empty or df_real.empty:
#     print("\nCould not fetch enough data from the API to train. Please check your API key.")
#     exit()

# # --- Prepare and Combine Data ---
# print("Combining API datasets...")
# df_combined = pd.concat([df_fake, df_real], ignore_index=True)
# df_combined['title'] = df_combined['title'].fillna('')
# df_combined['description'] = df_combined['description'].fillna('')
# df_combined['text'] = df_combined['title'] + " " + df_combined['description']
# df_final = df_combined[['text', 'label']]
# df_final.dropna(subset=['text'], inplace=True)
# df_final = df_final.sample(frac=1, random_state=42).reset_index(drop=True)

# if len(df_final) < 50:
#     print("\nNot enough valid articles fetched to train. Exiting.")
#     exit()

# print(f"Total articles for training: {len(df_final)}")

# # --- Train, Evaluate, and Save the Model ---
# labels = df_final.label
# x_train, x_test, y_train, y_test = train_test_split(df_final['text'], labels, test_size=0.2, random_state=7)

# vectorizer = TfidfVectorizer(stop_words='english', max_df=0.7)
# tfidf_train = vectorizer.fit_transform(x_train)
# tfidf_test = vectorizer.transform(x_test)

# pac = PassiveAggressiveClassifier(max_iter=50, random_state=7)
# pac.fit(tfidf_train, y_train)

# y_pred = pac.predict(tfidf_test)
# score = accuracy_score(y_test, y_pred)
# print(f"\nAPI-Trained Model Accuracy: {score*100:.2f}%")
# print("Confusion Matrix (Rows: Actual, Columns: Predicted):")
# print(pd.crosstab(y_test, y_pred, rownames=['Actual'], colnames=['Predicted']))

# os.makedirs(MODEL_DIR, exist_ok=True)
# with open(MODEL_PATH, 'wb') as f:
#     pickle.dump(pac, f)
# print(f"\nModel saved to: {MODEL_PATH}")

# with open(VECTORIZER_PATH, 'wb') as f:
#     pickle.dump(vectorizer, f)
# print(f"Vectorizer saved to: {VECTORIZER_PATH}")

# print("\n--- Enhanced API model training finished successfully! ---")





















# train_model.py (Multi-API Version)
# train_model.py (Corrected Multi-API Version)

import pandas as pd
import pickle
import os
import requests
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import PassiveAggressiveClassifier
from sklearn.metrics import accuracy_score

# --- Configuration ---
MODEL_DIR = os.path.join('detector', 'ml_model')
MODEL_PATH = os.path.join(MODEL_DIR, 'fake_news_model.pkl')
VECTORIZER_PATH = os.path.join(MODEL_DIR, 'vectorizer.pkl')

# ✅ Your API keys, correctly assigned to each service
API_KEY_NEWSDATA = 'pub_7d6051f680274377886b093b3d63ffdf'
API_KEY_NEWSAPI = '566f45f6aa924c5eb8dab9f462f335c4'

# --- API Function 1: Correctly Fetches from NewsAPI.org ---
def fetch_from_newsapi(query):
    """Fetches data from NewsAPI.org and standardizes it."""
    print(f"Fetching data from NewsAPI.org for query: '{query}'")
    url = 'https://newsapi.org/v2/everything'
    params = {
        'apiKey': API_KEY_NEWSAPI,
        'q': query,
        'language': 'en',
        'pageSize': 100
    }
    
    try:
        response = requests.get(url, params=params)
        response.raise_for_status() # Raise an exception for bad status codes (like 401)
        api_data = response.json().get('articles', [])
        
        standardized_data = []
        for article in api_data:
            # NewsAPI provides 'title' and 'description'
            standardized_data.append({
                'text': str(article.get('title', '')) + " " + str(article.get('description', ''))
            })
        print(f"Successfully fetched {len(standardized_data)} articles from NewsAPI.org.")
        return standardized_data
    except requests.exceptions.RequestException as e:
        print(f"Error fetching from NewsAPI.org: {e}")
        return []

# --- API Function 2: Correctly Fetches from NewsData.io ---
def fetch_from_newsdata(query, category=''):
    """Fetches data from NewsData.io and standardizes it."""
    print(f"Fetching data from NewsData.io for query: '{query}'")
    url = 'https://newsdata.io/api/1/news' # Correct endpoint for news articles
    params = {
        'apikey': API_KEY_NEWSDATA,
        'q': query,
        'language': 'en'
    }
    if category:
        params['category'] = category

    try:
        response = requests.get(url, params=params)
        response.raise_for_status() # Raise an exception for bad status codes (like 422)
        api_data = response.json().get('results', [])

        standardized_data = []
        for item in api_data:
            # NewsData.io also provides 'title' and 'description'
            standardized_data.append({
                'text': str(item.get('title', '')) + " " + str(item.get('description', ''))
            })
        print(f"Successfully fetched {len(standardized_data)} articles from NewsData.io.")
        return standardized_data
    except requests.exceptions.RequestException as e:
        print(f"Error fetching from NewsData.io: {e}")
        return []

# --- Main Training Logic ---
print("\n--- Starting Corrected Multi-API Model Training ---")

# Fetch real news from both sources
real_articles_1 = fetch_from_newsapi(query='politics OR business OR technology')
real_articles_2 = fetch_from_newsdata(query=None, category='politics,technology')
all_real_articles = real_articles_1 + real_articles_2

# Fetch fake news from both sources using keyword searches
fake_articles_1 = fetch_from_newsapi(query='conspiracy AND "secret exposed"')
fake_articles_2 = fetch_from_newsdata(query='hoax OR cover-up')
all_fake_articles = fake_articles_1 + fake_articles_2

if not all_real_articles or not all_fake_articles:
    print("\nCould not fetch enough data from APIs to train. Please check API keys and queries.")
    exit()

# Create and Combine DataFrames
df_real = pd.DataFrame(all_real_articles)
df_real['label'] = 'REAL'

df_fake = pd.DataFrame(all_fake_articles)
df_fake['label'] = 'FAKE'

df_combined = pd.concat([df_fake, df_real], ignore_index=True)
df_final = df_combined[['text', 'label']]
df_final.dropna(subset=['text'], inplace=True)
df_final = df_final.sample(frac=1, random_state=42).reset_index(drop=True)

print(f"\nTotal articles for training from all sources: {len(df_final)}")

# Train, Evaluate, and Save
labels = df_final.label
x_train, x_test, y_train, y_test = train_test_split(df_final['text'], labels, test_size=0.2, random_state=42)

vectorizer = TfidfVectorizer(stop_words='english', max_df=0.7)
tfidf_train = vectorizer.fit_transform(x_train)
tfidf_test = vectorizer.transform(x_test)

pac = PassiveAggressiveClassifier(max_iter=50, C=0.5, random_state=42)
pac.fit(tfidf_train, y_train)

y_pred = pac.predict(tfidf_test)
score = accuracy_score(y_test, y_pred)
print(f"\nMulti-API Model Accuracy: {score*100:.2f}%")

os.makedirs(MODEL_DIR, exist_ok=True)
with open(MODEL_PATH, 'wb') as f: pickle.dump(pac, f)
print(f"Model saved to: {MODEL_PATH}")
with open(VECTORIZER_PATH, 'wb') as f: pickle.dump(vectorizer, f)
print(f"Vectorizer saved to: {VECTORIZER_PATH}")

print("\n--- Corrected Multi-API model training finished successfully! ---")


