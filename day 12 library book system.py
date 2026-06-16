class Books:
    TotalBooks = 0

    def __init__(self, title, author, year, available=True):
        self.title = title
        self.author = author
        self.year = year
        self.available = available
        Books.TotalBooks += 1
    
    def borrow(self):
        if self.available:
            self.available = False
            return f"{self.title}' by {self.author} has been borrowed."
        else:
            return f"Sorry, '{self.title}' is currently unavailable."
    
    def return_book(self):
        if not self.available:
            self.available = True
            return f"{self.title}' by {self.author} has been returned. Thank you!"
        else:
            return f"'{self.title}' was not borrowed."  
    
    def __str__(self):
        status = "Available" if self.available else "Unavailable"
        return f"'{self.title}' by {self.author} ({self.year}) - {status}"
    
b1 = Books("To Kill a Mockingbird", "Harper Lee", 1960)
b2 = Books("1984", "George Orwell", 1949)
b3 = Books("The Great Gatsby", "F. Scott Fitzgerald", 1925)

print(f"Total Books in Library: {Books.TotalBooks}\n")
print(b1)
print(b2)
print(b3)

print(b1.borrow())
print(b1.borrow())
print(b1.return_book())
print(b1.borrow())
print()
print(b1)