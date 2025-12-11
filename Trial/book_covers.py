# book_covers.py - Handle book cover images
import os
from PyQt6.QtGui import QPixmap, QImage
from PyQt6.QtCore import Qt


class BookCoverManager:
    def __init__(self):
        self.cover_cache = {}
        self.placeholder_color = (45, 45, 45)  # Dark gray placeholder

    def get_cover_path(self, title):
        """Get cover path based on book title"""
        title_lower = title.lower().replace(" ", "_").replace(":", "").replace("'", "")

        # Check for specific PNG files you sent
        cover_files = {
            "1984": "1984.png",
            "to_kill_a_mockingbird": "To_Kill_A_MockingBird.png",
            "it": "IT.png",
            "the_shining": "Shining.png"
        }

        # Check for exact matches first
        if title_lower in cover_files:
            return cover_files[title_lower]

        # Check for partial matches
        for key in cover_files.keys():
            if key in title_lower:
                return cover_files[key]

        return None

    def load_cover(self, title, size=(200, 300)):
        """Load cover image or create placeholder"""
        if title in self.cover_cache:
            return self.cover_cache[title]

        cover_path = self.get_cover_path(title)

        if cover_path and os.path.exists(cover_path):
            pixmap = QPixmap(cover_path)
            if not pixmap.isNull():
                pixmap = pixmap.scaled(size[0], size[1],
                                       Qt.AspectRatioMode.KeepAspectRatioByExpanding,
                                       Qt.TransformationMode.SmoothTransformation)
                self.cover_cache[title] = pixmap
                return pixmap

        # Create a placeholder with first letter of title
        return self.create_placeholder(title, size)

    def create_placeholder(self, title, size):
        """Create a colored placeholder with book initial"""
        from PyQt6.QtGui import QPainter, QColor, QBrush, QFont
        from PyQt6.QtCore import QRect

        # Create empty pixmap
        pixmap = QPixmap(size[0], size[1])
        pixmap.fill(QColor(*self.placeholder_color))

        # Draw initial
        painter = QPainter(pixmap)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        # Choose color based on title hash
        title_hash = hash(title) % 360
        color = QColor.fromHsl(title_hash, 150, 60)
        painter.setBrush(QBrush(color))
        painter.setPen(Qt.PenStyle.NoPen)
        painter.drawRect(0, 0, size[0], size[1])

        # Draw book initial
        initial = title[0].upper() if title else "?"
        painter.setFont(QFont("Arial", 72, QFont.Weight.Bold))
        painter.setPen(QColor(255, 255, 255))
        painter.drawText(QRect(0, 0, size[0], size[1]),
                         Qt.AlignmentFlag.AlignCenter, initial)

        painter.end()

        self.cover_cache[title] = pixmap
        return pixmap


# Global instance
cover_manager = BookCoverManager()