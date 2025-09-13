import json
import rando
class Lesson:
    def __init__(self, id, title, content, difficulty, quiz):
        self.id = id
        self.title = title
        self.content = content
        self.difficulty = difficulty  # 1 (easy) to 5 (hard)
        self.quiz = quiz  # list of questions

class Question:
    def __init__(self, prompt, options, answer):
        self.prompt = prompt
        self.options = options
        self.answer = answer

class Student:
    def __init__(self, name):
        self.name = name
        self.performance = {}  # lesson_id -> score (0-1)
        self.completed_lessons = set()

    def update_performance(self, lesson_id, score):
        self.performance[lesson_id] = score
        self.completed_lessons.add(lesson_id)

    def average_performance(self):
        if not self.performance:
            return 0
        return sum(self.performance.values()) / len(self.performance)

class AdaptiveLMS:
    def __init__(self, lessons):
        self.lessons = lessons  # list of Lesson
        self.students = {}

    def add_student(self, name):
        if name in self.students:
            print(f"Student {name} already exists.")
        else:
            self.students[name] = Student(name)
            print(f"Student {name} added.")

    def get_next_lesson(self, student):
        # Recommend lesson based on average performance
        avg_perf = student.average_performance()
        # Map avg_perf to difficulty: 0-0.2 -> 1, 0.2-0.4 -> 2, ..., 0.8-1 -> 5
        difficulty = min(5, max(1, int(avg_perf * 5) + 1))
        # Find lessons not completed with difficulty close to this
        candidates = [l for l in self.lessons if l.id not in student.completed_lessons and abs(l.difficulty - difficulty) <= 1]
        if not candidates:
            # If no candidates, pick any not completed
            candidates = [l for l in self.lessons if l.id not in student.completed_lessons]
        if not candidates:
            return None
        # Pick random candidate
        return random.choice(candidates)

    def present_lesson(self, student, lesson):
        print(f"\n--- Lesson: {lesson.title} (Difficulty: {lesson.difficulty}) ---")
        print(lesson.content)
        print("\nQuiz:")
        correct = 0
        for q in lesson.quiz:
            print("\n" + q.prompt)
            for i, opt in enumerate(q.options):
                print(f"{i+1}. {opt}")
            while True:
                try:
                    ans = int(input("Your answer (number): "))
                    if 1 <= ans <= len(q.options):
                        break
                    else:
                        print("Invalid option. Try again.")
                except ValueError:
                    print("Please enter a number.")
            if q.options[ans-1].lower() == q.answer.lower():
                print("Correct!")
                correct += 1
            else:
                print(f"Wrong! Correct answer: {q.answer}")
        score = correct / len(lesson.quiz)
        print(f"\nYour score: {correct}/{len(lesson.quiz)} = {score*100:.1f}%")
        student.update_performance(lesson.id, score)

    def run(self):
        print("Welcome to Adaptive Learning Management System!")
        name = input("Enter your name: ").strip()
        if name not in self.students:
            self.add_student(name)
        student = self.students[name]

        while True:
            lesson = self.get_next_lesson(student)
            if lesson is None:
                print("Congratulations! You have completed all lessons.")
                break
            self.present_lesson(student, lesson)
            cont = input("Do you want to continue to next lesson? (y/n): ").strip().lower()
            if cont != 'y':
                print("Goodbye!")
                break

def create_sample_lessons():
    lessons = []

    lessons.append(Lesson(
        id=1,
        title="Basic Math - Addition",
        content="Learn how to add two numbers.",
        difficulty=1,
        quiz=[
            Question("What is 5+7?", ["14", "12", "6"], "12"),
            Question("What is 7 + 11?", ["18", "7", "9"], "18"),
            Question("what is 3+5?",["12","8","10"],"8"),
        ]
    ))

    lessons.append(Lesson(
        id=2,
        title="Basic Math - Subtraction",
        content="Learn how to subtract two numbers.",
        difficulty=1,
        quiz=[
            Question("What is 15 - 2?", ["2", "13", "42"], "13"),
            Question("What is 10 - 7?", ["2", "3", "4"], "3"),
        ]
    ))

    lessons.append(Lesson(
        id=3,
        title="Intermediate Math - Multiplication",
        content="Learn multiplication basics.",
        difficulty=2,
        quiz=[
            Question("What is 4 * 4?", ["16", "12", "9"], "16"),
            Question("What is 6 * 5?", ["12", "30", "14"], "30"),
        ]
    ))

    lessons.append(Lesson(
        id=4,
        title="Advanced Math - Algebra",
        content="Solve for x: 2x + 3 = 7",
        difficulty=5,
        quiz=[
            Question("What is x?", ["1", "2", "3"], "2"),
            Question("Solve: 3x - 4 = 5", ["3", "2", "1"], "3"),
        ]
    ))

    return lessons

if __name__ == "__main__":
    lessons = create_sample_lessons()
    lms = AdaptiveLMS(lessons)
    lms.run()
