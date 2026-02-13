import sys
import sqlite3
from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLabel, QLineEdit, QTableWidget, QTableWidgetItem, QStackedWidget,QMessageBox


#Database
conn = sqlite3.connect("contacts.db")
cursor = conn.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS contacts(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    phone TEXT UNIQUE,
    email TEXT,
    address TEXT
)
""")
conn.commit()


class ContactApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Contact Book")
        self.setGeometry(200, 200, 800, 500)

        self.selected_name = None
        self.selected_phone = None
        self.selected_email = None
        self.selected_address = None

        self.combination = QStackedWidget()
        self.home_page = self.create_home_page()
        self.add_page = self.create_add_page()

        self.combination.addWidget(self.home_page)
        self.combination.addWidget(self.add_page)

        layout = QVBoxLayout(self)
        layout.addWidget(self.combination)

        self.load_contacts()

    # Home Page
    def create_home_page(self):
        page = QWidget()
        layout = QVBoxLayout(page)

        # Top bar
        top_bar = QHBoxLayout()
        title = QLabel("📒 My Contacts")
        title.setStyleSheet("font-size: 20px; font-weight: bold;")

        add_btn = QPushButton("➕")
        add_btn.setFixedWidth(40)
        add_btn.clicked.connect(lambda: self.combination.setCurrentIndex(1))

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search by name or phone...")
        search_btn = QPushButton("Search")
        search_btn.clicked.connect(self.search_contact)

        top_bar.addWidget(title)
        top_bar.addStretch()
        top_bar.addWidget(self.search_input)
        top_bar.addWidget(search_btn)
        top_bar.addWidget(add_btn)

        # Table
        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["Name", "Phone", "Address","Email"])
        self.table.cellClicked.connect(self.selected_contact)
        self.table.horizontalHeader().setStretchLastSection(True)

        layout.addLayout(top_bar)
        layout.addWidget(self.table)

        return page

    # Add Page
    def create_add_page(self):
        page = QWidget()
        layout = QVBoxLayout(page)

        back_btn = QPushButton("⬅ Back")
        back_btn.clicked.connect(lambda: [self.combination.setCurrentIndex(0),self.clear_fields()])

        self.name = QLabel("Name")
        self.name.setStyleSheet("font-size: 15px; font-weight: bold;")

        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Name")

        self.phone = QLabel("Phone")
        self.phone.setStyleSheet("font-size: 15px; font-weight: bold;")

        self.phone_input = QLineEdit()
        self.phone_input.setPlaceholderText("Phone")

        self.email = QLabel("Email")
        self.email.setStyleSheet("font-size: 15px; font-weight: bold;")

        self.email_input = QLineEdit()
        self.email_input.setPlaceholderText("Email")

        self.adrress = QLabel("Address")
        self.adrress.setStyleSheet("font-size: 15px; font-weight: bold;")

        self.address_input = QLineEdit()
        self.address_input.setPlaceholderText("Address")

        save_btn = QPushButton("Save Contact")
        save_btn.clicked.connect(self.save_contact)

        update_btn = QPushButton("Update Contact")
        update_btn.clicked.connect(self.update_contact)

        delete_btn = QPushButton("Delete Contact")
        delete_btn.clicked.connect(self.delete_contact)

        layout.addWidget(back_btn)
        layout.addWidget(self.name)
        layout.addWidget(self.name_input)
        layout.addWidget(self.phone)
        layout.addWidget(self.phone_input)
        layout.addWidget(self.email)
        layout.addWidget(self.email_input)
        layout.addWidget(self.adrress)
        layout.addWidget(self.address_input)
        layout.addWidget(update_btn)
        layout.addWidget(save_btn)
        layout.addWidget(delete_btn)
        layout.addStretch()

        return page

    # Functions
    def selected_contact(self,row):
        self.selected_name = self.table.item(row,0).text()
        self.name_input.setText(self.selected_name)

        self.selected_phone = self.table.item(row,1).text()
        self.phone_input.setText(self.selected_phone)

        self.selected_email = self.table.item(row,3).text()
        self.email_input.setText(self.selected_email)

        self.selected_address = self.table.item(row,2).text()
        self.address_input.setText(self.selected_address)

        self.combination.setCurrentIndex(1)

    def load_contacts(self):
        self.table.setRowCount(0)
        cursor.execute("SELECT name, phone, address, email FROM contacts")
        row = 0

        for data in cursor.fetchall():
            self.table.insertRow(row)
            col = 0
            for item in data:
                self.table.setItem(row, col, QTableWidgetItem(item))
                col+=1
            row += 1

    def save_contact(self):
        name = self.name_input.text()
        phone = self.phone_input.text()
        email = self.email_input.text()
        address = self.address_input.text()

        if not name or not phone:
            QMessageBox.warning(self, "Error", "Name and Phone required!")
            return

        try:
            cursor.execute("INSERT INTO contacts(name, phone, email, address) VALUES(?,?,?,?)",
                       (name, phone, email, address))
            conn.commit()
        except sqlite3.IntegrityError:
            QMessageBox.warning(self,"Duplicate","Phone number already exists.")
            return

        self.name_input.clear()
        self.phone_input.clear()
        self.email_input.clear()
        self.address_input.clear()
        self.load_contacts()
        self.combination.setCurrentIndex(0)

    def update_contact(self):
        if not self.selected_name:
            QMessageBox.warning(self,"Alert","Select contact from list.")
            return

        cursor.execute("""UPDATE contacts SET name=?,phone=?,email=?,address=? WHERE name=?""",
                       (self.name_input.text(),
                                  self.phone_input.text(),
                                  self.email_input.text(),
                                  self.address_input.text(),
                                  self.selected_name)
                       )
        conn.commit()
        self.load_contacts()
        self.combination.setCurrentIndex(0)
        self.selected_name = None
        self.clear_fields()

    def delete_contact(self):
        if not self.selected_name:
            QMessageBox.warning(self,"Alert","Select contact from list.")
            return

        reply = QMessageBox.question(self,"Confirm",f"Do you want to delete {self.selected_name} from contact book.")
        if reply == QMessageBox.Yes:
            cursor.execute("DELETE FROM contacts WHERE phone=?",(self.selected_phone,))
            conn.commit()
            self.selected_name = None
            self.selected_phone = None
            self.load_contacts()
            self.clear_fields()

    def search_contact(self):
        keyword = self.search_input.text()
        self.table.setRowCount(0)
        cursor.execute("""
                    SELECT name, phone, address, email FROM contacts
                    WHERE name LIKE ? OR phone LIKE ?
                """, (f"%{keyword}%", f"%{keyword}%"))
        row = 0
        for data in cursor.fetchall():
            self.table.insertRow(row)
            col = 0
            for item in data:
                self.table.setItem(row, col, QTableWidgetItem(item))
                col += 1
            row += 1

    def clear_fields(self):
        self.name_input.clear()
        self.email_input.clear()
        self.phone_input.clear()
        self.address_input.clear()


app = QApplication(sys.argv)
window = ContactApp()
window.show()
sys.exit(app.exec())