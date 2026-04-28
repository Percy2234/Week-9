class Artist : 
    def __init__(self, Name, Number_of_members, Genre, Year_founded) :
        self.Name = Name
        self.Number_of_members= Number_of_members
        self.Genre = Genre
        self.Year_founded = Year_founded
    
    def __str__(self): 
        return f"Artist: {self.Name}, Members: {self.Number_of_members}, Genre: {self.Genre}, Founded: {self.Year_founded}"
    
artist1 = Artist("Stray Kids", 8 , "K-pop",2017)
artist2 = Artist("Twice", 9,"K-pop",2015 )

print(artist1)
print(artist2)