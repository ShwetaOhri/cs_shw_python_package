def student_info():
    student = {
        "name": "Riya",
        "age": 12,
        "class": "6A"
    }

    print("Name:", student["name"])
    print("Age:", student["age"])
    print("Class:", student["class"])

    # Add a new key
    student["grade"] = "A"
    print("Updated Dictionary:", student)

# Call the function
student_info()
