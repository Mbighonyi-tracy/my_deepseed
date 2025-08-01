
## 🏆 Exercise 3: Password Security Analyzer
 **Time: 30 minutes**

### 📂 Setup
Create folder `exercise_3/` with file `password_analyzer.py`

### 🎯 Challenge
Analyze password strength and suggest improvements using multiple criteria.

### 📋 Requirements
1. Check passwords against these criteria:
   - Length (minimum 8 characters)
   - Contains uppercase letters
   - Contains lowercase letters
   - Contains numbers
   - Contains special characters (!@#$%^&*)
   - Not a common password (maintain list of 20+ common passwords)
2. Scoring system: Each criterion = 20 points (max 120 points)
3. Strength levels: Weak(0-40), Fair(41-60), Good(61-80), Strong(81-100), Excellent(101-120)
4. Generate specific improvement suggestions

Step 1: Defining common passwords and special characters
- These lists define common passwords and special characters that will be used in the password analysis.

Step 2: Defining the analyze_password function:
- This function analyzes a password and returns a score, strength level, results, and suggestions.
- The score is based on various criteria, such as length, uppercase letters, numbers, special characters, and common passwords.

Step 3: Checking password length:
- This checks if the password meets the length requirement (8+ characters).
- If it does, the score is increased by 20 and a success message is added to the results.
- If it doesn't, a failure message is added to the results and a suggestion is added to use at least 8 characters.

Step 4: Checking for uppercase letters:
- This checks if the password contains any uppercase letters.
- If it does, the score is increased by 20 and a success message is added to the results.
- If it doesn't, a failure message is added to the results and a suggestion is added to add uppercase letters.

Step 5: Checking for lowercase letters, numbers, and special characters:
- These checks are similar to the uppercase letter check, but for lowercase letters, numbers, and special characters.

Step 6: Checking for common passwords:
- This checks if the password is in the list of common passwords.
- If it's not, the score is increased by 20 and a success message is added to the results.
- If it is, a failure message is added to the results and suggestions are added to avoid common password patterns and consider using a passphrase.

Step 7: Determining the strength level:
- This determines the strength level of the password based on the score.
- The strength levels are Weak, Fair, Good, Strong, and Excellent.

Step 8: Returning the results
return score, level, results, suggestions
- This returns the score, strength level, results, and suggestions.

Step 9: Defining the main function:
- This defines the main function that runs the password security analyzer.
- It prompts the user to enter a password, analyzes it, and prints the results and suggestions.









