# browse_books.py - FIXED VERSION
from PyQt6.QtWidgets import (
    QDialog, QLabel, QPushButton, QVBoxLayout, QHBoxLayout, QLineEdit,
    QScrollArea, QGridLayout, QFrame, QWidget
)
from PyQt6.QtGui import QFont
from PyQt6.QtCore import Qt, pyqtSignal
from book_covers import cover_manager


class BrowseBooksDialog(QDialog):
    library_updated = pyqtSignal()  # Signal when library changes

    def __init__(self, parent=None, book_storage=None):
        super().__init__(parent)
        self.book_storage = book_storage
        self.all_books = book_storage.get_all_books() if book_storage else []
        self.filtered_books = list(self.all_books)  # Show ALL books initially
        self.setWindowTitle("Browse Books")
        self.setFixedSize(1100, 750)
        self.setStyleSheet("background-color: #121212; color: white;")
        self._setup_ui()

    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)

        # Title
        title_label = QLabel("📚 Browse All Books")
        title_label.setFont(QFont("Segoe UI", 24, QFont.Weight.Bold))
        title_label.setStyleSheet("color: #6c00ff; padding: 10px;")
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title_label)

        # Search bar
        search_frame = QFrame()
        search_frame.setStyleSheet("background-color: #1a1a1a; border-radius: 10px; padding: 10px;")
        search_layout = QHBoxLayout(search_frame)

        self.search_entry = QLineEdit()
        self.search_entry.setPlaceholderText("Search books by title, author, or genre...")
        self.search_entry.textChanged.connect(self.apply_filters)
        self.search_entry.setStyleSheet("""
            QLineEdit {
                background-color: #2a2a2a; 
                color: white; 
                padding: 12px 15px; 
                border-radius: 8px;
                border: 1px solid #333;
                font-size: 12pt;
            }
            QLineEdit:focus {
                border-color: #6c00ff;
            }
        """)
        search_layout.addWidget(self.search_entry)

        # Filter by in library status
        self.show_all_checkbox = QPushButton("📚 Show All")
        self.show_all_checkbox.setCheckable(True)
        self.show_all_checkbox.setChecked(True)
        self.show_all_checkbox.setStyleSheet("""
            QPushButton {
                background-color: #6c00ff;
                color: white;
                padding: 10px 20px;
                border-radius: 8px;
                border: none;
                font-weight: bold;
            }
            QPushButton:checked {
                background-color: #4b00c2;
            }
            QPushButton:hover {
                background-color: #5a00e1;
            }
        """)
        self.show_all_checkbox.clicked.connect(self.toggle_library_filter)
        search_layout.addWidget(self.show_all_checkbox)

        layout.addWidget(search_frame)

        # Results count
        self.results_label = QLabel(f"Showing {len(self.filtered_books)} books")
        self.results_label.setFont(QFont("Segoe UI", 12))
        self.results_label.setStyleSheet("color: #aaa; padding: 10px 5px;")
        layout.addWidget(self.results_label)

        # Scrollable grid
        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.scroll.setStyleSheet("""
            QScrollArea {
                background-color: transparent; 
                border: none;
            }
            QScrollBar:vertical {
                background-color: #2a2a2a;
                width: 12px;
                border-radius: 6px;
            }
            QScrollBar::handle:vertical {
                background-color: #6c00ff;
                border-radius: 6px;
                min-height: 30px;
            }
        """)

        self.container = QWidget()
        self.grid = QGridLayout(self.container)
        self.grid.setContentsMargins(10, 10, 10, 10)
        self.grid.setSpacing(20)
        self.grid.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.scroll.setWidget(self.container)
        layout.addWidget(self.scroll)

        # Close button
        close_btn = QPushButton("Close")
        close_btn.setStyleSheet("""
            QPushButton {
                background-color: #6c00ff;
                color: white;
                padding: 12px 24px;
                border-radius: 8px;
                border: none;
                font-weight: bold;
                font-size: 12pt;
                margin-top: 10px;
            }
            QPushButton:hover {
                background-color: #4b00c2;
            }
        """)
        close_btn.clicked.connect(self.accept)
        layout.addWidget(close_btn, alignment=Qt.AlignmentFlag.AlignCenter)

        self.render_books()

    def toggle_library_filter(self):
        """Toggle between showing all books and only available books"""
        if self.show_all_checkbox.isChecked():
            self.show_all_checkbox.setText("📚 Show All")
        else:
            self.show_all_checkbox.setText("➕ Available Only")
        self.apply_filters()

    def apply_filters(self):
        text = self.search_entry.text().strip().lower()

        # Show books based on filter setting
        if self.show_all_checkbox.isChecked():
            # Show ALL books
            filtered = self.all_books
        else:
            # Show only books NOT in library
            filtered = [b for b in self.all_books if not b.get('in_library', False)]

        # Apply search filter
        if text:
            filtered = [
                b for b in filtered
                if (text in b.get("title", "").lower() or
                    text in b.get("author", "").lower() or
                    text in b.get("genre", "").lower())
            ]

        self.filtered_books = filtered
        self.results_label.setText(f"Showing {len(self.filtered_books)} books")
        self.render_books()

    def render_books(self):
        # Clear grid
        while self.grid.count():
            item = self.grid.takeAt(0)
            widget = item.widget()
            if widget:
                widget.deleteLater()

        card_w, card_h = 220, 340
        cols = 4

        if not self.filtered_books:
            # Show empty state
            empty_label = QLabel("No books found. Try a different search.")
            empty_label.setFont(QFont("Segoe UI", 14))
            empty_label.setStyleSheet("color: #888; padding: 40px;")
            empty_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            self.grid.addWidget(empty_label, 0, 0, 1, cols)
            return

        for idx, book in enumerate(self.filtered_books):
            row = idx // cols
            col = idx % cols

            # Create card
            card = self.create_book_card(book, card_w, card_h)
            self.grid.addWidget(card, row, col)

    def create_book_card(self, book, width, height):
        """Create a book card widget"""
        card = QFrame()
        card.setFixedSize(width, height)

        # Different border for books already in library
        if book.get('in_library', False):
            border_color = "#00cc66"  # Green for already in library
            btn_text = "✓ In Library"
            btn_enabled = False
            btn_style = "background-color: #555;"
        else:
            border_color = "#333"
            btn_text = "➕ Add to Library"
            btn_enabled = True
            btn_style = """
                background-color: #6c00ff;
            """

        card.setStyleSheet(f"""
            QFrame {{
                background-color: #1e1e1e;
                border-radius: 12px;
                border: 2px solid {border_color};
            }}
            QFrame:hover {{
                background-color: #2a2a2a;
                border-color: #6c00ff;
            }}
        """)
        card.setCursor(Qt.CursorShape.PointingHandCursor)

        v_layout = QVBoxLayout(card)
        v_layout.setContentsMargins(12, 12, 12, 12)
        v_layout.setSpacing(10)

        # Cover image
        cover_label = QLabel()
        cover_pixmap = cover_manager.load_cover(book.get("title", ""), (width - 24, 200))
        cover_label.setPixmap(cover_pixmap)
        cover_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        cover_label.setStyleSheet("border-radius: 8px;")
        v_layout.addWidget(cover_label)

        # Title (truncated)
        title_text = book.get("title", "")
        if len(title_text) > 22:
            title_text = title_text[:22] + "..."
        title = QLabel(title_text)
        title.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
        title.setStyleSheet("color: white;")
        title.setWordWrap(True)
        title.setToolTip(book.get("title", ""))
        v_layout.addWidget(title)

        # Author
        author = QLabel(f"by {book.get('author', '')}")
        author.setFont(QFont("Segoe UI", 10))
        author.setStyleSheet("color: #aaa;")
        v_layout.addWidget(author)

        # Genre and rating
        info_row = QHBoxLayout()

        genre = QLabel(f"📚 {book.get('genre', '')}")
        genre.setFont(QFont("Segoe UI", 9))
        genre.setStyleSheet("color: #ccc;")
        info_row.addWidget(genre)

        rating = QLabel(f"⭐ {book.get('rating', 'N/A')}")
        rating.setFont(QFont("Segoe UI", 9))
        rating.setStyleSheet("color: #FFD700;")
        info_row.addWidget(rating)

        info_row.addStretch()
        v_layout.addLayout(info_row)

        # Library status indicator
        if book.get('in_library', False):
            status_label = QLabel("✓ Already in your library")
            status_label.setFont(QFont("Segoe UI", 9))
            status_label.setStyleSheet("color: #00cc66;")
            v_layout.addWidget(status_label)

        # Add/View button
        if book.get('in_library', False):
            btn = QPushButton("View in Library")
            btn.setStyleSheet("""
                QPushButton {
                    background-color: #00cc66;
                    color: white;
                    padding: 8px;
                    border-radius: 6px;
                    border: none;
                    font-weight: bold;
                }
                QPushButton:hover {
                    background-color: #00aa55;
                }
            """)
            btn.clicked.connect(lambda checked, b=book: self.view_book_details(b))
        else:
            btn = QPushButton("➕ Add to Library")
            btn.setStyleSheet("""
                QPushButton {
                    background-color: #6c00ff;
                    color: white;
                    padding: 8px;
                    border-radius: 6px;
                    border: none;
                    font-weight: bold;
                }
                QPushButton:hover {
                    background-color: #4b00c2;
                }
            """)
            btn.clicked.connect(lambda checked, b=book: self.add_book_to_library(b))

        v_layout.addWidget(btn)

        return card

    def add_book_to_library(self, book):
        """Directly add book to library (quick add)"""
        from PyQt6.QtWidgets import QMessageBox

        # Ask for copy type if both are available
        available = book.get('available_copies', {'physical': True, 'digital': True})
        copy_type = "digital"  # default

        if available.get('physical', True) and available.get('digital', True):
            reply = QMessageBox.question(
                self,
                "Select Copy Type",
                f"Add '{book['title']}' as:\n\n1. Physical Copy (📚)\n2. Digital Copy (💻)",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
            )
            copy_type = "physical" if reply == QMessageBox.StandardButton.Yes else "digital"
        elif available.get('physical', True):
            copy_type = "physical"
        else:
            copy_type = "digital"

        if self.book_storage:
            success = self.book_storage.add_to_library(book["id"], copy_type)
            if success:
                QMessageBox.information(
                    self,
                    "Success",
                    f"'{book['title']}' added to your library as {copy_type} copy!"
                )
                # Update UI
                self.all_books = self.book_storage.get_all_books()
                self.apply_filters()
                self.library_updated.emit()
            else:
                QMessageBox.warning(self, "Error", "Could not add book to library.")

    def view_book_details(self, book):
        """View book details"""
        from book_detail import BookDetail
        detail_dialog = BookDetail(self, book)
        detail_dialog.book_updated.connect(self.on_book_updated)
        detail_dialog.exec()

    def on_book_updated(self):
        """Handle book updates from detail dialog"""
        # Refresh book list
        self.all_books = self.book_storage.get_all_books()
        self.apply_filters()
        self.library_updated.emit()