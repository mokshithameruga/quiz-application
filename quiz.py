import json
import random
import time
import os
import sys

QUESTIONS_FILE = os.path.join(os.path.dirname(__file__), "questions.json")
SCORES_FILE = os.path.join(os.path.dirname(__file__), "scores.json")


def load_questions():
    with open(QUESTIONS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def load_scores():
    if not os.path.exists(SCORES_FILE):
        return []
    with open(SCORES_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_score(name, score, total, percentage, duration):
    scores = load_scores()
    scores.append({
        "name": name,
        "score": score,
        "total": total,
        "percentage": round(percentage, 2),
        "duration_seconds": int(duration),
        "date": time.strftime("%Y-%m-%d %H:%M")
    })
    with open(SCORES_FILE, "w", encoding="utf-8") as f:
        json.dump(scores, f, indent=4)


def ask_question(q, qnum, total):
    print(f"\n{'='*50}")
    print(f"Question {qnum}/{total}  [{q['difficulty'].upper()}]  | Category: {q['category']}")
    print(f"\n  {q['question']}")
    print()
    for i, opt in enumerate(q['options'], start=1):
        print(f"   {i}. {opt}")
    print()
    while True:
        ans = input("Your answer (1-4) or 's' to skip: ").strip().lower()
        if ans == 's':
            return None
        try:
            ans = int(ans)
            if 1 <= ans <= len(q['options']):
                return ans
            else:
                print("Please enter a number between 1 and 4.")
        except ValueError:
            print("Invalid input. Enter a number or 's' to skip.")


def show_results(correct, incorrect, skipped, total, duration):
    percentage = (correct / total) * 100 if total > 0 else 0
    print(f"\n{'='*50}")
    print("             QUIZ RESULTS")
    print(f"{'='*50}")
    print(f"  Total Questions : {total}")
    print(f"  Correct         : {correct}")
    print(f"  Incorrect       : {incorrect}")
    print(f"  Skipped         : {skipped}")
    print(f"  Score           : {correct}/{total}")
    print(f"  Percentage      : {percentage:.2f}%")
    print(f"  Time Taken      : {int(duration)} seconds")
    print(f"{'='*50}")

    if percentage == 100:
        print("  🏆 Perfect Score! Outstanding!")
    elif percentage >= 80:
        print("  🌟 Great job! Well done!")
    elif percentage >= 60:
        print("  👍 Good effort! Keep practicing!")
    else:
        print("  📚 Keep studying! You'll do better next time!")

    return percentage


def show_review(answers_record):
    print(f"\n{'='*50}")
    print("              REVIEW")
    print(f"{'='*50}")
    for i, (q, sel, corr) in enumerate(answers_record, start=1):
        print(f"\nQ{i}: {q['question']}")
        for j, opt in enumerate(q['options'], start=1):
            marker = "✓" if j == corr else " "
            print(f"   {marker} {j}. {opt}")
        if sel is None:
            print("   Your answer : Skipped")
        elif sel == corr:
            print(f"   Your answer : {sel}. {q['options'][sel-1]} ✓ Correct")
        else:
            print(f"   Your answer : {sel}. {q['options'][sel-1]} ✗ Wrong")
            print(f"   Correct     : {corr}. {q['options'][corr-1]}")
        if q.get("explanation"):
            print(f"   💡 {q['explanation']}")


def show_leaderboard():
    scores = load_scores()
    if not scores:
        print("\n  No scores yet!")
        return
    scores.sort(key=lambda x: x['percentage'], reverse=True)
    print(f"\n{'='*50}")
    print("           🏆 LEADERBOARD")
    print(f"{'='*50}")
    print(f"  {'Rank':<5} {'Name':<15} {'Score':<10} {'%':<10} {'Date'}")
    print(f"  {'-'*45}")
    for i, s in enumerate(scores[:10], start=1):
        print(f"  {i:<5} {s['name']:<15} {s['score']}/{s['total']:<7} {s['percentage']:<10} {s['date']}")


def main():
    print("=" * 50)
    print("       🧠 QUIZ APPLICATION (CLI)")
    print("=" * 50)

    name = input("\nEnter your name: ").strip()
    if not name:
        name = "Player"

    try:
        questions = load_questions()
    except Exception as e:
        print(f"Error loading questions: {e}")
        sys.exit(1)

    shuffle = input("Randomize questions? (y/n) [y]: ").strip().lower()
    if shuffle == "" or shuffle == "y":
        random.shuffle(questions)

    total = len(questions)
    correct = 0
    incorrect = 0
    skipped = 0
    answers_record = []

    print(f"\nStarting quiz with {total} questions. Good luck {name}! 🎯")
    input("Press Enter to begin...")

    start_time = time.time()

    for idx, q in enumerate(questions, start=1):
        ans = ask_question(q, idx, total)
        corr = q["answer"]
        answers_record.append((q, ans, corr))

        if ans is None:
            skipped += 1
            print("  ⏭️  Skipped.")
        elif ans == corr:
            correct += 1
            print("  ✅ Correct!")
        else:
            incorrect += 1
            print(f"  ❌ Wrong! Correct answer: {corr}. {q['options'][corr-1]}")

    duration = time.time() - start_time
    percentage = show_results(correct, incorrect, skipped, total, duration)
    save_score(name, correct, total, percentage, duration)

    review = input("\nWould you like to review answers? (y/n) [y]: ").strip().lower()
    if review == "" or review == "y":
        show_review(answers_record)

    lb = input("\nView leaderboard? (y/n) [y]: ").strip().lower()
    if lb == "" or lb == "y":
        show_leaderboard()

    print("\n  Thanks for playing! Goodbye 👋")


if __name__ == "__main__":
    main()



    