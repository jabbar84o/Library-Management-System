

# import pickle
# from Book import Book
# from User import User

# class Library:
#     def __init__(self):
#         # Load saved books and users from pickle files (if they exist)
#         self.books = self.load_data("books.pkl")
#         self.users = self.load_data("users.pkl")

#         # If no books found in file, add some sample books
#         if not self.books:
#             self.books = [
#                 Book(1, "Harry Potter and the Sorcerer's Stone", "J.K. Rowling", 5),
#                 Book(2, "The Hobbit", "J.R.R. Tolkien", 3),
#                 Book(3, "1984", "George Orwell", 4),
#                 Book(4, "To Kill a Mockingbird", "Harper Lee", 2)
#             ]
#             self.save_data("books.pkl", self.books)  # Save these books to file

#         # If no users found, add one default user
#         if not self.users:
#             self.users = [User(1, "Alice")]
#             self.save_data("users.pkl", self.users)

#     # ---------- Book and User Management ----------
#     def add_book(self, book):
#         """Add a new book and save permanently"""
#         self.books.append(book)
#         self.save_data("books.pkl", self.books)
#         print(f"Book '{book.title}' added and saved successfully!")

#     def list_books(self):
#         """Show all books available in the library"""
#         if not self.books:
#             print("No books available.")
#         else:
#             for book in self.books:
#                 book.display_book_info()

#     def search_book_by_title(self, title):
#         """Search books by title (case-insensitive)"""
#         return [book for book in self.books if title.lower() in book.title.lower()]

#     def register_user(self, user):
#         """Register a new user and save permanently"""
#         if any(u.user_id == user.user_id for u in self.users):
#             print("User ID already exists!")
#         else:
#             self.users.append(user)
#             self.save_data("users.pkl", self.users)
#             print(f"User {user.name} registered successfully and saved!")

#     # ---------- Borrow & Return ----------
#     def borrow_book(self, user_id, book_id):
#         """Allow a user to borrow a book if available"""
#         # Find user and book using their IDs
#         user = next((u for u in self.users if u.user_id == user_id), None)
#         book = next((b for b in self.books if b.book_id == book_id), None)

#         if user and book:
#             user.borrow_book(book)  # Borrow the book
#             # Save updated data
#             self.save_data("books.pkl", self.books)
#             self.save_data("users.pkl", self.users)
#         else:
#             print("Invalid User ID or Book ID.")

#     def return_book(self, user_id, book_id):
#         """Allow a user to return a borrowed book"""
#         user = next((u for u in self.users if u.user_id == user_id), None)
#         book = next((b for b in self.books if b.book_id == book_id), None)

#         if user and book:
#             user.return_book(book)  # Return the book
#             # Save updated data
#             self.save_data("books.pkl", self.books)
#             self.save_data("users.pkl", self.users)
#         else:
#             print("Invalid User ID or Book ID.")

#     # ---------- Pickle Save & Load ----------
#     def save_data(self, filename, data):
#         """Save any object (books/users) to file using pickle"""
#         with open(filename, "wb") as f:
#             pickle.dump(data, f)

#     def load_data(self, filename):
#         """Load data from a pickle file, return empty list if not found"""
#         try:
#             with open(filename, "rb") as f:
#                 return pickle.load(f)
#         except FileNotFoundError:
#             return []


# # ---------- MAIN PROGRAM ----------
# def main():
#     library = Library()  # Create library object

#     while True:
#         # Display menu options
#         print("\n Library Management System ")
#         print("1. View All Books")
#         print("2. Add Book")
#         print("3. Search Book by Title")
#         print("4. Register User")
#         print("5. Borrow Book")
#         print("6. Return Book")
#         print("7. Exit")

#         choice = input("Enter your choice: ")

#         if choice == '1':
#             library.list_books()

#         elif choice == '2':
#             # Get book details from user
#             book_id = int(input("Enter Book ID: "))
#             title = input("Enter Title: ")
#             author = input("Enter Author: ")
#             quantity = int(input("Enter Quantity: "))
#             library.add_book(Book(book_id, title, author, quantity))

#         elif choice == '3':
#             # Search book by title
#             title = input("Enter Title to Search: ")
#             results = library.search_book_by_title(title)
#             if results:
#                 for book in results:
#                     book.display_book_info()
#             else:
#                 print("No matching books found.")

#         elif choice == '4':
#             # Register a new user
#             user_id = int(input("Enter User ID: "))
#             name = input("Enter User Name: ")
#             library.register_user(User(user_id, name))

#         elif choice == '5':
#             # Borrow a book
#             user_id = int(input("Enter User ID: "))
#             book_id = int(input("Enter Book ID to Borrow: "))
#             library.borrow_book(user_id, book_id)

#         elif choice == '6':
#             # Return a book
#             user_id = int(input("Enter User ID: "))
#             book_id = int(input("Enter Book ID to Return: "))
#             library.return_book(user_id, book_id)

#         elif choice == '7':
#             # Exit program
#             print(" Exiting... All data saved permanently. ")
#             break

#         else:
#             print("Invalid choice! Try again.")


# # Run the program
# if __name__ == "__main__":
#     main()








# import pickle
# from Book import Book
# from User import User

# class Library:
#     def __init__(self):
#         self.books = self.load_data("books.pkl")
#         self.users = self.load_data("users.pkl")

#         if not self.books:
#             self.books = [
#                 Book(1, "Harry Potter and the Sorcerer's Stone", "J.K. Rowling", 5),
#                 Book(2, "The Hobbit", "J.R.R. Tolkien", 3),
#                 Book(3, "1984", "George Orwell", 4),
#                 Book(4, "To Kill a Mockingbird", "Harper Lee", 2)
#             ]
#             self.save_data("books.pkl", self.books)

#         if not self.users:
#             self.users = [User(1, "Alice")]
#             self.save_data("users.pkl", self.users)

#     # ---------- Book and User Management ----------
#     def add_book(self, book):
#         self.books.append(book)
#         self.save_data("books.pkl", self.books)
#         print(f"Book '{book.title}' added successfully!")

#     def list_books(self):
#         if not self.books:
#             print("No books available.")
#         else:
#             for book in self.books:
#                 book.display_book_info()

#     def search_book_by_title(self, title):
#         return [book for book in self.books if title.lower() in book.title.lower()]

#     def register_user(self, user):
#         if any(u.user_id == user.user_id for u in self.users):
#             print("User ID already exists!")
#         else:
#             self.users.append(user)
#             self.save_data("users.pkl", self.users)
#             print(f"User {user.name} registered successfully!")

#     def count_registered_users(self):
#         """Show total number of registered users"""
#         total = len(self.users)
#         print(f"Total Registered Users: {total}")

#     def remove_book(self, book_id):
#         """Remove a book using its ID"""
#         for book in self.books:
#             if book.book_id == book_id:
#                 self.books.remove(book)
#                 self.save_data("books.pkl", self.books)
#                 print(f"Book '{book.title}' removed successfully!")
#                 return
#         print("Book ID not found!")

#     # ---------- Borrow & Return ----------
#     def borrow_book(self, user_id, book_id):
#         user = next((u for u in self.users if u.user_id == user_id), None)
#         book = next((b for b in self.books if b.book_id == book_id), None)

#         if user and book:
#             user.borrow_book(book)
#             self.save_data("books.pkl", self.books)
#             self.save_data("users.pkl", self.users)
#         else:
#             print("Invalid User ID or Book ID.")

#     def return_book(self, user_id, book_id):
#         user = next((u for u in self.users if u.user_id == user_id), None)
#         book = next((b for b in self.books if b.book_id == book_id), None)

#         if user and book:
#             user.return_book(book)
#             self.save_data("books.pkl", self.books)
#             self.save_data("users.pkl", self.users)
#         else:
#             print("Invalid User ID or Book ID.")

#     # ---------- Pickle Save & Load ----------
#     def save_data(self, filename, data):
#         with open(filename, "wb") as f:
#             pickle.dump(data, f)

#     def load_data(self, filename):
#         try:
#             with open(filename, "rb") as f:
#                 return pickle.load(f)
#         except FileNotFoundError:
#             return []


# # ---------- MAIN PROGRAM ----------
# def main():
#     library = Library()

#     while True:
#         print("\n📚 Library Management System 📚")
#         print("1. View All Books")
#         print("2. Add Book")
#         print("3. Search Book by Title")
#         print("4. Register User")
#         print("5. Borrow Book")
#         print("6. Return Book")
#         print("7. Exit")
#         print("8. View Total Registered Users")  # New Feature
#         print("9. Remove a Book")                # New Feature

#         choice = input("Enter your choice: ")

#         if choice == '1':
#             library.list_books()

#         elif choice == '2':
#             book_id = int(input("Enter Book ID: "))
#             title = input("Enter Title: ")
#             author = input("Enter Author: ")
#             quantity = int(input("Enter Quantity: "))
#             library.add_book(Book(book_id, title, author, quantity))

#         elif choice == '3':
#             title = input("Enter Title to Search: ")
#             results = library.search_book_by_title(title)
#             if results:
#                 for book in results:
#                     book.display_book_info()
#             else:
#                 print("No matching books found.")

#         elif choice == '4':
#             user_id = int(input("Enter User ID: "))
#             name = input("Enter User Name: ")
#             library.register_user(User(user_id, name))

#         elif choice == '5':
#             user_id = int(input("Enter User ID: "))
#             book_id = int(input("Enter Book ID to Borrow: "))
#             library.borrow_book(user_id, book_id)

#         elif choice == '6':
#             user_id = int(input("Enter User ID: "))
#             book_id = int(input("Enter Book ID to Return: "))
#             library.return_book(user_id, book_id)

#         elif choice == '8':
#             library.count_registered_users()

#         elif choice == '9':
#             book_id = int(input("Enter Book ID to Remove: "))
#             library.remove_book(book_id)

#         elif choice == '7':
#             print("Exiting... All data saved permanently.")
#             break

#         else:
#             print("Invalid choice! Try again.")


# if __name__ == "__main__":
#     main()









# # library.py
# import pickle
# import os
# from typing import List

# # ----------------- Data Classes -----------------
# class Book:
#     def __init__(self, book_id: int, title: str, author: str, quantity: int):
#         self.book_id = book_id
#         self.title = title
#         self.author = author
#         self.quantity = quantity  # current available copies

#     def display_book_info(self):
#         print(f"ID: {self.book_id} | Title: {self.title} | Author: {self.author} | Available: {self.quantity}")

# class User:
#     def __init__(self, user_id: int, name: str):
#         self.user_id = user_id
#         self.name = name
#         self.borrowed_books: List[int] = []  # store book_ids

#     def display_user_info(self):
#         print(f"User ID: {self.user_id} | Name: {self.name} | Borrowed: {len(self.borrowed_books)}")

#     def borrow_book(self, book: Book):
#         if book.quantity <= 0:
#             print(f"Sorry — '{book.title}' is not available right now.")
#             return False
#         self.borrowed_books.append(book.book_id)
#         book.quantity -= 1
#         print(f"'{book.title}' borrowed successfully by {self.name}.")
#         return True

#     def return_book(self, book: Book):
#         if book.book_id not in self.borrowed_books:
#             print(f"{self.name} has not borrowed '{book.title}'.")
#             return False
#         self.borrowed_books.remove(book.book_id)
#         book.quantity += 1
#         print(f"'{book.title}' returned successfully by {self.name}.")
#         return True

# # ----------------- Library System -----------------
# class Library:
#     BOOKS_FILE = "books.pkl"
#     USERS_FILE = "users.pkl"

#     def __init__(self):
#         self.books: List[Book] = self.load_data(self.BOOKS_FILE)
#         self.users: List[User] = self.load_data(self.USERS_FILE)

#         # Seed sample data if empty
#         if not self.books:
#             self.books = [
#                 Book(1, "Harry Potter and the Sorcerer's Stone", "J.K. Rowling", 5),
#                 Book(2, "The Hobbit", "J.R.R. Tolkien", 3),
#                 Book(3, "1984", "George Orwell", 4),
#                 Book(4, "To Kill a Mockingbird", "Harper Lee", 2)
#             ]
#             self.save_data(self.BOOKS_FILE, self.books)

#         if not self.users:
#             self.users = [User(1, "Alice")]
#             self.save_data(self.USERS_FILE, self.users)

#     # ---------- Persistence ----------
#     def save_data(self, filename, data):
#         with open(filename, "wb") as f:
#             pickle.dump(data, f)

#     def load_data(self, filename):
#         try:
#             with open(filename, "rb") as f:
#                 return pickle.load(f)
#         except (FileNotFoundError, EOFError):
#             return []

#     # ---------- Book Management ----------
#     def generate_new_book_id(self):
#         if not self.books:
#             return 1
#         return max(b.book_id for b in self.books) + 1

#     def add_book(self, title, author, quantity):
#         new_id = self.generate_new_book_id()
#         book = Book(new_id, title, author, quantity)
#         self.books.append(book)
#         self.save_data(self.BOOKS_FILE, self.books)
#         print(f"Book added: ID {new_id} - '{title}'")

#     def list_books(self):
#         if not self.books:
#             print("No books in the library.")
#             return
#         print("\n--- All Books ---")
#         for b in self.books:
#             b.display_book_info()

#     def find_book_by_id(self, book_id):
#         return next((b for b in self.books if b.book_id == book_id), None)

#     def search_book_by_title(self, title):
#         return [b for b in self.books if title.lower() in b.title.lower()]

#     def update_book_info(self, book_id, new_title=None, new_author=None, new_quantity=None):
#         book = self.find_book_by_id(book_id)
#         if not book:
#             print("Book ID not found.")
#             return False
#         if new_title:
#             book.title = new_title
#         if new_author:
#             book.author = new_author
#         if new_quantity is not None:
#             if new_quantity < 0:
#                 print("Quantity cannot be negative.")
#                 return False
#             # Adjusting quantity: if some copies are borrowed, current quantity shows available only.
#             # We allow admin to set current available quantity directly.
#             book.quantity = new_quantity
#         self.save_data(self.BOOKS_FILE, self.books)
#         print(f"Book ID {book_id} updated successfully.")
#         return True

#     def count_borrowed_copies_for_book(self, book_id):
#         # how many copies of this book are currently borrowed (based on users' borrowed_books)
#         return sum(user.borrowed_books.count(book_id) for user in self.users)

#     def remove_book(self, book_id):
#         book = self.find_book_by_id(book_id)
#         if not book:
#             print("Book ID not found.")
#             return False
#         borrowed = self.count_borrowed_copies_for_book(book_id)
#         if borrowed > 0:
#             print(f"Cannot remove '{book.title}'. There are {borrowed} borrowed copies currently.")
#             return False
#         self.books.remove(book)
#         self.save_data(self.BOOKS_FILE, self.books)
#         print(f"Book ID {book_id} - '{book.title}' removed successfully.")
#         return True

#     # ---------- User Management ----------
#     def generate_new_user_id(self):
#         if not self.users:
#             return 1
#         return max(u.user_id for u in self.users) + 1

#     def register_user(self, name):
#         new_id = self.generate_new_user_id()
#         user = User(new_id, name)
#         self.users.append(user)
#         self.save_data(self.USERS_FILE, self.users)
#         print(f"User registered: {name} (ID: {new_id})")
#         return user

#     def find_user_by_id(self, user_id):
#         return next((u for u in self.users if u.user_id == user_id), None)

#     def search_user_by_name(self, name_query):
#         return [u for u in self.users if name_query.lower() in u.name.lower()]

#     def list_users(self):
#         if not self.users:
#             print("No users registered.")
#             return
#         print("\n--- Registered Users ---")
#         for u in self.users:
#             u.display_user_info()

#     def count_registered_users(self):
#         return len(self.users)

#     # ---------- Borrow & Return ----------
#     def borrow_book(self, user_id, book_id):
#         user = self.find_user_by_id(user_id)
#         if not user:
#             print("User ID not found.")
#             return False
#         book = self.find_book_by_id(book_id)
#         if not book:
#             print("Book ID not found.")
#             return False
#         # Borrow via user's method (it updates both user and book)
#         success = user.borrow_book(book)
#         if success:
#             self.save_data(self.BOOKS_FILE, self.books)
#             self.save_data(self.USERS_FILE, self.users)
#         return success

#     def return_book(self, user_id, book_id):
#         user = self.find_user_by_id(user_id)
#         if not user:
#             print("User ID not found.")
#             return False
#         book = self.find_book_by_id(book_id)
#         if not book:
#             print("Book ID not found.")
#             return False
#         success = user.return_book(book)
#         if success:
#             self.save_data(self.BOOKS_FILE, self.books)
#             self.save_data(self.USERS_FILE, self.users)
#         return success

#     # ---------- Borrowed Books Listing ----------
#     def list_borrowed_books_by_user(self, user_id):
#         user = self.find_user_by_id(user_id)
#         if not user:
#             print("User ID not found.")
#             return
#         print(f"\nBorrowed books for {user.name} (ID: {user.user_id}):")
#         if not user.borrowed_books:
#             print("No borrowed books.")
#             return
#         for bid in user.borrowed_books:
#             book = self.find_book_by_id(bid)
#             if book:
#                 print(f"- {book.title} (ID: {book.book_id})")
#             else:
#                 print(f"- Book ID {bid} (no longer exists in catalog)")

#     def list_all_borrowed(self):
#         print("\n--- All Borrowed Books ---")
#         any_borrowed = False
#         for u in self.users:
#             if u.borrowed_books:
#                 any_borrowed = True
#                 print(f"\n{u.name} (ID: {u.user_id}) has borrowed:")
#                 for bid in u.borrowed_books:
#                     book = self.find_book_by_id(bid)
#                     if book:
#                         print(f"  - {book.title} (ID: {book.book_id})")
#                     else:
#                         print(f"  - Book ID {bid} (missing from catalog)")
#         if not any_borrowed:
#             print("No books are currently borrowed.")

#     # ---------- Stats ----------
#     def stats(self):
#         total_books_count = len(self.books)
#         total_available_copies = sum(b.quantity for b in self.books)
#         total_borrowed_records = sum(len(u.borrowed_books) for u in self.users)
#         total_users = self.count_registered_users()
#         print("\n--- Library Stats ---")
#         print(f"Total distinct book titles: {total_books_count}")
#         print(f"Total available copies (sum): {total_available_copies}")
#         print(f"Total borrowed copies (records): {total_borrowed_records}")
#         print(f"Total registered users: {total_users}")

# # ----------------- CLI Menus -----------------
# ADMIN_PASSWORD = "admin123"

# def admin_menu(library: Library):
#     while True:
#         print("\n--- Admin Menu ---")
#         print("1. Add Book")
#         print("2. Remove Book")
#         print("3. Update Book Info")
#         print("4. View All Books")
#         print("5. View All Borrowed Books")
#         print("6. View All Users")
#         print("7. View Library Stats")
#         print("8. Logout")
#         choice = input("Enter choice: ").strip()

#         if choice == '1':
#             title = input("Title: ").strip()
#             author = input("Author: ").strip()
#             try:
#                 qty = int(input("Quantity: ").strip())
#                 if qty < 0:
#                     print("Quantity must be 0 or greater.")
#                     continue
#             except ValueError:
#                 print("Enter a valid integer quantity.")
#                 continue
#             library.add_book(title, author, qty)

#         elif choice == '2':
#             try:
#                 bid = int(input("Enter Book ID to remove: ").strip())
#             except ValueError:
#                 print("Invalid Book ID.")
#                 continue
#             library.remove_book(bid)

#         elif choice == '3':
#             try:
#                 bid = int(input("Enter Book ID to update: ").strip())
#             except ValueError:
#                 print("Invalid Book ID.")
#                 continue
#             book = library.find_book_by_id(bid)
#             if not book:
#                 print("Book ID not found.")
#                 continue
#             print("Leave field empty to keep current value.")
#             new_title = input(f"New Title (current: {book.title}): ").strip()
#             new_author = input(f"New Author (current: {book.author}): ").strip()
#             qty_input = input(f"New Available Quantity (current: {book.quantity}): ").strip()
#             new_qty = None
#             if qty_input != "":
#                 try:
#                     new_qty = int(qty_input)
#                     if new_qty < 0:
#                         print("Quantity cannot be negative.")
#                         continue
#                 except ValueError:
#                     print("Invalid quantity.")
#                     continue
#             library.update_book_info(bid,
#                                      new_title if new_title else None,
#                                      new_author if new_author else None,
#                                      new_qty)

#         elif choice == '4':
#             library.list_books()

#         elif choice == '5':
#             library.list_all_borrowed()

#         elif choice == '6':
#             library.list_users()

#         elif choice == '7':
#             library.stats()

#         elif choice == '8':
#             print("Admin logged out.")
#             break
#         else:
#             print("Invalid choice. Try again.")

# def user_menu(library: Library, user: User):
#     while True:
#         print(f"\n--- User Menu ({user.name} | ID: {user.user_id}) ---")
#         print("1. View All Books")
#         print("2. Search Book by Title")
#         print("3. Borrow Book")
#         print("4. Return Book")
#         print("5. My Borrowed Books")
#         print("6. Logout")
#         choice = input("Enter choice: ").strip()

#         if choice == '1':
#             library.list_books()

#         elif choice == '2':
#             q = input("Enter title to search: ").strip()
#             results = library.search_book_by_title(q)
#             if results:
#                 for b in results:
#                     b.display_book_info()
#             else:
#                 print("No matching books found.")

#         elif choice == '3':
#             try:
#                 bid = int(input("Enter Book ID to borrow: ").strip())
#             except ValueError:
#                 print("Invalid Book ID.")
#                 continue
#             library.borrow_book(user.user_id, bid)

#         elif choice == '4':
#             try:
#                 bid = int(input("Enter Book ID to return: ").strip())
#             except ValueError:
#                 print("Invalid Book ID.")
#                 continue
#             library.return_book(user.user_id, bid)

#         elif choice == '5':
#             library.list_borrowed_books_by_user(user.user_id)

#         elif choice == '6':
#             print("User logged out.")
#             break
#         else:
#             print("Invalid choice. Try again.")

# def main_menu():
#     library = Library()
#     while True:
#         print("\n=== Library Management System ===")
#         print("1. Admin Login")
#         print("2. User Login")
#         print("3. Register New User")
#         print("4. Search User (by name or ID)")
#         print("5. View Library Stats")
#         print("6. Exit")
#         choice = input("Enter choice: ").strip()

#         if choice == '1':
#             pwd = input("Enter admin password: ").strip()
#             if pwd == ADMIN_PASSWORD:
#                 print("Admin authenticated.")
#                 admin_menu(library)
#             else:
#                 print("Wrong password.")

#         elif choice == '2':
#             try:
#                 uid = int(input("Enter your User ID: ").strip())
#             except ValueError:
#                 print("Invalid User ID.")
#                 continue
#             user = library.find_user_by_id(uid)
#             if not user:
#                 print("User ID not found. Please register first.")
#             else:
#                 user_menu(library, user)

#         elif choice == '3':
#             name = input("Enter your name: ").strip()
#             if not name:
#                 print("Name cannot be empty.")
#                 continue
#             user = library.register_user(name)
#             print(f"Please note your User ID: {user.user_id}")

#         elif choice == '4':
#             sub = input("Search by (1) ID or (2) Name? Enter 1 or 2: ").strip()
#             if sub == '1':
#                 try:
#                     uid = int(input("Enter User ID: ").strip())
#                 except ValueError:
#                     print("Invalid ID.")
#                     continue
#                 user = library.find_user_by_id(uid)
#                 if user:
#                     user.display_user_info()
#                     if user.borrowed_books:
#                         print("Borrowed books:")
#                         for bid in user.borrowed_books:
#                             book = library.find_book_by_id(bid)
#                             if book:
#                                 print(f"- {book.title} (ID: {book.book_id})")
#                             else:
#                                 print(f"- Book ID {bid} (missing from catalog)")
#                 else:
#                     print("User not found.")
#             elif sub == '2':
#                 q = input("Enter name or part of name: ").strip()
#                 results = library.search_user_by_name(q)
#                 if results:
#                     for u in results:
#                         u.display_user_info()
#                 else:
#                     print("No matching users found.")
#             else:
#                 print("Invalid option.")

#         elif choice == '5':
#             library.stats()

#         elif choice == '6':
#             print("Exiting... All data saved.")
#             break

#         else:
#             print("Invalid choice. Try again.")

# if __name__ == "__main__":
#     main_menu()
















import pickle
import os
from typing import List

# ----------------- Data Classes -----------------
class Book:
    def __init__(self, book_id: int, title: str, author: str, quantity: int):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.quantity = quantity  # current available copies

    def display_book_info(self):
        print(f"ID: {self.book_id} | Title: {self.title} | Author: {self.author} | Available: {self.quantity}")

class User:
    def __init__(self, user_id: int, name: str):
        self.user_id = user_id
        self.name = name
        self.borrowed_books: List[int] = []  # store book_ids

    def display_user_info(self):
        print(f"User ID: {self.user_id} | Name: {self.name} | Borrowed: {len(self.borrowed_books)}")

    def borrow_book(self, book: Book):
        if book.quantity <= 0:
            print(f"Sorry — '{book.title}' is not available right now.")
            return False
        self.borrowed_books.append(book.book_id)
        book.quantity -= 1
        print(f"'{book.title}' borrowed successfully by {self.name}.")
        return True

    def return_book(self, book: Book):
        if book.book_id not in self.borrowed_books:
            print(f"{self.name} has not borrowed '{book.title}'.")
            return False
        self.borrowed_books.remove(book.book_id)
        book.quantity += 1
        print(f"'{book.title}' returned successfully by {self.name}.")
        return True


# ----------------- Library System -----------------
class Library:
    BOOKS_FILE = "books.pkl"
    USERS_FILE = "users.pkl"

    def __init__(self):
        self.books: List[Book] = self.load_data(self.BOOKS_FILE)
        self.users: List[User] = self.load_data(self.USERS_FILE)

        # Seed sample data if empty
        if not self.books:
            self.books = [
                Book(1, "Harry Potter and the Sorcerer's Stone", "J.K. Rowling", 5),
                Book(2, "The Hobbit", "J.R.R. Tolkien", 3),
                Book(3, "1984", "George Orwell", 4),
                Book(4, "To Kill a Mockingbird", "Harper Lee", 2)
            ]
            self.save_data(self.BOOKS_FILE, self.books)

        if not self.users:
            self.users = [User(1, "Alice")]
            self.save_data(self.USERS_FILE, self.users)

    # ---------- Persistence ----------
    def save_data(self, filename, data):
        with open(filename, "wb") as f:
            pickle.dump(data, f)

    def load_data(self, filename):
        try:
            with open(filename, "rb") as f:
                return pickle.load(f)
        except (FileNotFoundError, EOFError):
            return []

    # ---------- Book Management ----------
    def generate_new_book_id(self):
        if not self.books:
            return 1
        return max(b.book_id for b in self.books) + 1

    def add_book(self, title, author, quantity):
        new_id = self.generate_new_book_id()
        book = Book(new_id, title, author, quantity)
        self.books.append(book)
        self.save_data(self.BOOKS_FILE, self.books)
        print(f"Book added: ID {new_id} - '{title}'")

    def list_books(self):
        if not self.books:
            print("No books in the library.")
            return
        print("\n--- All Books ---")
        for b in self.books:
            b.display_book_info()

    def find_book_by_id(self, book_id):
        return next((b for b in self.books if b.book_id == book_id), None)

    def search_book_by_title(self, title):
        return [b for b in self.books if title.lower() in b.title.lower()]

    def update_book_info(self, book_id, new_title=None, new_author=None, new_quantity=None):
        book = self.find_book_by_id(book_id)
        if not book:
            print("Book ID not found.")
            return False
        if new_title:
            book.title = new_title
        if new_author:
            book.author = new_author
        if new_quantity is not None:
            if new_quantity < 0:
                print("Quantity cannot be negative.")
                return False
            book.quantity = new_quantity
        self.save_data(self.BOOKS_FILE, self.books)
        print(f"Book ID {book_id} updated successfully.")
        return True

    def count_borrowed_copies_for_book(self, book_id):
        return sum(user.borrowed_books.count(book_id) for user in self.users)

    def remove_book(self, book_id):
        book = self.find_book_by_id(book_id)
        if not book:
            print("Book ID not found.")
            return False
        borrowed = self.count_borrowed_copies_for_book(book_id)
        if borrowed > 0:
            print(f"Cannot remove '{book.title}'. There are {borrowed} borrowed copies currently.")
            return False
        self.books.remove(book)
        self.save_data(self.BOOKS_FILE, self.books)
        print(f"Book ID {book_id} - '{book.title}' removed successfully.")
        return True

    # ---------- User Management ----------
    def generate_new_user_id(self):
        if not self.users:
            return 1
        return max(u.user_id for u in self.users) + 1

    def register_user(self, name):
        new_id = self.generate_new_user_id()
        user = User(new_id, name)
        self.users.append(user)
        self.save_data(self.USERS_FILE, self.users)
        print(f"User registered: {name} (ID: {new_id})")
        return user

    def find_user_by_id(self, user_id):
        return next((u for u in self.users if u.user_id == user_id), None)

    def search_user_by_name(self, name_query):
        return [u for u in self.users if name_query.lower() in u.name.lower()]

    def list_users(self):
        if not self.users:
            print("No users registered.")
            return
        print("\n--- Registered Users ---")
        for u in self.users:
            u.display_user_info()

    def count_registered_users(self):
        return len(self.users)

    # ---------- Borrow & Return ----------
    def borrow_book(self, user_id, book_id):
        user = self.find_user_by_id(user_id)
        if not user:
            print("User ID not found.")
            return False
        book = self.find_book_by_id(book_id)
        if not book:
            print("Book ID not found.")
            return False
        success = user.borrow_book(book)
        if success:
            self.save_data(self.BOOKS_FILE, self.books)
            self.save_data(self.USERS_FILE, self.users)
        return success

    def return_book(self, user_id, book_id):
        user = self.find_user_by_id(user_id)
        if not user:
            print("User ID not found.")
            return False
        book = self.find_book_by_id(book_id)
        if not book:
            print("Book ID not found.")
            return False
        success = user.return_book(book)
        if success:
            self.save_data(self.BOOKS_FILE, self.books)
            self.save_data(self.USERS_FILE, self.users)
        return success

    # ---------- Borrowed Books Listing ----------
    def list_borrowed_books_by_user(self, user_id):
        user = self.find_user_by_id(user_id)
        if not user:
            print("User ID not found.")
            return
        print(f"\nBorrowed books for {user.name} (ID: {user.user_id}):")
        if not user.borrowed_books:
            print("No borrowed books.")
            return
        for bid in user.borrowed_books:
            book = self.find_book_by_id(bid)
            if book:
                print(f"- {book.title} (ID: {book.book_id})")
            else:
                print(f"- Book ID {bid} (no longer exists in catalog)")

    def list_all_borrowed(self):
        print("\n--- All Borrowed Books ---")
        any_borrowed = False
        for u in self.users:
            if u.borrowed_books:
                any_borrowed = True
                print(f"\n{u.name} (ID: {u.user_id}) has borrowed:")
                for bid in u.borrowed_books:
                    book = self.find_book_by_id(bid)
                    if book:
                        print(f"  - {book.title} (ID: {book.book_id})")
                    else:
                        print(f"  - Book ID {bid} (missing from catalog)")
        if not any_borrowed:
            print("No books are currently borrowed.")

    # ---------- Stats ----------
    def stats(self):
        total_books_count = len(self.books)
        total_available_copies = sum(b.quantity for b in self.books)
        total_borrowed_records = sum(len(u.borrowed_books) for u in self.users)
        total_users = self.count_registered_users()
        print("\n--- Library Stats ---")
        print(f"Total distinct book titles: {total_books_count}")
        print(f"Total available copies (sum): {total_available_copies}")
        print(f"Total borrowed copies (records): {total_borrowed_records}")
        print(f"Total registered users: {total_users}")


# ----------------- CLI Menus -----------------
ADMIN_PASSWORD = "admin123"

def admin_menu(library: Library):
    while True:
        print("\n--- Admin Menu ---")
        print("1. Add Book")
        print("2. Remove Book")
        print("3. Update Book Info")
        print("4. View All Books")
        print("5. View All Borrowed Books")
        print("6. View All Users")
        print("7. View Library Stats")
        print("8. Logout")
        choice = input("Enter choice: ").strip()

        if choice == '1':
            title = input("Title: ").strip()
            author = input("Author: ").strip()
            try:
                qty = int(input("Quantity: ").strip())
                if qty < 0:
                    print("Quantity must be 0 or greater.")
                    continue
            except ValueError:
                print("Enter a valid integer quantity.")
                continue
            library.add_book(title, author, qty)

        elif choice == '2':
            try:
                bid = int(input("Enter Book ID to remove: ").strip())
            except ValueError:
                print("Invalid Book ID.")
                continue
            library.remove_book(bid)

        elif choice == '3':
            try:
                bid = int(input("Enter Book ID to update: ").strip())
            except ValueError:
                print("Invalid Book ID.")
                continue
            book = library.find_book_by_id(bid)
            if not book:
                print("Book ID not found.")
                continue
            print("Leave field empty to keep current value.")
            new_title = input(f"New Title (current: {book.title}): ").strip()
            new_author = input(f"New Author (current: {book.author}): ").strip()
            qty_input = input(f"New Available Quantity (current: {book.quantity}): ").strip()
            new_qty = None
            if qty_input != "":
                try:
                    new_qty = int(qty_input)
                    if new_qty < 0:
                        print("Quantity cannot be negative.")
                        continue
                except ValueError:
                    print("Invalid quantity.")
                    continue
            library.update_book_info(bid,
                                     new_title if new_title else None,
                                     new_author if new_author else None,
                                     new_qty)

        elif choice == '4':
            library.list_books()

        elif choice == '5':
            library.list_all_borrowed()

        elif choice == '6':
            library.list_users()

        elif choice == '7':
            library.stats()

        elif choice == '8':
            print("Admin logged out.")
            break
        else:
            print("Invalid choice. Try again.")


def user_menu(library: Library, user: User):
    while True:
        print(f"\n--- User Menu ({user.name} | ID: {user.user_id}) ---")
        print("1. View All Books")
        print("2. Search Book by Title")
        print("3. Borrow Book")
        print("4. Return Book")
        print("5. My Borrowed Books")
        print("6. Logout")
        choice = input("Enter choice: ").strip()

        if choice == '1':
            library.list_books()

        elif choice == '2':
            q = input("Enter title to search: ").strip()
            results = library.search_book_by_title(q)
            if results:
                for b in results:
                    b.display_book_info()
            else:
                print("No matching books found.")

        elif choice == '3':
            try:
                bid = int(input("Enter Book ID to borrow: ").strip())
            except ValueError:
                print("Invalid Book ID.")
                continue
            library.borrow_book(user.user_id, bid)

        elif choice == '4':
            try:
                bid = int(input("Enter Book ID to return: ").strip())
            except ValueError:
                print("Invalid Book ID.")
                continue
            library.return_book(user.user_id, bid)

        elif choice == '5':
            library.list_borrowed_books_by_user(user.user_id)

        elif choice == '6':
            print("User logged out.")
            break
        else:
            print("Invalid choice. Try again.")


def main_menu():
    library = Library()
    while True:
        print("\n=== Library Management System ===")
        print("1. Admin Login")
        print("2. User Login")
        print("3. Register New User")
        print("4. Search User (by name or ID)")
        print("5. View Library Stats")
        print("6. Exit")
        choice = input("Enter choice: ").strip()

        if choice == '1':
            pwd = input("Enter admin password: ")
            if pwd.strip().lower() == ADMIN_PASSWORD.lower():
                print("Admin authenticated.")
                admin_menu(library)
            else:
                print("Invalid password. Try again.")

        elif choice == '2':
            try:
                uid = int(input("Enter your User ID: ").strip())
            except ValueError:
                print("Invalid User ID.")
                continue
            user = library.find_user_by_id(uid)
            if not user:
                print("User ID not found. Please register first.")
            else:
                user_menu(library, user)

        elif choice == '3':
            name = input("Enter your name: ").strip()
            if not name:
                print("Name cannot be empty.")
                continue
            user = library.register_user(name)
            print(f"Please note your User ID: {user.user_id}")

        elif choice == '4':
            sub = input("Search by (1) ID or (2) Name? Enter 1 or 2: ").strip()
            if sub == '1':
                try:
                    uid = int(input("Enter User ID: ").strip())
                except ValueError:
                    print("Invalid ID.")
                    continue
                user = library.find_user_by_id(uid)
                if user:
                    user.display_user_info()
                    if user.borrowed_books:
                        print("Borrowed books:")
                        for bid in user.borrowed_books:
                            book = library.find_book_by_id(bid)
                            if book:
                                print(f"- {book.title} (ID: {book.book_id})")
                            else:
                                print(f"- Book ID {bid} (missing from catalog)")
                else:
                    print("User not found.")
            elif sub == '2':
                q = input("Enter name or part of name: ").strip()
                results = library.search_user_by_name(q)
                if results:
                    for u in results:
                        u.display_user_info()
                else:
                    print("No matching users found.")
            else:
                print("Invalid option.")

        elif choice == '5':
            library.stats()

        elif choice == '6':
            print("Exiting... All data saved.")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main_menu()





