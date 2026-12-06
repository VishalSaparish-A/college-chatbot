from chatbot import CollegeBot, CONFIDENCE_THRESHOLD

bot = CollegeBot()

# A second, separate set of questions, never used to tune the bot.
tests = [
    ("is there hostel facility for boys", "hostel"),
    ("what is the monthly mess charge", "hostel"),
    ("where can i find the college address", "location"),
    ("how to reach the college by bus", "location"),
    ("what degrees can i study", "courses"),
    ("do you have mechanical engineering", "courses"),
    ("minimum percentage required for admission", "eligibility"),
    ("can diploma holders join directly in second year", "eligibility"),
    ("steps to get a seat in your college", "admission_process"),
    ("is there an online form", "admission_process"),
    ("which certificates are needed", "documents"),
    ("do i need community certificate", "documents"),
    ("fee for b.e computer science", "fees"),
    ("can fees be paid in parts", "fees"),
    ("any concession for first graduate", "scholarship"),
    ("do you offer education loan help", "scholarship"),
    ("bus facility from chennai", "transport"),
    ("which companies recruit from your college", "placements"),
    ("what is the highest salary package", "placements"),
    ("do you give internship opportunities", "internship"),
    ("is there a gym or sports ground", "facilities"),
    ("what clubs can i join", "extracurricular"),
    ("how are the teachers", "faculty_academics"),
    ("admission office phone number", "contact"),
    ("hello", "greeting"),
    ("thanks a lot", "thanks"),
    ("hostle availabe", "hostel"),
    ("placment records", "placements"),
    ("scholarshp for sc st", "scholarship"),
    ("what is the weather in chennai", "UNKNOWN"),
    ("how to book a train ticket", "UNKNOWN"),
    ("how to learn python", "UNKNOWN"),
    ("who is the prime minister", "UNKNOWN"),
    ("best restaurants near me", "UNKNOWN"),
    ("what is the fee for mbbs in government college", "UNKNOWN"),
    ("how to apply for a driving licence", "UNKNOWN"),
    ("when is the next cricket world cup", "UNKNOWN"),
    ("how do i become a software engineer", "UNKNOWN"),
]

in_scope = [t for t in tests if t[1] != "UNKNOWN"]
out_scope = [t for t in tests if t[1] == "UNKNOWN"]

correct = wrong_topic = refused = 0
for q, expected in in_scope:
    score, tag, _ = bot.get_answer(q, debug=True)
    if score < CONFIDENCE_THRESHOLD:
        refused += 1
        print(f"REFUSED (should answer): '{q}'  [score {score}]")
    elif tag == expected:
        correct += 1
    else:
        wrong_topic += 1
        print(f"WRONG TOPIC: '{q}' -> {tag}, expected {expected}  [score {score}]")

rejected_ok = wrongly_answered = 0
for q, _ in out_scope:
    score, tag, _ = bot.get_answer(q, debug=True)
    if score < CONFIDENCE_THRESHOLD:
        rejected_ok += 1
    else:
        wrongly_answered += 1
        print(f"WRONGLY ANSWERED (should refuse): '{q}' -> {tag}  [score {score}]")

total_ok = correct + rejected_ok
print("\n=== RESULTS ===")
print(f"In-scope questions : {len(in_scope)}")
print(f"  correct answer   : {correct}")
print(f"  wrong topic      : {wrong_topic}")
print(f"  refused (said 'I don't know') : {refused}")
print(f"Out-of-scope questions: {len(out_scope)}")
print(f"  correctly refused: {rejected_ok}")
print(f"  wrongly answered : {wrongly_answered}")
wrong_answers = wrong_topic + wrongly_answered
print(f"\nConfidently WRONG answers (wrong topic + off-topic answered): {wrong_answers}/{len(tests)} = {wrong_answers/len(tests)*100:.0f}%")
print(f"Overall correct behaviour: {total_ok}/{len(tests)} = {total_ok/len(tests)*100:.0f}%")
print(f"In-scope accuracy        : {correct}/{len(in_scope)} = {correct/len(in_scope)*100:.0f}%")
