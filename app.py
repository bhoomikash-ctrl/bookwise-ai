import streamlit as st


st.set_page_config(
    page_title="BookWise AI",
    page_icon="📚",
    layout="wide"
)

st.title("📚 BookWise AI")
st.subheader("A Student Book Recommendation System")

st.write(
    "Choose a book you like, and BookWise AI will recommend "
    "books with similar genres and themes."
)


books = [
    {
        "title": "Harry Potter and the Philosopher's Stone",
        "author": "J. K. Rowling",
        "features": ["fantasy", "magic", "adventure", "school", "friendship"]
    },
    {
        "title": "Harry Potter and the Chamber of Secrets",
        "author": "J. K. Rowling",
        "features": ["fantasy", "magic", "adventure", "mystery", "friendship"]
    },
    {
        "title": "The Hobbit",
        "author": "J. R. R. Tolkien",
        "features": ["fantasy", "adventure", "dragons", "journey"]
    },
    {
        "title": "The Lord of the Rings",
        "author": "J. R. R. Tolkien",
        "features": ["fantasy", "adventure", "magic", "epic", "journey"]
    },
    {
        "title": "Percy Jackson and the Lightning Thief",
        "author": "Rick Riordan",
        "features": ["fantasy", "adventure", "mythology", "greek gods"]
    },
    {
        "title": "The Hunger Games",
        "author": "Suzanne Collins",
        "features": ["dystopian", "science fiction", "survival", "adventure"]
    },
    {
        "title": "Catching Fire",
        "author": "Suzanne Collins",
        "features": ["dystopian", "science fiction", "survival", "rebellion"]
    },
    {
        "title": "Divergent",
        "author": "Veronica Roth",
        "features": ["dystopian", "science fiction", "adventure", "society"]
    },
    {
        "title": "1984",
        "author": "George Orwell",
        "features": ["dystopian", "politics", "society", "science fiction"]
    },
    {
        "title": "Animal Farm",
        "author": "George Orwell",
        "features": ["politics", "society", "satire", "classic"]
    },
    {
        "title": "The Martian",
        "author": "Andy Weir",
        "features": ["science fiction", "space", "survival", "adventure"]
    },
    {
        "title": "Dune",
        "author": "Frank Herbert",
        "features": ["science fiction", "space", "politics", "adventure"]
    },
    {
        "title": "Project Hail Mary",
        "author": "Andy Weir",
        "features": ["science fiction", "space", "adventure", "friendship"]
    },
    {
        "title": "The Fault in Our Stars",
        "author": "John Green",
        "features": ["romance", "young adult", "drama", "emotional"]
    },
    {
        "title": "Pride and Prejudice",
        "author": "Jane Austen",
        "features": ["romance", "classic", "drama", "society"]
    },
    {
        "title": "The Alchemist",
        "author": "Paulo Coelho",
        "features": ["adventure", "philosophy", "self discovery"]
    },
    {
        "title": "Sherlock Holmes",
        "author": "Arthur Conan Doyle",
        "features": ["mystery", "crime", "detective", "investigation"]
    },
    {
        "title": "Gone Girl",
        "author": "Gillian Flynn",
        "features": ["mystery", "thriller", "crime", "psychological"]
    },
    {
        "title": "The Da Vinci Code",
        "author": "Dan Brown",
        "features": ["mystery", "thriller", "adventure", "conspiracy"]
    },
    {
        "title": "To Kill a Mockingbird",
        "author": "Harper Lee",
        "features": ["classic", "drama", "society", "justice"]
    }
]


def similarity_score(book1, book2):
    common_features = set(book1["features"]) & set(book2["features"])
    total_features = set(book1["features"]) | set(book2["features"])

    if len(total_features) == 0:
        return 0

    return len(common_features) / len(total_features)


book_titles = [book["title"] for book in books]

selected_title = st.selectbox(
    "📖 Select a book you enjoyed:",
    sorted(book_titles)
)

number_of_recommendations = st.slider(
    "Number of recommendations:",
    min_value=1,
    max_value=10,
    value=5
)


if st.button("✨ Get Recommendations"):

    selected_book = next(
        book for book in books
        if book["title"] == selected_title
    )

    recommendations = []

    for book in books:

        if book["title"] != selected_title:

            score = similarity_score(selected_book, book)

            recommendations.append({
                "book": book,
                "score": score
            })

    recommendations.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    st.divider()

    st.success(
        f"Recommendations based on '{selected_title}'"
    )

    for i, recommendation in enumerate(
        recommendations[:number_of_recommendations],
        start=1
    ):

        book = recommendation["book"]
        score = recommendation["score"]

        st.subheader(f"📘 {i}. {book['title']}")

        st.write(f"**Author:** {book['author']}")

        st.write(
            "**Themes:** "
            + ", ".join(book["features"]).title()
        )

        st.write(
            f"**Similarity:** {score * 100:.0f}%"
        )

        st.divider()


st.subheader("🤖 How does BookWise AI work?")

st.write("""
BookWise compares the themes and genres of the selected book with
other books. Books sharing more features receive a higher similarity
score and are recommended first.
""")

st.caption("BookWise AI | First-Year AI Project")