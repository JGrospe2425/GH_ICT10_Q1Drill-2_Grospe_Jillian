from pyscript import document, display

def generate_message(e):
    name = document.getElementById('name').value
    age = document.getElementById('age').value
    school = document.getElementById('school').value

    profile = f"""
    🎓 Student Profile Info 🎓
    Name: {name}
    Age: {age}
    School: {school}

    Notes:
    \"{name}\", Hello! You are {age} years old and you are currently studying at {school}.
    """

    document.getElementById('output').textContent = profile
