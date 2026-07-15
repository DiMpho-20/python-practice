class Library:
    def __init__(self):
        self.books = []

    def add_book(self, title, author):
        book = {
            "title": title,
            "author": author
        }
        self.books.append(book)
        print(f'"{title}" added.')

    def remove_book(self, title):
        for book in self.books:
            if book["title"].lower() == title.lower():
                self.books.remove(book)
                print(f'"{title}" removed.')
                return

        print("Book not found.")

    def search_by_title(self, title):
        for book in self.books:
            if book["title"].lower() == title.lower():
                print(book)
                return

        print("Book not found.")

    def search_by_author(self, author):
        found = False

        for book in self.books:
            if book["author"].lower() == author.lower():
                print(book)
                found = True

        if not found:
            print("No books by that author.")

    def display_books(self):
        if len(self.books) == 0:
            print("Library is empty.")
            return

        for book in self.books:
            print(f'{book["title"]} - {book["author"]}')