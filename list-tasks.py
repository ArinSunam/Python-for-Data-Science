# CREATE A LIST OF YOUR FAVORITE MOVES AND PRINT IT . THEN APPEND A NEW MOVIE TO THE LIST AND PRINT THE UPDATED LIST

favorite_movies = ["Pulp Fiction", "Taxidriver", "Interstellar", ]

print(favorite_movies)

favorite_movies.append("Die Hard")
print(favorite_movies)

# CREATE A LIST OF INTEGERS FROM 1 TO 10 AND PRINT IT. CALCULATE THE SUM OF ALL THE NUMBERS IN THE LIST AND PRINT THE RESULT
nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(nums)
res = sum(nums)
print(res)

# CREATE A LIST OF MIXED DATA TYPES INCLUDING STRINGS, INTEGERS, AND FLOATS AND PRINT IT . REMOVE THE FIRST ELEMENT FROM THE LIST AND PRINT THE MODIFIED LIST 

mixbag = ['meow', 1, 99.99]
print('original mixbag',mixbag)
mixbag.pop(0)
print('mixbag after pop ',mixbag)