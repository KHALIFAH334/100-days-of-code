import random 

grammar_topics = ["articles(der, die, das)", "Verb conjugation", "sentence structure"]
vocab_categories = ["Numbers", "Food $ Drink", "travel", "family_members"]
practice_methods = ["flashcards", "writing 5 sentences", "listening to a podcast"]
study_database = [grammar_topics, vocab_categories, practice_methods]
study_days = ["Tuesday", "Thursday", "Saturday"]
for day in study_days:
    random_grammar = random.choice(study_database[0])
    random_vocab = random.choice(study_database[1])
    random_practice = random.choice(study_database[2])
    print(f"On {day}:")
    print(f"  - {random_grammar}")
    print(f"  - {random_vocab}")
    print(f"  - {random_practice}")
    print()