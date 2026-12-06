from chatbot import CollegeBot, CONFIDENCE_THRESHOLD

bot = CollegeBot()

# Realistic questions written the way students and parents actually type:
# different wording, spelling mistakes, indirect questions, two topics at once.
# "UNKNOWN" = the bot should NOT answer (out of scope).
tests = [
    # --- different wording ---
    ("can i stay inside the campus", "hostel"),
    ("is food provided for outstation students", "hostel"),
    ("my son got 180 cutoff will he get cse", "eligibility"),
    ("i studied biology in 12th can i take engineering", "eligibility"),
    ("what is the total amount i need to pay for 4 years", "fees"),
    ("my parents cannot afford the fees any help", "scholarship"),
    ("is the placement really good here", "placements"),
    ("do students get jobs after final year", "placements"),
    ("how far is the college from tambaram", "location"),
    ("is the college near a metro or railway station", "location"),
    ("what all branches are there", "courses"),
    ("is ai and data science available", "courses"),
    ("how to join the college", "admission_process"),
    ("what should i do to get a seat", "admission_process"),
    ("what papers should my parents bring on counselling day", "documents"),
    ("do i need original marksheet", "documents"),
    ("whom should i call for more details", "contact"),
    ("is there a mail id to send my doubts", "contact"),
    ("is the campus safe for girls", "facilities"),
    ("do you have wifi and good labs", "facilities"),
    ("are there any technical events or fests", "extracurricular"),
    ("can i join nss or play cricket", "extracurricular"),
    ("do students go for industrial visits", "internship"),
    ("how many hours is the class per day", "faculty_academics"),
    ("is the bus coming to my town", "transport"),
    ("is the college autonomous and naac accredited", "about_college"),
    ("good morning sir", "greeting"),
    ("ok thank you bye", "thanks"),
    # --- spelling mistakes ---
    ("hostl fees", "hostel"),
    ("scholorship details", "scholarship"),
    ("plcement details", "placements"),
    ("adress of collage", "location"),
    ("admision procedure", "admission_process"),
    ("eligibilty for btech", "eligibility"),
    # --- Tanglish ---
    ("fees evlo", "fees"),
    ("hostel irukka", "hostel"),
    ("bus facility irukka", "transport"),
    # --- two topics in one message (only one topic can be returned) ---
    ("hostel fee and bus fee", "hostel"),
    ("what is the fee and is there any scholarship", "fees"),
    # --- very short / vague ---
    ("fees", "fees"),
    ("courses", "courses"),
    ("placement", "placements"),
    ("contact", "contact"),
    ("hostel", "hostel"),
    # --- out of scope: bot should say "I don't know" ---
    ("what is the capital of France", "UNKNOWN"),
    ("tell me a joke", "UNKNOWN"),
    ("how to become a doctor", "UNKNOWN"),
    ("what is the cutoff for medical colleges in tamil nadu", "UNKNOWN"),
    ("who is the principal of anna university", "UNKNOWN"),
    ("can i get a job in google", "UNKNOWN"),
    ("what is machine learning", "UNKNOWN"),
    ("is it going to rain today", "UNKNOWN"),
    ("how to apply for passport", "UNKNOWN"),
    ("which is the best college in india", "UNKNOWN"),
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
