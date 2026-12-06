from chatbot import CollegeBot

bot = CollegeBot()

questions = [
    "hi",
    "Where is the college located?",
    "tell me the fee for engineering",
    "can girls stay in hostel",
    "what is the cutoff for cse",
    "what is the capital of France",
]

for q in questions:
    score, topic, matched = bot.get_answer(q, debug=True)
    print(f"{score} | {topic:<18} | matched: {matched:<30} | you asked: {q}")
