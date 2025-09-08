# Design it own class: Assessment Task 1 for oop

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        
# Creating base method
    def read (self):
        return f"Reading {self.title} by {self.author}"
    
# Applying Polymorshism & Inheritance (Subclasses)

class EBook (Book):
    def read (self):
        return f"Reading {self.title} using e-reader by {self.author}."
    
    
class AudioBook (Book):
    def read (self):
        return f"Listening to {self.title} narrated by {self.author}." 
    
    
class HardBook (Book):
    def read (self):
        return f"Reading and opening pages of {self.title} by {self.author}."             


class VideoBook (Book):
    def read (self):
        return f"Watching from {self.title} by {self.author}." 
    
    
# Creating Objects

ebook1 = EBook("The Great Gatsby", "F. Scott Fitzgerald") 
audio1 = AudioBook("To Kill a Mockingbird", "Harper Lee")
hard1 = HardBook("Things Fall Apart", "Chinua Achebe")
video1 = VideoBook("The Hobbit", "J.R.R. Tolkien") 

# Printing the results & creating a list
Library = [ebook1, audio1, hard1, video1]
for book in Library:
    print(book.read())             