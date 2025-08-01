import json
import os
import time

# === QUIZ DATA ===
QUIZ_QUESTIONS = {
    "Science": {
        "easy": [
            {"question": "What planet is known as the Red Planet?", "options": ["Earth", "Mars", "Jupiter", "Venus"], "answer": 1},
            {"question": "What gas do plants breathe in?", "options": ["Oxygen", "Carbon Dioxide", "Nitrogen", "Hydrogen"], "answer": 1},
            {"question": "What is H2O?", "options": ["Salt", "Water", "Oxygen", "Hydrogen"], "answer": 1},
            {"question": "How many legs does an insect have?", "options": ["4", "6", "8", "10"], "answer": 1},
            {"question": "What do bees make?", "options": ["Milk", "Honey", "Wax", "Bread"], "answer": 1},
        ],
        "hard": [
            {"question": "What is the atomic number of Carbon?", "options": ["4", "6", "8", "12"], "answer": 1},
            {"question": "What is the speed of light (km/s)?", "options": ["300,000", "150,000", "30,000", "3,000"], "answer": 0},
            {"question": "Who developed the theory of relativity?", "options": ["Newton", "Einstein", "Tesla", "Curie"], "answer": 1},
            {"question": "What is the chemical symbol for gold?", "options": ["Au", "Ag", "Gd", "Go"], "answer": 0},
            {"question": "What is the powerhouse of the cell?", "options": ["Nucleus", "Mitochondria", "Ribosome", "Chloroplast"], "answer": 1},
        ]
    },
    "History": {
        "easy": [
            {"question": "Who was the first President of the USA?", "options": ["Lincoln", "Washington", "Jefferson", "Adams"], "answer": 1},
            {"question": "In which year did World War II end?", "options": ["1945", "1939", "1918", "1963"], "answer": 0},
            {"question": "Who discovered America?", "options": ["Columbus", "Magellan", "Cook", "Vespucci"], "answer": 0},
            {"question": "What wall fell in 1989?", "options": ["Berlin Wall", "Great Wall", "Hadrian's Wall", "Wailing Wall"], "answer": 0},
            {"question": "Who was known as the Maid of Orléans?", "options": ["Cleopatra", "Joan of Arc", "Elizabeth I", "Marie Curie"], "answer": 1},
        ],
        "hard": [
            {"question": "Who wrote the 'Iliad'?", "options": ["Homer", "Virgil", "Sophocles", "Plato"], "answer": 0},
            {"question": "Which empire was ruled by Genghis Khan?", "options": ["Roman", "Mongol", "Ottoman", "Persian"], "answer": 1},
            {"question": "What year did the French Revolution begin?", "options": ["1789", "1776", "1812", "1804"], "answer": 0},
            {"question": "Who was the last Tsar of Russia?", "options": ["Nicholas II", "Peter I", "Ivan IV", "Alexander III"], "answer": 0},
            {"question": "Which treaty ended WWI?", "options": ["Versailles", "Tordesillas", "Paris", "Vienna"], "answer": 0},
        ]
    },
    "Sports": {
        "easy": [
            {"question": "How many players in a soccer team?", "options": ["9", "10", "11", "12"], "answer": 2},
            {"question": "Which sport uses a bat and ball?", "options": ["Tennis", "Football", "Cricket", "Swimming"], "answer": 2},
            {"question": "What color are tennis balls?", "options": ["Red", "Yellow", "Blue", "Green"], "answer": 1},
            {"question": "Which country hosts Wimbledon?", "options": ["USA", "France", "UK", "Australia"], "answer": 2},
            {"question": "How many rings on the Olympic flag?", "options": ["3", "4", "5", "6"], "answer": 2},
        ],
        "hard": [
            {"question": "Who has won the most FIFA World Cups?", "options": ["Germany", "Italy", "Brazil", "Argentina"], "answer": 2},
            {"question": "What is the maximum break in snooker?", "options": ["147", "155", "167", "180"], "answer": 0},
            {"question": "Who holds the men's 100m world record?", "options": ["Bolt", "Powell", "Lewis", "Gatlin"], "answer": 0},
            {"question": "Which country invented table tennis?", "options": ["China", "England", "Japan", "USA"], "answer": 1},
            {"question": "How many minutes in a rugby match?", "options": ["60", "70", "80", "90"], "answer": 2},
        ]
    }
}

HIGH_SCORE_FILE = "quiz_high_scores.json"

def load_high_scores():
    if os.path.exists(HIGH_SCORE_FILE):
        with open(HIGH_SCORE_FILE, "r") as f:
            return json.load(f)
    return {}

def save_high_scores(scores):
    with open(HIGH_SCORE_FILE, "w") as f:
        json.dump(scores, f)

def print_progress(current, total):
    
    percent = int(100 * current / total)
    print(f"[ {percent}% Complete")

def ask_question(q, idx, total):
    print(f"\nQuestion {idx}/{total}: {q['question']}")
    print_progress(idx, total)
    for i, opt in enumerate(q['options']):
        print(f"{chr(65+i)}) {opt}", end="    ")
    print()
    start = time.time()
    while True:
        ans = input("Your answer: ").strip().upper()
        if ans in [chr(65+i) for i in range(len(q['options']))]:
            break
        if ans.lower() == 'exit':
                print("Exiting quiz.")
                return
        print("Invalid option. Try again.")
    elapsed = time.time() - start
    correct = (ord(ans) - 65) == q['answer']
    return correct, elapsed, ans

def main():
    print("=== QUIZ MASTER ===")
    categories = list(QUIZ_QUESTIONS.keys())
    print("Categories:", ", ".join(categories))
    while True:
        cat = input("Choose category: ").strip().title()
        if cat in categories:
            break
        print("Invalid category.")
    while True:
        diff = input("Choose difficulty (easy/hard): ").strip().lower()
        if diff in ["easy", "hard"]:
            break
        print("Invalid difficulty.")
    questions = QUIZ_QUESTIONS[cat][diff]
    score = 0
    correct_count = 0
    times = []
    wrongs = []
    for idx, q in enumerate(questions, 1):
        correct, elapsed, user_ans = ask_question(q, idx, len(questions))
        times.append(elapsed)
        if correct:
            print("\n✅ Correct! (+10 points)")
            score += 20 if diff == "hard" else 10
            correct_count += 1
            if user_ans.lower() == 'exit':
                print("Exiting quiz.")
                return
        else:
            print(f"\n❌ Wrong! Correct answer: {chr(65+q['answer'])}) {q['options'][q['answer']]}")
            wrongs.append({"question": q['question'], "your": user_ans, "correct": chr(65+q['answer'])})
        print(f"Time: {elapsed:.1f} seconds")
    print("\nFINAL SCORE: {}/{} ({} correct)".format(score, len(questions)* (20 if diff=="hard" else 10), correct_count))
    if wrongs:
        print("\nReview:")
        for w in wrongs:
            print(f"- {w['question']}\n  Your answer: {w['your']} | Correct: {w['correct']}")
    avg_time = sum(times)/len(times)
    print(f"Average time per question: {avg_time:.2f} seconds")
    # High score logic
    scores = load_high_scores()
    key = f"{cat}-{diff}"
    prev = scores.get(key, 0)
    if score > prev:
        print(f"New personal best in {cat} ({diff.title()})!")
        scores[key] = score
        save_high_scores(scores)
        if user_ans.lower() == 'exit':
                print("Exiting quiz.")
                return
    else:
        print(f"Personal best: {prev}")
    print("Thanks for playing!")

if __name__ == "__main__":
    main()