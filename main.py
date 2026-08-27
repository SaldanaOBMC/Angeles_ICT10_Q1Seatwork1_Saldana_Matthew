from pyscript import document

# String data type
name = "Matthew Lucas V. Saldana"

# Integer data type
age = 15

# Integer data type - contains letters and digits
height2 = 172

# List data type - contains letters and a special character
countries_ = ["Germany", "Canada", "South Korea"]

# Boolean data type
student_type = True

# Dictionary data type
student_info = {
    "color": "Blue",
    "car_brand": "Toyota",
    "shoe_size": 12,
    "best_friend": "Can't choose one sorry"
}

# Set data type
favorite_fruits = {"Mango", "Apple", "Banana", "Grapes", "Watermelon"}

# Tuple data type
days = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")


output = f"""
<p> name = {name} {type(name).__name__}</p>
<p> age = {age} {type(age).__name__}</p>
<p> height2 = {height2} {type(height2).__name__}</p>
<p> countries_ = {countries_} {type(countries_).__name__}</p>
<p> student_type = {student_type} {type(student_type).__name__}</p>
<p> student_info = {student_info} {type(student_info).__name__}</p>
<p> favorite_fruits = {favorite_fruits} {type(favorite_fruits).__name__}</p>
<p> days = {days} {type(days).__name__}</p>

"""

document.querySelector("#output").innerHTML = output