import os
import tempfile
import unittest

from library import Book, BorrowLimitExceededException, Library, Staff, Student


class LibraryTest(unittest.TestCase):
    def setUp(self):
        self.library = Library()
        for n in range(6):
            self.library.addBook(Book(f"Book {n}", "Author", f"{n:013d}"))

    def test_duplicate_isbn_is_not_added(self):
        self.library.addBook(Book("Copy", "Author", "0" * 13))
        self.assertEqual(len(self.library.books), 6)

    def test_borrow_limits(self):
        for user, limit in ((Student("Sam", "", ""), 3), (Staff("Ada", "", ""), 5)):
            for book in self.library.books[:limit]:
                self.library.borrowBook(user, book)
            with self.assertRaises(BorrowLimitExceededException):
                self.library.borrowBook(user, self.library.books[limit])
            for book in self.library.books[:limit]:
                self.library.returnBook(user, book)
            self.assertFalse(any(book.is_borrowed for book in self.library.books))

    def test_save_and_load_keep_the_loans(self):
        user = Student("Sam", "", "")
        self.library.addUser(user)
        self.library.borrowBook(user, self.library.books[0])
        path = os.path.join(tempfile.mkdtemp(), "state.pkl")
        self.library.saveState(path)
        other = Library()
        other.loadState(path)
        self.assertIs(other.users[0].borrowed_books[0], other.books[0])


if __name__ == "__main__":
    unittest.main()
