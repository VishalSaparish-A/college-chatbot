## College Enquiry Chatbot

A simple chatbot that helps students who have completed 12th standard clear their doubts about a college and its admission process. It answers common questions from students and parents about courses, eligibility, fees, hostel, placements and more.

> The college details are **sample data**. Replace them in `data/college_data.json` with your own college's information.

##  Features

- Chat interface built with HTML, CSS and JavaScript
- Students can type questions in natural language
- Suggested question buttons for students who don't know what to ask
- Spelling correction for common typing mistakes
- Polite fallback with admission office contact when the bot doesn't know the answer
- All college information is stored in one JSON file, so it is easy to update

## 🧠 How It Works

1. The student's question is cleaned (lowercase, punctuation and common words removed) and spelling mistakes are corrected.
2. It is converted into numbers using **TF-IDF**.
3. **Cosine similarity** compares it with the example questions in the dataset.
4. A **word-coverage check** lowers the score when most words in the question are unknown to the bot.
5. If the final score is at least 0.30, the stored answer is shown. Otherwise, the bot says it doesn't know and shows the admission office contact.

## 🛠️ Tech Stack

Python, Flask, scikit-learn (TF-IDF, cosine similarity), HTML, CSS, JavaScript, JSON

## 📁 Project Structure

```
college-chatbot/
├── app.py                    # Flask server
├── chatbot.py                # Text cleaning, spelling correction and matching logic
├── test_bot.py               # Prints match scores for sample questions
├── evaluate_realistic.py     # Realistic test set (54 questions)
├── evaluate_fresh.py         # Second test set (38 questions)
├── requirements.txt          # Libraries needed
├── data/
│   └── college_data.json     # College info, questions and answers
├── templates/
│   └── index.html            # Chat page
└── static/
    ├── style.css             # Design
    └── script.js             # Sends questions and shows replies
```

## 🚀 How to Run

1. Click the green **Code** button, then **Download ZIP**. Extract it and open the folder in VS Code.
2. Open a terminal in the project folder and run:
```bash
python -m venv venv
venv\Scripts\activate          # Windows (Mac/Linux: source venv/bin/activate)
pip install -r requirements.txt
python app.py
```
3. Open `http://127.0.0.1:5000` in your browser.

## 🧪 Testing

Run `python evaluate_realistic.py` and `python evaluate_fresh.py`.

| Metric | Realistic set | Fresh set |
|---|---|---|
| Total questions | 54 | 38 |
| College questions | 44 | 29 |
| Correct college answers | 21 | 20 |
| Wrong topic given | 4 | 2 |
| Refused (said "I don't know" to a college question) | 19 | 7 |
| In-scope accuracy | 48% | 69% |
| Off-topic questions correctly refused | 9/10 | 9/9 |
| Off-topic questions wrongly answered | 1 | 0 |
| **Total wrong answers** | **5 (9%)** | **2 (5%)** |

Before spelling correction and the coverage check, the realistic set had 16 wrong answers out of 54 (30%).
The bot now prefers to refuse and share the admission office contact instead of giving a wrong answer.
Both test sets are small and were written by the author, so they show the bot's behaviour, not real-world accuracy.

## ✏️ Updating College Information

1. Open `data/college_data.json`.
2. Edit the answers, contact details or suggested questions.
3. To help the bot understand a new way of asking, add it to that topic's `patterns` list.
4. Restart the app with `python app.py`.

## ⚠️ Limitations

- It matches words, not meaning (for example, "can I stay on campus?" may not match the hostel topic).
- It refuses many indirect questions that use words it has not seen.
- If a message asks two things at once, only the best-matching topic is answered.

## 🔮 Future Improvements

- More example questions for indirect wording
- Sentence embeddings for meaning-based matching
- Tamil / Tanglish support
- Logging unanswered questions
- Deployment online

## 👤 Author

Vishal Saparish A

