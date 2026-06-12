# CREATE A DICIONARY REPRESENTING  THE INFORMATION OF A BOOK WITH KEYS "TITLE", "AUTHOR", AND "YEAR" AND PRINT IT . UPDATE THE YEAR OF THE BOOK AND PRINT THE UPDATED DICTIONARY
 
book = {
    "title": "The monk who sold his ferrari",
    "author": "Robin Sharma",
    "year": 2016
}

print('original book ::', book)

book["year"] = 2017

print('updated book::',book)

# CREATE A DICTIONARY CONTAINING NAMES OF FRUITS AS KEYS AND THEIR CORRESPONDING COLORS AS VALUES AND PRINT IT. ADD A NEW FRUIT COLOR PAIR TO THE DICTIONARY AND PRINT THE UPDATED DICTIONARY 

fruits = {
    "banana" : "yellow",
    "orange": "orange"
}

print("original fuits::", fruits)


fruits["apple"] = "red"
print("updated fruits::", fruits)

# CREATE A DICTIONARY REPRESENTING THE POPULATION OF DIFFERENT CITIES WITH KEYS AS CITY NAMES AND VALUES AS POPULATION NUMBERS AND PRINT IT . REMOVE A CITY FROM THE DICIONARY AND  PRINT THE UPDATED MODIFIED DICTIONARY

cities = {
    "Kathmandu": 1000,
    "Dharan": 200,
    "Pokhara": 600
}

print("original cities::", cities)

cities.pop("Pokhara")

print("updated cities::", cities)