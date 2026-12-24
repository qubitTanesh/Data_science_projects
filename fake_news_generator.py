'''#Fake news generation 
import random

fake_news_templates = [
    "Breaking: {subject} {verb} {object}",
    "Exclusive: {subject} {verb} {object} in shocking development",
    "Investigation reveals: {subject} {verb} {object}",
    "Controversy erupts as {subject} {verb} {object}"
]

subjects = ["President", "Celebrity", "Scientist", "Business Leader"]
verbs = ["announces", "denies", "confirms", "admits"]
objects = ["scandal", "corruption", "innovation", "policy change"]

def generate_fake_news():
    template = random.choice(fake_news_templates)
    subject = random.choice(subjects)
    verb = random.choice(verbs)
    object = random.choice(objects)
    return template.format(subject=subject, verb=verb, object=object)'''
import random as rnd
subjects = ["President", "Celebrity", "Scientist", "Business Leader"]
verbs = ["announces", "denies", "confirms", "admits"]
objects = ["scandal", "corruption", "innovation", "policy change"]
subject = rnd.choice(subjects)
verb = rnd.choice(verbs)
object = rnd.choice(objects)
template = rnd.choice([
    f"Breaking: {subject} {verb} {object}",f"Exclusive: {subject} {verb} {object} in shocking development",f"Investigation reveals: {subject} {verb} {object}",f"Controversy erupts as {subject} {verb} {object}"
    ])
while True:
    print(template)
    user_input = input("Do you want to generate another fake news headline? (yes/no): ")
    if user_input.lower() != "yes":
        break
    subject = rnd.choice(subjects)
    verb = rnd.choice(verbs)
    object = rnd.choice(objects)
    template = rnd.choice([
        f"Breaking: {subject} {verb} {object}",f"Exclusive: {subject} {verb} {object} in shocking development",f"Investigation reveals: {subject} {verb} {object}",f"Controversy erupts as {subject} {verb} {object}"
        ])