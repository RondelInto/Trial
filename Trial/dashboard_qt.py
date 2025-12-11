# dashboard_qt.py - COMPLETE UPDATED VERSION
import sys
from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QLineEdit, QScrollArea, QGridLayout, QFrame, QDialog, QMessageBox,
    QComboBox, QStackedWidget, QApplication
)
from PyQt6.QtGui import QFont, QPixmap, QCursor, QColor, QBrush
from PyQt6.QtCore import Qt, pyqtSignal

# Import other modules
try:
    from book_storage import BookStorage
    from book_detail import BookDetail
    from browse_books import BrowseBooksDialog
    from reading_statistics import ReadingStatistics
    from book_covers import cover_manager
except ImportError:
    # Create dummy classes if imports fail
    class BookStorage:
        def __init__(self, username="user"):
            self.username = username
            self.books = []

        def get_all_books(self):
            return self.books

        def get_books_in_library(self):
            return [b for b in self.books if b.get("in_library", False)]

        def add_to_library(self, book_id, copy_type="digital"):
            pass

        def update_status(self, book_id, new_status):
            pass


    class BookDetail(QDialog):
        book_updated = pyqtSignal()

        def __init__(self, parent, book):
            super().__init__(parent)
            self.book = book
            self.setWindowTitle(f"Book Detail - {book.get('title', 'Unknown')}")
            label = QLabel(f"Book: {book.get('title', 'Unknown')}")
            layout = QVBoxLayout()
            layout.addWidget(label)
            self.setLayout(layout)


    class BrowseBooksDialog(QDialog):
        library_updated = pyqtSignal()

        def __init__(self, parent=None, book_storage=None):
            super().__init__(parent)
            self.setWindowTitle("Browse Books")
            label = QLabel("Browse Books")
            layout = QVBoxLayout()
            layout.addWidget(label)
            self.setLayout(layout)


    class ReadingStatistics(QDialog):
        def __init__(self, parent=None, stats=None):
            super().__init__(parent)
            self.setWindowTitle("Reading Statistics")
            label = QLabel("Reading Statistics")
            layout = QVBoxLayout()
            layout.addWidget(label)
            self.setLayout(layout)


    class CoverManager:
        def load_cover(self, title, size):
            return QPixmap(size[0], size[1])


    cover_manager = CoverManager()


# BookCard widget
class BookCard(QFrame):
    clicked = pyqtSignal(dict)

    def __init__(self, book, parent=None):
        super().__init__(parent)
        self.book = book
        self.setup_ui()

    def setup_ui(self):
        self.setFixedSize(200, 320)
        self.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        # Set background color based on status
        status = self.book.get('status', 'to_read')
        status_colors = {
            "reading": "#2E3B4E",
            "completed": "#2E4E3B",
            "to_read": "#4E3B2E"
        }
        bg_color = status_colors.get(status, "#1E1E1E")

        self.setStyleSheet(f"""
            QFrame {{
                background-color: {bg_color};
                border-radius: 12px;
                border: 2px solid {bg_color};
            }}
            QFrame:hover {{
                background-color: #2d2d2d;
                border-color: #6c00ff;
            }}
        """)

        v_layout = QVBoxLayout(self)
        v_layout.setContentsMargins(10, 10, 10, 10)
        v_layout.setSpacing(8)

        # Cover image
        cover_label = QLabel()
        cover_label.setFixedSize(180, 220)
        cover_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Try to load cover
        try:
            cover_pixmap = cover_manager.load_cover(self.book.get("title", ""), (180, 220))
            cover_label.setPixmap(cover_pixmap)
        except:
            # Create placeholder
            self.create_placeholder_cover(cover_label)

        v_layout.addWidget(cover_label)

        # Status badge
        status_text = self.book.get('status', 'To Read').title()
        status_badge = QLabel(status_text)
        status_badge.setStyleSheet("""
            QLabel {
                background-color: #6c00ff;
                color: white;
                font-weight: bold;
                font-size: 9pt;
                border-radius: 10px;
                padding: 3px 10px;
            }
        """)
        status_badge.setParent(cover_label)
        status_badge.adjustSize()
        status_badge.move(5, 5)
        status_badge.raise_()

        # Title (truncated)
        title_text = self.book.get("title", "")
        if len(title_text) > 20:
            title_text = title_text[:20] + "..."
        title_lbl = QLabel(title_text)
        title_lbl.setFont(QFont("Segoe UI", 11, QFont.Weight.Bold))
        title_lbl.setStyleSheet("color: white;")
        title_lbl.setWordWrap(True)
        title_lbl.setToolTip(self.book.get("title", ""))
        v_layout.addWidget(title_lbl)

        # Author (truncated)
        author_text = self.book.get("author", "")
        if len(author_text) > 20:
            author_text = author_text[:20] + "..."
        author_lbl = QLabel(author_text)
        author_lbl.setFont(QFont("Segoe UI", 9))
        author_lbl.setStyleSheet("color: #999;")
        author_lbl.setToolTip(self.book.get("author", ""))
        v_layout.addWidget(author_lbl)

        # Rating
        rating = self.book.get('rating', 0)
        if rating:
            rating_lbl = QLabel(f"⭐ {rating:.1f}")
            rating_lbl.setFont(QFont("Segoe UI", 9))
            rating_lbl.setStyleSheet("color: #FFD700;")
            v_layout.addWidget(rating_lbl)

    def create_placeholder_cover(self, label):
        """Create a colored placeholder cover"""
        from PyQt6.QtGui import QPainter

        # Create empty pixmap
        pixmap = QPixmap(180, 220)

        # Choose color based on title hash
        title_hash = hash(self.book.get("title", "")) % 360
        color = QColor.fromHsl(title_hash, 150, 40)

        # Fill with color
        painter = QPainter(pixmap)
        painter.fillRect(0, 0, 180, 220, QBrush(color))

        # Draw book icon
        painter.setPen(QColor(255, 255, 255, 180))
        painter.setFont(QFont("Arial", 48, QFont.Weight.Bold))
        painter.drawText(0, 0, 180, 220, Qt.AlignmentFlag.AlignCenter, "📚")

        painter.end()
        label.setPixmap(pixmap)

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.clicked.emit(self.book)
        super().mousePressEvent(event)


# Empty State Widget
class EmptyStateWidget(QWidget):
    def __init__(self, message="No books found", icon="📚", parent=None):
        super().__init__(parent)
        self.setup_ui(message, icon)

    def setup_ui(self, message, icon):
        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Icon
        icon_label = QLabel(icon)
        icon_label.setFont(QFont("Segoe UI", 72))
        icon_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        icon_label.setStyleSheet("color: #666;")
        layout.addWidget(icon_label)

        # Message
        message_label = QLabel(message)
        message_label.setFont(QFont("Segoe UI", 14))
        message_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        message_label.setStyleSheet("color: #888;")
        layout.addWidget(message_label)


# Main Dashboard Class
class Dashboard(QMainWindow):
    def __init__(self, account_type=None, username=None):
        super().__init__()
        self.account_type = account_type
        self.username = username or "user"
        self.setWindowTitle(f"Libris Core - {self.username}'s Library")
        self.setGeometry(100, 100, 1400, 900)
        self.setMinimumSize(1000, 700)
        self.setStyleSheet("""
            QMainWindow {
                background-color: #121212;
            }
            QWidget {
                color: white;
            }
        """)

        # Initialize book storage
        self.book_storage = BookStorage(username=self.username)
        self.books = self.book_storage.get_books_in_library()
        self.filtered_books = list(self.books)

        self.selected_filter = "All"
        self.current_sort = "title_asc"

        self._setup_ui()
        self.apply_filters()

    def _setup_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Header
        self.create_header(main_layout)

        # Search and Stats Bar
        self.create_search_bar(main_layout)

        # Filter Bar
        self.create_filter_bar(main_layout)

        # Main Content Area
        self.create_content_area(main_layout)

    def create_header(self, parent_layout):
        header = QFrame()
        header.setStyleSheet("""
            QFrame {
                background-color: #1f1f1f;
                border-bottom: 2px solid #2a2a2a;
            }
        """)
        header.setFixedHeight(70)

        h_layout = QHBoxLayout(header)
        h_layout.setContentsMargins(30, 10, 30, 10)
        h_layout.setSpacing(20)

        # Logo/Icon
        icon_label = QLabel("📚")
        icon_label.setFont(QFont("Segoe UI", 28))
        icon_label.setFixedWidth(50)
        h_layout.addWidget(icon_label)

        # Title
        title_layout = QVBoxLayout()
        title_layout.setSpacing(2)

        title_label = QLabel("Libris Core")
        title_label.setFont(QFont("Segoe UI", 18, QFont.Weight.Bold))
        title_label.setStyleSheet("color: white;")

        subtitle_label = QLabel(f"{self.username}'s Library")
        subtitle_label.setFont(QFont("Segoe UI", 11))
        subtitle_label.setStyleSheet("color: #888;")

        title_layout.addWidget(title_label)
        title_layout.addWidget(subtitle_label)
        h_layout.addLayout(title_layout)

        h_layout.addStretch()

        # Stats button
        self.stats_btn = QPushButton("📊 Statistics")
        self.stats_btn.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                border-radius: 8px;
                padding: 10px 20px;
                font-size: 12pt;
                color: white;
                border: 2px solid #6c00ff;
            }
            QPushButton:hover {
                background-color: #6c00ff;
            }
        """)
        self.stats_btn.clicked.connect(self.open_stats_window)
        h_layout.addWidget(self.stats_btn)

        # Browse button
        self.browse_btn = QPushButton("🔍 Browse Books")
        self.browse_btn.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                border-radius: 8px;
                padding: 10px 20px;
                font-size: 12pt;
                color: white;
                border: 2px solid #6c00ff;
            }
            QPushButton:hover {
                background-color: #6c00ff;
            }
        """)
        self.browse_btn.clicked.connect(self.open_browse_window)
        h_layout.addWidget(self.browse_btn)

        # Add Book button
        self.add_book_btn = QPushButton("+ Add Book")
        self.add_book_btn.setStyleSheet("""
            QPushButton {
                background-color: #6c00ff;
                border-radius: 8px;
                padding: 12px 24px;
                font-size: 12pt;
                color: white;
                font-weight: bold;
                border: none;
            }
            QPushButton:hover {
                background-color: #4b00c2;
            }
        """)
        self.add_book_btn.clicked.connect(self.open_browse_window)
        h_layout.addWidget(self.add_book_btn)

        parent_layout.addWidget(header)

    def create_search_bar(self, parent_layout):
        search_frame = QFrame()
        search_frame.setStyleSheet("""
            QFrame {
                background-color: #1a1a1a;
                padding: 20px;
            }
        """)

        search_layout = QHBoxLayout(search_frame)
        search_layout.setContentsMargins(30, 0, 30, 0)
        search_layout.setSpacing(20)

        # Search input
        self.search_entry = QLineEdit()
        self.search_entry.setPlaceholderText("Search your library...")
        self.search_entry.textChanged.connect(self.apply_filters)
        self.search_entry.setStyleSheet("""
            QLineEdit {
                background-color: #2a2a2a;
                border: 2px solid #333;
                border-radius: 10px;
                padding: 15px;
                font-size: 13pt;
                color: white;
            }
            QLineEdit:focus {
                border-color: #6c00ff;
            }
        """)
        search_layout.addWidget(self.search_entry, 4)

        # Sort combo
        sort_layout = QHBoxLayout()
        sort_layout.setSpacing(10)

        sort_label = QLabel("Sort by:")
        sort_label.setFont(QFont("Segoe UI", 11))
        sort_label.setStyleSheet("color: #bbb;")
        sort_layout.addWidget(sort_label)

        self.sort_combo = QComboBox()
        self.sort_combo.addItems([
            "Title (A-Z)",
            "Title (Z-A)",
            "Author (A-Z)",
            "Author (Z-A)",
            "Rating (High to Low)",
            "Rating (Low to High)",
            "Status (Reading → To Read → Completed)",
            "Recently Added",
            "Oldest Added"
        ])
        self.sort_combo.currentTextChanged.connect(self.apply_filters)
        self.sort_combo.setStyleSheet("""
            QComboBox {
                background-color: #2a2a2a;
                color: white;
                padding: 10px 15px;
                border-radius: 8px;
                border: 2px solid #333;
                min-width: 200px;
                font-size: 11pt;
            }
            QComboBox::drop-down {
                border: none;
                width: 30px;
            }
            QComboBox:hover {
                border-color: #6c00ff;
            }
        """)
        sort_layout.addWidget(self.sort_combo)

        search_layout.addLayout(sort_layout, 3)

        parent_layout.addWidget(search_frame)

    def create_filter_bar(self, parent_layout):
        filter_frame = QFrame()
        filter_frame.setStyleSheet("""
            QFrame {
                background-color: transparent;
                padding: 15px 30px;
            }
        """)

        filter_layout = QHBoxLayout(filter_frame)
        filter_layout.setContentsMargins(0, 0, 0, 0)
        filter_layout.setSpacing(15)

        # Filter buttons with counts
        filter_data = [
            ("All", len(self.books)),
            ("Reading", len([b for b in self.books if b.get("status") == "reading"])),
            ("To Read", len([b for b in self.books if b.get("status") == "to_read"])),
            ("Completed", len([b for b in self.books if b.get("status") == "completed"]))
        ]

        self.filter_buttons = {}
        for name, count in filter_data:
            btn = QPushButton(f"{name} ({count})")
            btn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
            btn.setCheckable(True)
            btn.setStyleSheet(self._filter_btn_style(name == "All"))
            btn.clicked.connect(lambda checked, n=name: self.set_filter(n))
            filter_layout.addWidget(btn)
            self.filter_buttons[name] = btn

        filter_layout.addStretch()

        # Book count
        self.book_count_label = QLabel(f"{len(self.books)} books")
        self.book_count_label.setFont(QFont("Segoe UI", 11))
        self.book_count_label.setStyleSheet("color: #6c00ff; font-weight: bold;")
        filter_layout.addWidget(self.book_count_label)

        parent_layout.addWidget(filter_frame)

    def create_content_area(self, parent_layout):
        # Stacked widget for empty state and books grid
        self.stacked_widget = QStackedWidget()

        # Empty state widget
        self.empty_state = EmptyStateWidget(
            "No books in your library yet.\nClick 'Browse Books' to add some!",
            "📚"
        )
        self.stacked_widget.addWidget(self.empty_state)

        # Books grid widget
        self.books_widget = QWidget()
        self.books_layout = QVBoxLayout(self.books_widget)
        self.books_layout.setContentsMargins(0, 0, 0, 0)

        # Scroll area for books grid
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
            QScrollBar::handle:vertical:hover {
                background-color: #4b00c2;
            }
        """)

        self.container = QWidget()
        self.grid = QGridLayout(self.container)
        self.grid.setContentsMargins(40, 30, 40, 40)
        self.grid.setHorizontalSpacing(30)
        self.grid.setVerticalSpacing(30)
        self.scroll.setWidget(self.container)

        self.books_layout.addWidget(self.scroll)
        self.stacked_widget.addWidget(self.books_widget)

        parent_layout.addWidget(self.stacked_widget, 1)

    def _filter_btn_style(self, checked):
        if checked:
            return """
            QPushButton {
                background-color: #6c00ff;
                color: white;
                border: none;
                border-radius: 10px;
                padding: 10px 20px;
                font-weight: bold;
                font-size: 11pt;
                min-width: 100px;
            }
            QPushButton:hover {
                background-color: #4b00c2;
            }
            """
        return """
            QPushButton {
                background-color: transparent;
                color: #bbb;
                border: 2px solid #6c00ff;
                border-radius: 10px;
                padding: 10px 20px;
                font-weight: 600;
                font-size: 11pt;
                min-width: 100px;
            }
            QPushButton:hover {
                background-color: rgba(108, 0, 255, 0.1);
                color: white;
            }
            """

    def set_filter(self, option):
        self.selected_filter = option
        for name, btn in self.filter_buttons.items():
            btn.setStyleSheet(self._filter_btn_style(name == option))
            btn.setChecked(name == option)
        self.apply_filters()

    def apply_filters(self):
        # Refresh books list
        self.books = self.book_storage.get_books_in_library()

        # Apply status filter
        if self.selected_filter == "All":
            filtered = self.books
        else:
            status_map = {
                "Reading": "reading",
                "To Read": "to_read",
                "Completed": "completed"
            }
            status = status_map.get(self.selected_filter, "")
            filtered = [b for b in self.books if b.get("status") == status]

        # Apply search filter
        search_text = self.search_entry.text().strip().lower()
        if search_text:
            filtered = [
                b for b in filtered
                if (search_text in b.get("title", "").lower() or
                    search_text in b.get("author", "").lower() or
                    search_text in b.get("genre", "").lower())
            ]

        # Apply sorting
        sort_option = self.sort_combo.currentText()
        if sort_option == "Title (A-Z)":
            filtered.sort(key=lambda x: x.get("title", "").lower())
        elif sort_option == "Title (Z-A)":
            filtered.sort(key=lambda x: x.get("title", "").lower(), reverse=True)
        elif sort_option == "Author (A-Z)":
            filtered.sort(key=lambda x: x.get("author", "").lower())
        elif sort_option == "Author (Z-A)":
            filtered.sort(key=lambda x: x.get("author", "").lower(), reverse=True)
        elif sort_option == "Rating (High to Low)":
            filtered.sort(key=lambda x: x.get("rating", 0), reverse=True)
        elif sort_option == "Rating (Low to High)":
            filtered.sort(key=lambda x: x.get("rating", 0))
        elif sort_option == "Status (Reading → To Read → Completed)":
            status_order = {"reading": 0, "to_read": 1, "completed": 2}
            filtered.sort(key=lambda x: status_order.get(x.get("status", ""), 3))
        elif sort_option == "Recently Added":
            filtered.sort(key=lambda x: x.get("date_added", ""), reverse=True)
        elif sort_option == "Oldest Added":
            filtered.sort(key=lambda x: x.get("date_added", ""))

        self.filtered_books = filtered

        # Update UI
        self.update_filter_counts()
        self.render_books()

    def update_filter_counts(self):
        counts = {
            "All": len(self.books),
            "Reading": len([b for b in self.books if b.get("status") == "reading"]),
            "To Read": len([b for b in self.books if b.get("status") == "to_read"]),
            "Completed": len([b for b in self.books if b.get("status") == "completed"])
        }

        for name, btn in self.filter_buttons.items():
            btn.setText(f"{name} ({counts.get(name, 0)})")

        self.book_count_label.setText(f"{len(self.books)} books")

    def render_books(self):
        # Clear grid
        for i in reversed(range(self.grid.count())):
            item = self.grid.itemAt(i)
            if item:
                widget = item.widget()
                if widget:
                    widget.deleteLater()

        # Show empty state or books grid
        if not self.filtered_books:
            self.stacked_widget.setCurrentWidget(self.empty_state)
            # Update empty state message based on search
            if self.search_entry.text().strip():
                self.empty_state.setup_ui(
                    "No books match your search.\nTry different keywords or clear the search.",
                    "🔍"
                )
            else:
                self.empty_state.setup_ui(
                    "No books in your library yet.\nClick 'Browse Books' to add some!",
                    "📚"
                )
        else:
            self.stacked_widget.setCurrentWidget(self.books_widget)

            # Add books to grid
            cols = 4
            for idx, book in enumerate(self.filtered_books):
                row = idx // cols
                col = idx % cols

                card = BookCard(book)
                card.clicked.connect(self.open_book_detail)
                self.grid.addWidget(card, row, col, Qt.AlignmentFlag.AlignTop)

    def open_book_detail(self, book):
        try:
            from book_detail import BookDetail
            detail_dialog = BookDetail(self, book)
            detail_dialog.book_updated.connect(self.refresh_books)
            detail_dialog.exec()
        except Exception as e:
            print(f"Error opening book detail: {e}")
            QMessageBox.warning(self, "Error", f"Could not open book details: {str(e)}")

    def open_browse_window(self):
        try:
            from browse_books import BrowseBooksDialog
            browse_dialog = BrowseBooksDialog(self, book_storage=self.book_storage)
            browse_dialog.library_updated.connect(self.refresh_books)
            browse_dialog.exec()
        except Exception as e:
            print(f"Error opening browse window: {e}")
            QMessageBox.warning(self, "Error", f"Could not open browse window: {str(e)}")

    def open_stats_window(self, reading_statistics=None):
        try:
            from reading_statistics import ReadingStatistics

            stats = {
                "total_books": len(self.books),
                "reading": len([b for b in self.books if b.get("status") == "reading"]),
                "to_read": len([b for b in self.books if b.get("status") == "to_read"]),
                "completed": len([b for b in self.books if b.get("status") == "completed"]),
                "total_pages": sum(b.get('pages', 0) for b in self.books),
                "average_rating": sum(b.get('rating', 0) for b in self.books) / len(self.books) if self.books else 0
            }

            stats_dialog = ReadingStatistics(self, stats)
            stats_dialog.exec()
        except Exception as e:
            print(f"Error opening stats window: {e}")
            QMessageBox.warning(self, "Error", f"Could not open statistics: {str(e)}")

    def refresh_books(self):
        """Refresh book list from storage"""
        self.books = self.book_storage.get_books_in_library()
        self.apply_filters()

    def closeEvent(self, event):
        """Handle window close event"""
        reply = QMessageBox.question(
            self, 'Exit',
            'Are you sure you want to exit?',
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )

        if reply == QMessageBox.StandardButton.Yes:
            event.accept()
        else:
            event.ignore()


# Main entry point for testing
def main():
    app = QApplication(sys.argv)

    # Set application style
    app.setStyle("Fusion")

    # Create and show dashboard
    dashboard = Dashboard(username="User")
    dashboard.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()