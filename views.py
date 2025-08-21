from django.shortcuts import render
from datetime import date

# quotes list - நீங்கள் விரும்பியதை சேர்க்கலாம்
QUOTES = [
    "Believe in yourself and all that you are.",
    "Push yourself, because no one else will do it for you.",
    "Dream it. Wish it. Do it.",
    "Great things never come from comfort zones.",
    "Success usually comes to those who are too busy to be looking for it."
]

def home(request):
    # daily deterministic index:
    today_ordinal = date.today().toordinal()           # increases by 1 each day
    idx = today_ordinal % len(QUOTES)                  # ensures 0 <= idx < len
    quote = QUOTES[idx]
    return render(request, "quotes/home.html", {"quote": quote})

def about(request):
    return render(request, "quotes/about.html")

def contact(request):
    return render(request, "quotes/contact.html")

