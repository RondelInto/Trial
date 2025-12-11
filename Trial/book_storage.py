# book_storage.py - UPDATED with more books
import json
import os
from datetime import datetime


class BookStorage:
    def __init__(self, username="user"):
        self.username = username
        self.data_file = f"{username}_books.json"
        self.books = self._load_books()

        # Add your books from the image if they don't exist
        self._add_default_books()

    def _load_books(self):
        """Load books from JSON file"""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    return json.load(f)
            except:
                return self._get_default_books()
        return self._get_default_books()

    def _save_books(self):
        """Save books to JSON file"""
        with open(self.data_file, 'w') as f:
            json.dump(self.books, f, indent=2)

    def _get_default_books(self):
        """Get default book catalog"""
        return [
            # Your books from the first image
            {
                "id": 1,
                "title": "To Kill a Mockingbird",
                "author": "Harper Lee",
                "genre": "Fiction",
                "rating": 4.5,
                "review_count": 16,
                "isbn": "978-0-06-112008-4",
                "published": "7/11/1960",
                "publisher": "Penguin Books",
                "description": "A fascinating exploration of the human condition and society.",
                "preview": "In the beginning of this remarkable tale, we are introduced to a world that...",
                "pages": 281,
                "language": "English",
                "available_copies": {"physical": True, "digital": True},
                "in_library": True,
                "status": "completed",
                "date_added": datetime.now().strftime("%Y-%m-%d"),
                "cover_image": "To_Kill_A_MockingBird.png"
            },
            {
                "id": 2,
                "title": "1984",
                "author": "George Orwell",
                "genre": "Dystopian Fiction",
                "rating": 4.7,
                "review_count": 24,
                "isbn": "978-0451524935",
                "published": "1949-06-08",
                "publisher": "Secker & Warburg",
                "description": "A dystopian novel about totalitarianism and surveillance.",
                "preview": "It was a bright cold day in April, and the clocks were striking thirteen...",
                "pages": 328,
                "language": "English",
                "available_copies": {"physical": True, "digital": True},
                "in_library": True,
                "status": "reading",
                "date_added": datetime.now().strftime("%Y-%m-%d"),
                "cover_image": "1984.png"
            },
            {
                "id": 3,
                "title": "Pride and Prejudice",
                "author": "Jane Austen",
                "genre": "Romance",
                "rating": 4.6,
                "review_count": 18,
                "isbn": "978-0141439518",
                "published": "1813-01-28",
                "publisher": "T. Egerton",
                "description": "A romantic novel of manners set in early 19th century England.",
                "preview": "It is a truth universally acknowledged, that a single man in possession of...",
                "pages": 432,
                "language": "English",
                "available_copies": {"physical": True, "digital": False},
                "in_library": True,
                "status": "to_read",
                "date_added": datetime.now().strftime("%Y-%m-%d"),
                "cover_image": None
            },
            {
                "id": 4,
                "title": "The Great Gatsby",
                "author": "F. Scott Fitzgerald",
                "genre": "Classic",
                "rating": 4.5,
                "review_count": 22,
                "isbn": "978-0743273565",
                "published": "1925-04-10",
                "publisher": "Charles Scribner's Sons",
                "description": "A novel about the American Dream and the Roaring Twenties.",
                "preview": "In my younger and more vulnerable years my father gave me some advice...",
                "pages": 218,
                "language": "English",
                "available_copies": {"physical": True, "digital": True},
                "in_library": True,
                "status": "completed",
                "date_added": datetime.now().strftime("%Y-%m-%d"),
                "cover_image": None
            },
            # More books for browsing (from your second image)
            {
                "id": 5,
                "title": "Pork and Honey",
                "author": "Pork Blue",
                "genre": "Cooking",
                "rating": 3.5,
                "review_count": 42,
                "isbn": "978-1234567890",
                "published": "2020-05-15",
                "publisher": "Culinary Press",
                "description": "A modern cookbook exploring pork dishes with honey glazes.",
                "preview": "Discover the perfect balance of savory and sweet in this culinary journey...",
                "pages": 320,
                "language": "English",
                "available_copies": {"physical": True, "digital": True},
                "in_library": False,
                "status": "to_read",
                "date_added": None,
                "cover_image": None
            },
            {
                "id": 6,
                "title": "Hold the Enemy",
                "author": "Marcus Aurelius",
                "genre": "Philosophy",
                "rating": 4.8,
                "review_count": 56,
                "isbn": "978-0987654321",
                "published": "180 AD",
                "publisher": "Stoic Press",
                "description": "Philosophical teachings on resilience and inner strength.",
                "preview": "In times of adversity, remember that the obstacle is the way...",
                "pages": 256,
                "language": "English",
                "available_copies": {"physical": True, "digital": True},
                "in_library": False,
                "status": "to_read",
                "date_added": None,
                "cover_image": None
            },
            {
                "id": 7,
                "title": "The Obstacle is the Way",
                "author": "Ryan Holiday",
                "genre": "Self-Help",
                "rating": 4.6,
                "review_count": 89,
                "isbn": "978-1591846352",
                "published": "2014-05-01",
                "publisher": "Portfolio",
                "description": "Turning trials into triumph through stoic philosophy.",
                "preview": "What stands in the way becomes the way...",
                "pages": 224,
                "language": "English",
                "available_copies": {"physical": True, "digital": True},
                "in_library": False,
                "status": "to_read",
                "date_added": None,
                "cover_image": None
            },
            {
                "id": 8,
                "title": "The Proposition Design",
                "author": "Alex Osterwalder",
                "genre": "Business",
                "rating": 4.4,
                "review_count": 67,
                "isbn": "978-0470876411",
                "published": "2010-07-13",
                "publisher": "Wiley",
                "description": "Creating products and services customers want.",
                "preview": "Value proposition design helps you create products...",
                "pages": 320,
                "language": "English",
                "available_copies": {"physical": True, "digital": True},
                "in_library": False,
                "status": "to_read",
                "date_added": None,
                "cover_image": None
            },
            {
                "id": 9,
                "title": "IT",
                "author": "Stephen King",
                "genre": "Horror",
                "rating": 4.8,
                "review_count": 35,
                "isbn": "978-0670813025",
                "published": "1986-09-15",
                "publisher": "Viking",
                "description": "A terrifying tale of childhood fears.",
                "preview": "The terror, which would not end for another twenty-eight years...",
                "pages": 1138,
                "language": "English",
                "available_copies": {"physical": True, "digital": True},
                "in_library": False,
                "status": "to_read",
                "date_added": None,
                "cover_image": "IT.png"
            },
            {
                "id": 10,
                "title": "The Shining",
                "author": "Stephen King",
                "genre": "Horror",
                "rating": 4.7,
                "review_count": 28,
                "isbn": "978-0307743657",
                "published": "1977-01-28",
                "publisher": "Doubleday",
                "description": "A haunted hotel drives a man to madness.",
                "preview": "Jack Torrance thought: Officious little prick...",
                "pages": 447,
                "language": "English",
                "available_copies": {"physical": True, "digital": False},
                "in_library": False,
                "status": "to_read",
                "date_added": None,
                "cover_image": "Shining.png"
            },
            {
                "id": 11,
                "title": "Dune",
                "author": "Frank Herbert",
                "genre": "Science Fiction",
                "rating": 4.7,
                "review_count": 31,
                "isbn": "978-0441172719",
                "published": "1965-08-01",
                "publisher": "Chilton Books",
                "description": "Epic science fiction novel set on a desert planet.",
                "preview": "A beginning is the time for taking the most delicate care...",
                "pages": 412,
                "language": "English",
                "available_copies": {"physical": True, "digital": True},
                "in_library": False,
                "status": "to_read",
                "date_added": None,
                "cover_image": None
            },
            {
                "id": 12,
                "title": "Harry Potter and the Philosopher's Stone",
                "author": "J.K. Rowling",
                "genre": "Fantasy",
                "rating": 4.9,
                "review_count": 45,
                "isbn": "978-0747532743",
                "published": "1997-06-26",
                "publisher": "Bloomsbury",
                "description": "The boy who lived begins his journey at Hogwarts.",
                "preview": "Mr and Mrs Dursley, of number four, Privet Drive...",
                "pages": 223,
                "language": "English",
                "available_copies": {"physical": True, "digital": True},
                "in_library": False,
                "status": "to_read",
                "date_added": None,
                "cover_image": None
            },
            {
                "id": 13,
                "title": "The Catcher in the Rye",
                "author": "J.D. Salinger",
                "genre": "Classic",
                "rating": 4.2,
                "review_count": 38,
                "isbn": "978-0316769174",
                "published": "1951-07-16",
                "publisher": "Little, Brown",
                "description": "A story of teenage rebellion and alienation.",
                "preview": "If you really want to hear about it...",
                "pages": 277,
                "language": "English",
                "available_copies": {"physical": True, "digital": True},
                "in_library": False,
                "status": "to_read",
                "date_added": None,
                "cover_image": None
            },
            {
                "id": 14,
                "title": "The Hobbit",
                "author": "J.R.R. Tolkien",
                "genre": "Fantasy",
                "rating": 4.8,
                "review_count": 52,
                "isbn": "978-0547928227",
                "published": "1937-09-21",
                "publisher": "George Allen & Unwin",
                "description": "There and Back Again - a hobbit's unexpected journey.",
                "preview": "In a hole in the ground there lived a hobbit...",
                "pages": 310,
                "language": "English",
                "available_copies": {"physical": True, "digital": True},
                "in_library": False,
                "status": "to_read",
                "date_added": None,
                "cover_image": None
            },
            {
                "id": 15,
                "title": "Brave New World",
                "author": "Aldous Huxley",
                "genre": "Dystopian",
                "rating": 4.3,
                "review_count": 41,
                "isbn": "978-0060850524",
                "published": "1932",
                "publisher": "Chatto & Windus",
                "description": "A dystopian novel about a technologically advanced future society.",
                "preview": "A squat grey building of only thirty-four stories...",
                "pages": 268,
                "language": "English",
                "available_copies": {"physical": True, "digital": True},
                "in_library": False,
                "status": "to_read",
                "date_added": None,
                "cover_image": None
            }
        ]

    def _add_default_books(self):
        """Ensure default books exist"""
        default_books = self._get_default_books()
        for default_book in default_books:
            if not any(b["id"] == default_book["id"] for b in self.books):
                self.books.append(default_book)
        self._save_books()

    def get_all_books(self):
        """Return all books in catalog"""
        return self.books

    def get_books_in_library(self):
        """Get books in user's library"""
        return [b for b in self.books if b.get("in_library", False)]

    def get_book_by_id(self, book_id):
        """Get book by ID"""
        for book in self.books:
            if book["id"] == book_id:
                return book
        return None

    def add_to_library(self, book_id, copy_type="digital"):
        """Add a book to user's library"""
        for book in self.books:
            if book["id"] == book_id:
                book["in_library"] = True
                book["date_added"] = datetime.now().strftime("%Y-%m-%d")
                book["copy_type"] = copy_type
                if "status" not in book:
                    book["status"] = "to_read"
                self._save_books()
                return True
        return False

    def update_status(self, book_id, new_status):
        """Update book reading status"""
        for book in self.books:
            if book["id"] == book_id and book.get("in_library", False):
                book["status"] = new_status
                self._save_books()
                return True
        return False

    def remove_from_library(self, book_id):
        """Remove book from library"""
        for book in self.books:
            if book["id"] == book_id:
                book["in_library"] = False
                book["status"] = "to_read"
                self._save_books()
                return True
        return False

    def search_books(self, query):
        """Search books by title or author"""
        query = query.lower()
        results = []
        for book in self.books:
            if (query in book["title"].lower() or
                    query in book["author"].lower() or
                    query in book["genre"].lower()):
                results.append(book)
        return results