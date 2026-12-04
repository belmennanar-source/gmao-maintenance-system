
import sys

from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget,
    QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QFrame, QGridLayout
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont


class GMAOPDA(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("GMAO PDA - Gestion de Maintenance")
        self.resize(1200, 750)
        self.setMinimumSize(950, 600)

        self.setStyleSheet("""
            QMainWindow, QWidget {
                background-color: #F3F6FA;
                color: #263445;
                font-family: Segoe UI;
            }

            QFrame#sidebar {
                background-color: #14283F;
                border: none;
            }

            QLabel#logo {
                color: white;
                font-size: 23px;
                font-weight: bold;
            }

            QPushButton {
                background-color: transparent;
                color: #D5E0EC;
                border: none;
                padding: 14px;
                text-align: left;
                font-size: 14px;
                border-radius: 7px;
            }

            QPushButton:hover {
                background-color: #294662;
                color: white;
            }

            QLabel#title {
                font-size: 26px;
                font-weight: bold;
                color: #172D46;
            }

            QFrame#stat {
                background-color: white;
                border-radius: 12px;
            }

            QLabel#number {
                font-size: 30px;
                font-weight: bold;
                color: #1976D2;
            }

            QLabel#description {
                color: #64748B;
                font-size: 13px;
            }
        """)

        central = QWidget()
        self.setCentralWidget(central)

        main_layout = QHBoxLayout(central)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # SIDEBAR
        sidebar = QFrame()
        sidebar.setObjectName("sidebar")
        sidebar.setFixedWidth(230)

        side_layout = QVBoxLayout(sidebar)
        side_layout.setContentsMargins(15, 25, 15, 20)

        logo = QLabel("GMAO PDA")
        logo.setObjectName("logo")
        side_layout.addWidget(logo)

        subtitle = QLabel("PORT DE DAKHLA ATLANTIQUE")
        subtitle.setStyleSheet(
            "color: #91A8BE; font-size: 9px; margin-bottom: 25px;"
        )
        side_layout.addWidget(subtitle)

        menus = [
            "▦   Dashboard",
            "⚙   Equipements",
            "🔧   Maintenance",
            "▤   Interventions",
            "♙   Techniciens",
            "▣   Stock",
            "▤   Fournisseurs",
            "◷   Historique",
            "▥   Rapports",
        ]

        for menu in menus:
            button = QPushButton(menu)
            side_layout.addWidget(button)

        side_layout.addStretch()

        version = QLabel("GMAO PDA | Version 1.0")
        version.setStyleSheet("color: #91A8BE; font-size: 10px;")
        side_layout.addWidget(version)

        # MAIN CONTENT
        content = QWidget()
        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(30, 25, 30, 25)
        content_layout.setSpacing(20)

        header = QHBoxLayout()

        title = QLabel("Tableau de bord")
        title.setObjectName("title")

        header.addWidget(title)
        header.addStretch()

        user = QLabel("Administrateur")
        user.setStyleSheet(
            "background: white; padding: 12px; border-radius: 8px;"
        )
        header.addWidget(user)

        content_layout.addLayout(header)

        welcome = QLabel(
            "Bienvenue dans votre système de gestion de maintenance."
        )
        welcome.setStyleSheet("color: #64748B; font-size: 14px;")
        content_layout.addWidget(welcome)

        # STATISTICS
        grid = QGridLayout()
        grid.setSpacing(15)

        statistics = [
            ("00", "Equipements"),
            ("00", "Interventions"),
            ("00", "Maintenances préventives"),
            ("00", "Maintenances correctives"),
        ]

        for index, (number, description) in enumerate(statistics):

            card = QFrame()
            card.setObjectName("stat")
            card.setMinimumHeight(130)

            card_layout = QVBoxLayout(card)
            card_layout.setContentsMargins(20, 18, 20, 18)

            number_label = QLabel(number)
            number_label.setObjectName("number")

            description_label = QLabel(description)
            description_label.setObjectName("description")

            card_layout.addWidget(number_label)
            card_layout.addWidget(description_label)
            card_layout.addStretch()

            grid.addWidget(card, index // 2, index % 2)

        content_layout.addLayout(grid)

        # EQUIPMENT SECTION
        section = QLabel("Gestion des équipements")
        section.setStyleSheet(
            "font-size: 19px; font-weight: bold; margin-top: 15px;"
        )
        content_layout.addWidget(section)

        info = QLabel(
            "• Défenses d'accostage\n\n"
            "• Bollards d'amarrage\n\n"
            "Les équipements seront enregistrés dans la base de données."
        )

        info.setStyleSheet("""
            background-color: white;
            padding: 20px;
            border-radius: 12px;
            font-size: 14px;
        """)

        content_layout.addWidget(info)
        content_layout.addStretch()

        main_layout.addWidget(sidebar)
        main_layout.addWidget(content)

        self.showMaximized()


if __name__ == "__main__":

    app = QApplication(sys.argv)

    window = GMAOPDA()
    window.show()

    sys.exit(app.exec())


