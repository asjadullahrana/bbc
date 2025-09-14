
age_input = input("Enter your age: ")


try:
    age = int(age_input)   
    
    if age <=18:
        print("✅ You are eligible to sit in the exam.")
    else:
        print("❌ You are NOT eligible. Minimum age is 18.")

except ValueError:
    print("⚠️ Please enter a valid number (digits only).")
