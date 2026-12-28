"""Week 1 Practice: Variables, Data Types, and Input/Output.

Domain 1 - Challenge 32: Google Cloud AI Hackathon (Evonence)
"""


def demo_variables_and_types():
    student_name = "Bhakeyalakshmi D"
    year_of_study = 2
    cgpa_sample = 8.5
    is_registered = True

    print("=== Variables and Data Types ===")
    print(f"student_name  = {student_name!r} -> type: {type(student_name).__name__}")
    print(f"year_of_study = {year_of_study!r} -> type: {type(year_of_study).__name__}")
    print(f"cgpa_sample   = {cgpa_sample!r} -> type: {type(cgpa_sample).__name__}")
    print(f"is_registered = {is_registered!r} -> type: {type(is_registered).__name__}")


def demo_string_vs_number_conversion():
    print("\n=== String Repetition vs Integer Multiplication ===")
    raw_value = "10"
    print(f'"10" * 2     = {raw_value * 2!r} (type: {type(raw_value * 2).__name__})')
    converted_value = int(raw_value)
    print(f'int("10") * 2 = {converted_value * 2!r} (type: {type(converted_value * 2).__name__})')


def demo_formatted_input_output():
    print("\n=== Input/Output Conversion Example ===")
    # Using a default simulated input so the script runs cleanly non-interactively
    sample_user_input = "20"
    age = int(sample_user_input)
    print(f"Raw input value : {sample_user_input!r} (type: {type(sample_user_input).__name__})")
    print(f"Converted age   : {age} (type: {type(age).__name__})")
    print(f"Age next year   : {age + 1}")


if __name__ == "__main__":
    demo_variables_and_types()
    demo_string_vs_number_conversion()
    demo_formatted_input_output()
