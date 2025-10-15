import os
import random
import datetime

# 퀴즈 파일에서 문제 불러오기
def load(filename=r"C:/Users/jeong/Desktop/PBL/아재개그.txt"):
    quizzes = []
    try:
        with open(filename, encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split("|")
                if len(parts) >= 2:
                    question = parts[0].strip()
                    answer = parts[1].strip()
                    explanation = parts[2].strip() if len(parts) > 2 else ""
                    quizzes.append({
                        "question": question,
                        "answer": answer,
                        "explanation": explanation
                    })
    except FileNotFoundError:
        print(f"[오류] 파일을 찾을 수 없습니다: {filename}")
    except PermissionError:
        print(f"[오류] 파일에 접근할 수 없습니다: {filename}")
    return quizzes

# 퀴즈 결과 저장
def save(results, folder_path=r"C:/Users/jeong/Desktop/PBL"):
    os.makedirs(folder_path, exist_ok=True)
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"퀴즈결과_{timestamp}.txt"
    full_path = os.path.join(folder_path, filename)

    with open(full_path, "w", encoding="utf-8") as f:
        for idx, r in enumerate(results, 1):
            f.write(f"{idx}. 문제: {r['question']}\n")
            f.write(f"   입력: {r['user_answer']}\n")
            f.write(f"   정답: {r['answer']}\n")
            f.write(f"   결과: {'정답' if r['is_correct'] else '오답'}\n")
            if r['explanation']:
                f.write(f"   해설: {r['explanation']}\n")
            f.write("\n")

    print(f"\n✅ 결과가 저장되었습니다: {full_path}")

# 퀴즈 실행
def run_quiz():
    all_quizzes = load()
    if len(all_quizzes) < 10:
        print("[오류] 퀴즈가 10개 이상 있어야 합니다.")
        return

    selected = random.sample(all_quizzes, 10)
    results = []

    print("\n🧠 아재개그 퀴즈를 시작합니다!\n")

    for idx, quiz in enumerate(selected, 1):
        print(f"{idx}. {quiz['question']}")
        user_answer = input("당신의 답변: ").strip()
        is_correct = user_answer == quiz['answer']
        print("✅ 정답입니다!" if is_correct else f"❌ 오답입니다. 정답은 '{quiz['answer']}'")
        if quiz['explanation']:
            print(f"💡 해설: {quiz['explanation']}")
        print()

        results.append({
            "question": quiz['question'],
            "user_answer": user_answer,
            "answer": quiz['answer'],
            "explanation": quiz['explanation'],
            "is_correct": is_correct
        })

    score = sum(1 for r in results if r['is_correct'])
    print(f"🎉 퀴즈 종료! 점수: {score}/10")

    save(results)

# 프로그램 시작
if __name__ == "__main__":
    run_quiz()
