import streamlit as st
import pandas as pd

# =========================
# PAGE CONFIG
# =========================

st.set_page_config(
    page_title="Book Recommendation System",
    page_icon="📚",
    layout="wide"
)

# =========================
# LOAD DATA
# =========================

@st.cache_data
def load_data():

    books = pd.read_csv(
        "dataset/Books.csv",
        encoding="latin-1",
        on_bad_lines="skip"
    )

    ratings = pd.read_csv(
        "dataset/Ratings.csv",
        encoding="latin-1",
        on_bad_lines="skip"
    )

    return books, ratings


books, ratings = load_data()

# =========================
# DEBUG DATA
# =========================

st.write("Books Shape:", books.shape)
st.write("Ratings Shape:", ratings.shape)

# =========================
# RENAME COLUMNS
# =========================

books.columns = [
    'ISBN',
    'Book-Title',
    'Book-Author',
    'Year-Of-Publication',
    'Publisher',
    'Image-URL-S',
    'Image-URL-M',
    'Image-URL-L'
]

ratings.columns = [
    'User-ID',
    'ISBN',
    'Book-Rating'
]

# =========================
# MERGE DATA
# =========================

merged_df = ratings.merge(
    books,
    on="ISBN"
)

# =========================
# POPULAR BOOKS
# =========================

rating_count = merged_df.groupby(
    'Book-Title'
).count()['Book-Rating'].reset_index()

rating_count.rename(
    columns={'Book-Rating': 'Num-Ratings'},
    inplace=True
)

avg_rating = merged_df.groupby(
    'Book-Title'
)['Book-Rating'].mean().reset_index()

avg_rating.rename(
    columns={'Book-Rating': 'Avg-Rating'},
    inplace=True
)

popular_df = rating_count.merge(
    avg_rating,
    on='Book-Title'
)

popular_df = popular_df[
    popular_df['Num-Ratings'] >= 50
]

popular_df = popular_df.sort_values(
    'Avg-Rating',
    ascending=False
)

popular_df = popular_df.merge(
    books,
    on='Book-Title'
)

popular_df = popular_df.drop_duplicates(
    'Book-Title'
)

popular_df = popular_df.head(20)

# =========================
# TITLE
# =========================

st.title("📚 Book Recommendation System")

st.write("Top Rated Books")

# =========================
# SEARCH
# =========================

search = st.text_input(
    "Search Book"
)

# =========================
# SEARCH RESULTS
# =========================

if search:

    filtered_books = books[
        books['Book-Title'].str.contains(
            search,
            case=False,
            na=False
        )
    ]

    filtered_books = filtered_books.drop_duplicates(
        'Book-Title'
    ).head(12)

    st.subheader("Search Results")

    cols = st.columns(4)

    for index, row in filtered_books.iterrows():

        with cols[index % 4]:

            st.image(
                row['Image-URL-M'],
                width=150
            )

            st.write(row['Book-Title'])

            st.write(row['Book-Author'])

# =========================
# TOP BOOKS
# =========================

st.subheader("⭐ Top Rated Books")

cols = st.columns(4)

for index, row in popular_df.iterrows():

    with cols[index % 4]:

        st.image(
            row['Image-URL-M'],
            width=150
        )

        st.write(row['Book-Title'])

        st.write(row['Book-Author'])

        st.write(
            f"⭐ {round(row['Avg-Rating'], 2)}"
        )

        st.write(
            f"Votes: {row['Num-Ratings']}"
        )