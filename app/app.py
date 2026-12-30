"""IAIL Engineers - minimal command-line app skeleton.

Every IAIL app follows the same 5 steps:

    Input -> Checks -> Model -> Rules -> Response

This skeleton uses the "Plant Pal" example (does a plant need water?).
Search for "TODO" to adapt it to your own project. In Term 1, predict()
is a placeholder rule. In Term 2, replace it with your trained model
(for example, load it with joblib and call model.predict_proba).

Run it:   python app/app.py
Test it:  python tests/test_app.py

(c) 2026 International AI Innovators League. Operated by Aziel LLC.
"""

# ---------------------------------------------------------------
# Settings. TODO: change these for your project.
# ---------------------------------------------------------------
APP_NAME = "Plant Pal - does my plant need water?"

# Each input: (name, question, lowest allowed, highest allowed)
INPUTS = [
    ("dryness", "How dry is the soil? (1 = wet, 5 = very dry): ", 1, 5),
    ("days_since_water", "Days since last watering? (0 to 14): ", 0, 14),
]

# Below this confidence the app says "not sure" instead of guessing.
CONFIDENCE_THRESHOLD = 0.6

# Step 5: the exact message for every outcome, including errors.
RESPONSES = {
    "yes": "Yes - give your plant some water today.",
    "no": "No - your plant is fine. Check again tomorrow.",
    "not_sure": "Not sure - check the soil with your finger before watering.",
    "error": "Sorry, something went wrong. Please try again.",
}


# ---------------------------------------------------------------
# Step 2: Checks
# ---------------------------------------------------------------
def check_number(text, lowest, highest):
    """Return (value, None) if text is a whole number in range,
    otherwise (None, message explaining the problem)."""
    try:
        value = int(text.strip())
    except ValueError:
        return None, "Please type a whole number, like 3."
    if value < lowest or value > highest:
        return None, f"Please choose a number from {lowest} to {highest}."
    return value, None


# ---------------------------------------------------------------
# Step 1: Input (asks again until the check passes)
# ---------------------------------------------------------------
def ask_number(question, lowest, highest, ask=input):
    while True:
        value, problem = check_number(ask(question), lowest, highest)
        if problem is None:
            return value
        print("  " + problem)


# ---------------------------------------------------------------
# Step 3: Model
# ---------------------------------------------------------------
def predict(features):
    """Return (label, confidence) for a dict of checked inputs.

    TODO (Term 2): replace this placeholder rule with your trained model.
    """
    dryness = features["dryness"]
    days = features["days_since_water"]
    if dryness >= 4 and days >= 3:
        return "yes", 0.9
    if dryness <= 2 and days <= 2:
        return "no", 0.9
    return ("yes", 0.5) if days >= 4 else ("no", 0.5)


# ---------------------------------------------------------------
# Step 4: Rules around the model
# ---------------------------------------------------------------
def apply_rules(features, label, confidence):
    """Safety limits and "not sure" applied after the model."""
    # Safety limit: never tell someone to wait more than a week.
    if features["days_since_water"] >= 7:
        return "yes"
    if label not in ("yes", "no"):
        return "error"
    if confidence < CONFIDENCE_THRESHOLD:
        return "not_sure"
    return label


# ---------------------------------------------------------------
# Step 5: Response
# ---------------------------------------------------------------
def respond(outcome):
    return RESPONSES.get(outcome, RESPONSES["error"])


def run_once(features):
    """Model -> Rules -> Response for inputs that already passed the checks."""
    label, confidence = predict(features)
    return respond(apply_rules(features, label, confidence))


def main(ask=input):
    print(APP_NAME)
    features = {}
    for name, question, lowest, highest in INPUTS:
        features[name] = ask_number(question, lowest, highest, ask)
    print(run_once(features))


if __name__ == "__main__":
    main()
