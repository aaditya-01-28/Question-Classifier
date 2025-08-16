import re

def classify_and_respond(question: str) -> (str, str):
    """
    Classifies a user's question into 'math', 'opinion', or 'factual'
    and returns the classification along with a canned response.

    This function uses simple keyword-based matching.

    Args:
        question: The user's input question as a string.

    Returns:
        A tuple containing the classification (str) and the response (str).
    """
    # Normalize the question to lowercase for easier matching
    lower_question = question.lower()

    # --- Classification Logic ---

    # 1. Check for math questions
    # Looks for numbers and common math operators or keywords.
    math_keywords = ['calculate', 'what is', 'sum', 'plus', 'minus', 'times', 'divided by']
    math_patterns = r'\d'  # Regular expression to find any digit
    if any(keyword in lower_question for keyword in math_keywords) or re.search(math_patterns, lower_question):
        classification = "math"
        # For a real application, you would evaluate the expression here.
        response = "This seems like a math question. I would need a more advanced calculator to solve it."
        return classification, response

    # 2. Check for opinion questions
    # Looks for keywords that typically indicate a request for an opinion.
    opinion_keywords = ['think', 'believe', 'feel', 'opinion', 'best', 'worst', 'should i']
    if any(keyword in lower_question for keyword in opinion_keywords):
        classification = "opinion"
        response = "This sounds like a question that calls for an opinion. My goal is to provide neutral, factual information."
        return classification, response

    # 3. Default to factual
    # If it's not classified as math or opinion, we'll assume it's factual.
    classification = "factual"
    response = "This appears to be a factual question. To answer this, I would typically consult a knowledge base or search engine."
    return classification, response

# --- Main execution block ---
if __name__ == "__main__":
    print("Simple Question Classifier")
    print("Type 'exit' to quit.")

    # Loop indefinitely to allow the user to ask multiple questions
    while True:
        user_input = input("\nPlease ask a question: ")
        if user_input.lower() == 'exit':
            break

        # Get the classification and response
        category, answer = classify_and_respond(user_input)

        # Print the results
        print(f"-> Classification: {category}")
        print(f"-> Response: {answer}")
