# book_detail.py - UPDATED VERSION
from PyQt6.QtWidgets import (
    QDialog, QLabel, QPushButton, QVBoxLayout, QHBoxLayout, QTextEdit,
    QComboBox, QFrame, QRadioButton, QButtonGroup, QScrollArea, QWidget
)
from PyQt6.QtGui import QFont
from PyQt6.QtCore import pyqtSignal
from book_covers import cover_manager


class QMessageBox:
    pass


class BookDetail(QDialog):
    book_updated = pyqtSignal()  # Signal when book status changes

    def __init__(self, parent, book):
        super().__init__(parent)
        self.book = book
        self.book_storage = parent.book_storage if hasattr(parent, 'book_storage') else None
        self.setWindowTitle(f"Book Details - {book.get('title', '')}")
        self.setFixedSize(700, 700)
        self.setStyleSheet("background-color: #121212; color: white;")
        self._setup_ui()

    def _setup_ui(self):
        # Main layout with scroll area for long content
        main_layout = QVBoxLayout(self)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("border: none; background-color: transparent;")

        container = QWidget()
        layout = QVBoxLayout(container)
        layout.setContentsMargins(30, 20, 30, 30)

        # Book cover and basic info row
        info_row = QHBoxLayout()

        # Cover image
        cover_frame = QFrame()
        cover_frame.setFixedSize(200, 300)
        cover_frame.setStyleSheet("background-color: transparent;")

        cover_label = QLabel()
        cover_pixmap = cover_manager.load_cover(self.book.get("title", ""), (200, 300))
        cover_label.setPixmap(cover_pixmap)

        cover_layout = QVBoxLayout(cover_frame)
        cover_layout.addWidget(cover_label)
        info_row.addWidget(cover_frame)

        # Book info column
        info_col = QVBoxLayout()

        # Title
        title = QLabel(self.book.get("title", "Unknown Title"))
        title.setFont(QFont("Segoe UI", 22, QFont.Weight.Bold))
        title.setStyleSheet("color: #6c00ff; margin-bottom: 5px;")
        info_col.addWidget(title)

        # Author
        author = QLabel(f"by {self.book.get('author', 'Unknown Author')}")
        author.setFont(QFont("Segoe UI", 14))
        author.setStyleSheet("color: #cccccc; margin-bottom: 15px;")
        info_col.addWidget(author)

        # Rating
        rating = self.book.get('rating', 0)
        review_count = self.book.get('review_count', 0)
        rating_text = f"⭐ {rating:.1f} ({review_count} reviews)"
        rating_label = QLabel(rating_text)
        rating_label.setFont(QFont("Segoe UI", 12))
        rating_label.setStyleSheet("color: #FFD700; margin-bottom: 10px;")
        info_col.addWidget(rating_label)

        # ISBN
        isbn = QLabel(f"ISBN: {self.book.get('isbn', 'N/A')}")
        isbn.setFont(QFont("Segoe UI", 10))
        isbn.setStyleSheet("color: #aaa;")
        info_col.addWidget(isbn)

        # Published
        published = QLabel(f"Published: {self.book.get('published', 'N/A')}")
        published.setFont(QFont("Segoe UI", 10))
        published.setStyleSheet("color: #aaa;")
        info_col.addWidget(published)

        # Pages
        pages = self.book.get('pages', 0)
        if pages:
            pages_label = QLabel(f"Pages: {pages}")
            pages_label.setFont(QFont("Segoe UI", 10))
            pages_label.setStyleSheet("color: #aaa;")
            info_col.addWidget(pages_label)

        # Genre
        genre = QLabel(f"Genre: {self.book.get('genre', 'N/A')}")
        genre.setFont(QFont("Segoe UI", 10))
        genre.setStyleSheet("color: #aaa;")
        info_col.addWidget(genre)

        # Publisher
        publisher = QLabel(f"Publisher: {self.book.get('publisher', 'N/A')}")
        publisher.setFont(QFont("Segoe UI", 10))
        publisher.setStyleSheet("color: #aaa;")
        info_col.addWidget(publisher)

        info_row.addLayout(info_col)
        layout.addLayout(info_row)

        # Separator
        separator = QFrame()
        separator.setFrameShape(QFrame.Shape.HLine)
        separator.setStyleSheet("background-color: #333; margin: 20px 0;")
        layout.addWidget(separator)

        # Description section
        desc_label = QLabel("Description")
        desc_label.setFont(QFont("Segoe UI", 14, QFont.Weight.Bold))
        desc_label.setStyleSheet("color: #6c00ff; margin-bottom: 10px;")
        layout.addWidget(desc_label)

        desc = QTextEdit()
        desc.setPlainText(self.book.get("description", "No description available."))
        desc.setReadOnly(True)
        desc.setStyleSheet("""
            QTextEdit {
                background-color: #1e1e1e;
                color: #ddd;
                border: 1px solid #333;
                border-radius: 8px;
                padding: 12px;
                font-size: 11pt;
                line-height: 1.4;
            }
        """)
        desc.setFixedHeight(120)
        layout.addWidget(desc)

        # Preview section (if available)
        preview_text = self.book.get('preview', '')
        if preview_text:
            preview_label = QLabel("Preview")
            preview_label.setFont(QFont("Segoe UI", 14, QFont.Weight.Bold))
            preview_label.setStyleSheet("color: #6c00ff; margin-top: 15px; margin-bottom: 10px;")
            layout.addWidget(preview_label)

            preview = QTextEdit()
            preview.setPlainText(preview_text)
            preview.setReadOnly(True)
            preview.setStyleSheet("""
                QTextEdit {
                    background-color: #1e1e1e;
                    color: #bbb;
                    border: 1px solid #333;
                    border-radius: 8px;
                    padding: 12px;
                    font-style: italic;
                    font-size: 11pt;
                    line-height: 1.4;
                }
            """)
            preview.setFixedHeight(100)
            layout.addWidget(preview)

        # Copy type selection (only if not in library or adding new)
        if not self.book.get('in_library', False):
            copy_frame = QFrame()
            copy_frame.setStyleSheet("background-color: #1a1a1a; border-radius: 8px; padding: 15px;")
            copy_layout = QVBoxLayout(copy_frame)

            copy_label = QLabel("Select Copy Type:")
            copy_label.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
            copy_label.setStyleSheet("color: white; margin-bottom: 10px;")
            copy_layout.addWidget(copy_label)

            self.copy_group = QButtonGroup()

            # Check which copies are available
            available = self.book.get('available_copies', {'physical': True, 'digital': True})

            if available.get('physical', True):
                physical_radio = QRadioButton("📚 Physical Copy")
                physical_radio.setFont(QFont("Segoe UI", 11))
                physical_radio.setStyleSheet("color: #ddd; padding: 5px;")
                self.copy_group.addButton(physical_radio)
                copy_layout.addWidget(physical_radio)
                if not available.get('digital', True):
                    physical_radio.setChecked(True)

            if available.get('digital', True):
                digital_radio = QRadioButton("💻 Digital Copy")
                digital_radio.setFont(QFont("Segoe UI", 11))
                digital_radio.setStyleSheet("color: #ddd; padding: 5px;")
                self.copy_group.addButton(digital_radio)
                copy_layout.addWidget(digital_radio)
                if available.get('physical', True):
                    digital_radio.setChecked(True)

            # Set default to digital if both available
            if available.get('digital', True) and available.get('physical', True):
                digital_radio.setChecked(True)
            elif available.get('digital', True):
                digital_radio.setChecked(True)
            elif available.get('physical', True):
                physical_radio.setChecked(True)

            layout.addWidget(copy_frame)

        # Status update section (only if in library)
        if self.book.get('in_library', False):
            status_frame = QFrame()
            status_frame.setStyleSheet("background-color: #1a1a1a; border-radius: 8px; padding: 15px;")
            status_layout = QHBoxLayout(status_frame)

            status_label = QLabel("Reading Status:")
            status_label.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
            status_label.setStyleSheet("color: white;")
            status_layout.addWidget(status_label)

            self.status_combo = QComboBox()
            self.status_combo.addItems(["To Read", "Reading", "Completed"])
            current_status = self.book.get("status", "To Read").title()
            self.status_combo.setCurrentText(current_status)
            self.status_combo.setStyleSheet("""
                QComboBox {
                    background-color: #2a2a2a;
                    color: white;
                    padding: 8px;
                    border-radius: 6px;
                    min-width: 150px;
                }
            """)
            status_layout.addWidget(self.status_combo)

            update_btn = QPushButton("Update Status")
            update_btn.setStyleSheet("""
                QPushButton {
                    background-color: #6c00ff;
                    color: white;
                    padding: 8px 16px;
                    border-radius: 6px;
                    border: none;
                    font-weight: bold;
                }
                QPushButton:hover {
                    background-color: #4b00c2;
                }
                QPushButton:disabled {
                    background-color: #555;
                    color: #888;
                }
            """)
            update_btn.clicked.connect(self.update_status)
            status_layout.addWidget(update_btn)

            # Remove from library button
            remove_btn = QPushButton("Remove from Library")
            remove_btn.setStyleSheet("""
                QPushButton {
                    background-color: #ff4444;
                    color: white;
                    padding: 8px 16px;
                    border-radius: 6px;
                    border: none;
                    font-weight: bold;
                }
                QPushButton:hover {
                    background-color: #cc0000;
                }
            """)
            remove_btn.clicked.connect(self.remove_from_library)
            status_layout.addWidget(remove_btn)

            status_layout.addStretch()
            layout.addWidget(status_frame)

        # Action buttons
        button_layout = QHBoxLayout()

        if not self.book.get('in_library', False):
            add_btn = QPushButton("➕ Add to Library")
            add_btn.setStyleSheet("""
                QPushButton {
                    background-color: #00cc66;
                    color: white;
                    padding: 12px 24px;
                    border-radius: 8px;
                    border: none;
                    font-weight: bold;
                    font-size: 12pt;
                }
                QPushButton:hover {
                    background-color: #00aa55;
                }
            """)
            add_btn.clicked.connect(self.add_to_library)
            button_layout.addWidget(add_btn)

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
            }
            QPushButton:hover {
                background-color: #4b00c2;
            }
        """)
        close_btn.clicked.connect(self.accept)
        button_layout.addWidget(close_btn)

        layout.addLayout(button_layout)

        container.setLayout(layout)
        scroll.setWidget(container)
        main_layout.addWidget(scroll)

    def get_selected_copy_type(self):
        """Get the selected copy type"""
        if hasattr(self, 'copy_group'):
            button = self.copy_group.checkedButton()
            if button:
                text = button.text()
                if "Physical" in text:
                    return "physical"
                elif "Digital" in text:
                    return "digital"
        return "digital"  # default

    def add_to_library(self):
        """Add book to user's library"""
        copy_type = self.get_selected_copy_type()

        if self.book_storage:
            success = self.book_storage.add_to_library(self.book["id"], copy_type)
            if success:
                from PyQt6.QtWidgets import QMessageBox
                QMessageBox.information(self, "Success",
                                        f"'{self.book['title']}' added to your library as {copy_type} copy!")
                self.book_updated.emit()
                self.accept()
            else:
                QMessageBox.warning(self, "Error", "Could not add book to library.")

    def update_status(self):
        """Update book reading status"""
        new_status = self.status_combo.currentText().lower()

        if self.book_storage:
            success = self.book_storage.update_status(self.book["id"], new_status)
            if success:
                from PyQt6.QtWidgets import QMessageBox
                QMessageBox.information(self, "Status Updated",
                                        f"Book status updated to: {new_status.title()}")
                self.book_updated.emit()
            else:
                QMessageBox.warning(self, "Error", "Could not update status.")

    def remove_from_library(self):
        """Remove book from library"""
        from PyQt6.QtWidgets import QMessageBox
        reply = QMessageBox.question(self, "Confirm Removal",
                                     f"Remove '{self.book['title']}' from your library?",
                                     QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)

        if reply == QMessageBox.StandardButton.Yes:
            if self.book_storage:
                success = self.book_storage.remove_from_library(self.book["id"])
                if success:
                    QMessageBox.information(self, "Removed",
                                            f"'{self.book['title']}' removed from your library.")
                    self.book_updated.emit()
                    self.accept()
                else:
                    QMessageBox.warning(self, "Error", "Could not remove book from library.")