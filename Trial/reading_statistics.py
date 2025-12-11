# reading_statistics.py
from PyQt6.QtWidgets import QDialog, QLabel, QPushButton, QVBoxLayout, QHBoxLayout, QFrame
from PyQt6.QtGui import QFont
from PyQt6.QtCore import Qt


class ReadingStatistics(QDialog):
    def __init__(self, parent=None, stats=None):
        super().__init__(parent)
        self.setWindowTitle("Reading Statistics")
        self.setFixedSize(500, 400)
        self.setStyleSheet("background-color: #1e1e1e; color: white;")

        stats = stats or {}
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)

        # Title
        title = QLabel("📊 Your Reading Statistics")
        title.setFont(QFont("Segoe UI", 20, QFont.Weight.Bold))
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("color: #6c00ff; padding: 10px;")
        layout.addWidget(title)

        # Stats cards
        stats_cards = QHBoxLayout()

        # Total Books Card
        total_card = self.create_stat_card("📚", str(stats.get('total_books', 0)), "Total Books", "#4a90e2")
        stats_cards.addWidget(total_card)

        # Completed Card
        completed_card = self.create_stat_card("✅", str(stats.get('completed', 0)), "Completed", "#2ecc71")
        stats_cards.addWidget(completed_card)

        # Reading Card
        reading_card = self.create_stat_card("⏳", str(stats.get('reading', 0)), "Reading", "#f39c12")
        stats_cards.addWidget(reading_card)

        layout.addLayout(stats_cards)

        # To Read (calculated)
        to_read = stats.get('total_books', 0) - stats.get('completed', 0) - stats.get('reading', 0)
        to_read_card = self.create_stat_card("📖", str(max(0, to_read)), "To Read", "#9b59b6")
        layout.addWidget(to_read_card)

        # Progress section
        progress_frame = QFrame()
        progress_frame.setStyleSheet("background-color: #2a2a2a; border-radius: 10px; padding: 15px;")
        progress_layout = QVBoxLayout(progress_frame)

        progress_title = QLabel("📈 Reading Progress")
        progress_title.setFont(QFont("Segoe UI", 14, QFont.Weight.Bold))
        progress_title.setStyleSheet("color: #6c00ff;")
        progress_layout.addWidget(progress_title)

        if stats.get('total_books', 0) > 0:
            completion_rate = (stats.get('completed', 0) / stats.get('total_books', 0)) * 100
            reading_rate = (stats.get('reading', 0) / stats.get('total_books', 0)) * 100

            progress_text = f"""
            <div style='padding: 10px; font-size: 12pt;'>
            <p>Completion Rate: <b>{completion_rate:.1f}%</b></p>
            <p>Currently Reading: <b>{reading_rate:.1f}%</b> of library</p>
            <p>Books to Read: <b>{to_read}</b> remaining</p>
            </div>
            """
        else:
            progress_text = "<div style='padding: 10px;'><p>No books in library yet. Start adding books!</p></div>"

        progress_label = QLabel(progress_text)
        progress_label.setFont(QFont("Segoe UI", 11))
        progress_label.setTextFormat(Qt.TextFormat.RichText)
        progress_layout.addWidget(progress_label)

        layout.addWidget(progress_frame)

        # Close button
        close_btn = QPushButton("Close")
        close_btn.setStyleSheet("""
            QPushButton {
                background-color: #6c00ff;
                color: white;
                padding: 12px 24px;
                border-radius: 6px;
                border: none;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #4b00c2;
            }
        """)
        close_btn.clicked.connect(self.accept)
        layout.addWidget(close_btn, alignment=Qt.AlignmentFlag.AlignCenter)

    def create_stat_card(self, icon, value, label, color):
        card = QFrame()
        card.setStyleSheet(f"""
            QFrame {{
                background-color: {color};
                border-radius: 12px;
                padding: 15px;
            }}
        """)
        card_layout = QVBoxLayout(card)

        icon_label = QLabel(icon)
        icon_label.setFont(QFont("Segoe UI", 24))
        icon_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        card_layout.addWidget(icon_label)

        value_label = QLabel(value)
        value_label.setFont(QFont("Segoe UI", 22, QFont.Weight.Bold))
        value_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        value_label.setStyleSheet("color: white;")
        card_layout.addWidget(value_label)

        label_label = QLabel(label)
        label_label.setFont(QFont("Segoe UI", 11))
        label_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        label_label.setStyleSheet("color: white;")
        card_layout.addWidget(label_label)

        return card