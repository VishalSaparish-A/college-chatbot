import difflib
import json
import os
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "data", "college_data.json")

CONFIDENCE_THRESHOLD = 0.30

# Very common words that carry no meaning for matching
STOP_WORDS = {
    "a", "an", "the", "is", "are", "am", "was", "do", "does", "did", "you",
    "your", "i", "me", "my", "we", "us", "our", "it", "its", "of", "to", "for",
    "in", "on", "at", "by", "with", "about", "what", "which", "who",
    "can", "will", "there", "any", "have", "has", "be", "this", "that", "and",
    "or", "if", "from", "u", "please", "tell", "give", "show", "want", "know",
}


def clean_text(text):
    """Lowercase, remove punctuation, drop stop words, convert plural to singular."""
    text = re.sub(r"[^a-z0-9 ]", " ", text.lower())
    words = []
    for word in text.split():
        if word in STOP_WORDS or len(word) < 2:
            continue
        if word.endswith("ies") and len(word) > 4:
            word = word[:-3] + "y"          # facilities -> facility
        elif word.endswith("s") and not word.endswith("ss") and len(word) > 3:
            word = word[:-1]                # fees -> fee
        words.append(word)
    return " ".join(words)


class CollegeBot:
    def __init__(self, data_path=DATA_PATH):
        with open(data_path, encoding="utf-8") as f:
            data = json.load(f)

        self.college = data["college"]
        self.suggestions = data["suggested_questions"]
        self.intents = data["intents"]

        self.phrases = []
        self.phrase_to_intent = []
        for index, intent in enumerate(self.intents):
            for pattern in intent["patterns"]:
                self.phrases.append(pattern)
                self.phrase_to_intent.append(index)

        self.clean_phrases = [clean_text(p) for p in self.phrases]
        self.vectorizer = TfidfVectorizer(ngram_range=(1, 2))
        self.matrix = self.vectorizer.fit_transform(self.clean_phrases)

        # All words the bot knows (used for spelling correction and coverage check)
        self.vocab = set()
        for phrase in self.clean_phrases:
            self.vocab.update(phrase.split())

    def prepare(self, text):
        """Clean the text, then fix spelling mistakes using the known words."""
        words = []
        for word in clean_text(text).split():
            if word not in self.vocab:
                close = difflib.get_close_matches(word, self.vocab, n=1, cutoff=0.8)
                if close:
                    word = close[0]          # hostl -> hostel
            words.append(word)
        return words

    def fallback_message(self):
        c = self.college
        return (
            "Sorry, I don't have the answer to that question. 🙏\n"
            "Please contact our admission office:\n"
            f"📞 {c['admission_phone']}\n"
            f"✉️ {c['admission_email']}\n"
            f"🕒 {c['admission_hours']}"
        )

    def get_answer(self, user_text, debug=False):
        user_text = user_text.strip()
        if not user_text:
            return "Please type your question."
        words = self.prepare(user_text)
        if not words:
            return self.fallback_message()
        user_vector = self.vectorizer.transform([" ".join(words)])
        scores = cosine_similarity(user_vector, self.matrix)[0]
        best_index = scores.argmax()

        # Coverage check: what fraction of the student's words does the bot know?
        # If most words are unknown (e.g. "passport"), the match is unreliable,
        # so the score is reduced. Squaring makes this penalty stronger.
        known = sum(1 for w in words if w in self.vocab)
        coverage = known / len(words)
        best_score = scores[best_index] * (coverage ** 2)
        tag = self.intents[self.phrase_to_intent[best_index]]["tag"]
        if debug:
            return round(float(best_score), 2), tag, self.phrases[best_index]
        if best_score < CONFIDENCE_THRESHOLD:
            return self.fallback_message()
        return self.intents[self.phrase_to_intent[best_index]]["answer"]
