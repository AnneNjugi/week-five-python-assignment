# Assignment one 
# Question one 
# Creating a class representing my book
class Book:
    # Adding my attributes
    def __init__(self, title, author, pages, genre):
        self.title = title
        self.author = author
        self.pages = pages
        self.genre = genre
        self.is_checked_out = False 
    
    # Question two/three
    # Adding methods
    def checkout(self):
        if not self.is_checked_out:
            self.is_checked_out = True
            return f"'{self.title}' has been checked out."
        else:
            return f"'{self.title}' is already checked out."
    
    def return_book(self):
        if self.is_checked_out:
            self.is_checked_out = False
            return f"'{self.title}' has been returned."
        else:
            return f"'{self.title}' was not checked out."
    
    def __str__(self):
        return f"'{self.title}' by {self.author} ({self.genre}, {self.pages} pages)"

# Question four
# Adding an inheritance layer.
# Child class: EBook (inherits from Book)
class EBook(Book):
    def __init__(self, title, author, pages, genre, file_size_mb):
        super().__init__(title, author, pages, genre)  
        self.file_size_mb = file_size_mb
        self.is_downloaded = False
    
    def download(self):
        if not self.is_downloaded:
            self.is_downloaded = True
            return f"EBook '{self.title}' has been downloaded ({self.file_size_mb}MB)."
        else:
            return f"EBook '{self.title}' is already downloaded."
    
    def __str__(self):
        return f" EBook: '{self.title}' by {self.author} ({self.genre}, {self.pages} pages, {self.file_size_mb}MB)"


# Child Class: AudioBook (inherits from Book)
class AudioBook(Book):
    def __init__(self, title, author, pages, genre, duration_hours, narrator):
        super().__init__(title, author, pages, genre)
        self.duration_hours = duration_hours
        self.narrator = narrator
    
    def play_sample(self):
        return f"Playing a sample of '{self.title}' narrated by {self.narrator}."
    
    def __str__(self):
        return f" AudioBook: '{self.title}' by {self.author} ({self.duration_hours} hrs, Narrated by {self.narrator})"


# Assignment two
# Class
class Vehicle:
    def move(self):
        pass 


# Child Classes
class Car(Vehicle):
    def move(self):
        return "🚗 Driving on the road"


class Plane(Vehicle):
    def move(self):
        return "✈️ Flying in the sky"


class Boat(Vehicle):
    def move(self):
        return "⛵ Sailing on the water"


class Bike(Vehicle):
    def move(self):
        return "🚴 Riding on a path"


