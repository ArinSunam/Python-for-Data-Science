#CREATE A TUPLE CONTAINING THE NAMES OF THE DAYS OF THE WEEK AND PRINT IT . ACCESS AND PRINT THE NAME OF THE THIRD DAY

days = ('Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday')
print(days)
print(days[2])

# CREATE A TUPLE OF YOUR FAVORITE COLORS AND PRINT IT. CHECK IF A CERTAIN COLOR IS PRESENT IN THE TUPLE AND PRINT IT
favorite_colors = ('blue', 'green', 'red')
print(favorite_colors)
color_to_check = 're'
if color_to_check in favorite_colors:
    print(f"{color_to_check} is preset in the tuple ")
else:
    print(f"{color_to_check} is not present in the tupe")