
## 🏆 Exercise 4: Interactive Quiz Master
 **Time: 35 minutes**

### 📂 Setup
Create folder `exercise_4/` with file `quiz_master.py`

### 🎯 Challenge
Create a quiz system with multiple categories and difficulty tracking.

### 📋 Requirements
1. Store questions in nested dictionary:
   ```python
   {
     "category": {
       "easy": [{"question": "Q?", "options": ["A","B","C","D"], "answer": 0}],
       "hard": [...]
     }
   }
   ```
2. Features needed:
   - Choose category and difficulty
   - Track score and time per question
   - Show progress bar during quiz
   - Detailed results with correct answers for wrong questions
   - Save high scores to continue between runs
3. Include at least 3 categories with 5 questions each (easy/hard)
