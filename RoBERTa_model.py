from transformers import pipeline

# Initialize the zero-shot classification pipeline
classifier = pipeline(
    "zero-shot-classification",
    model="roberta-large-mnli"
)

# Define classification labels
labels = ["natural language", "programming code"]


def is_nl_query(prompt: str) -> bool:
    """
    Classify whether a prompt is natural language or programming code.
    
    Args:
        prompt: The text to classify
        
    Returns:
        True if the prompt is natural language, False if it's code/SQL
    """
    result = classifier(prompt, labels)
    score_nl = result["scores"][result["labels"].index("natural language")]
    score_code = result["scores"][result["labels"].index("programming code")]
    
    # Return True if natural language score is higher
    return score_nl > 0.75


# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        ("Show sales report for last quarter", True),
        ("SELECT * FROM users WHERE id = 1", False),
        ("import pandas as pd; df = pd.read_csv('data.csv')", False),
        ("What are the top selling products?", True),
        ("DELETE FROM orders WHERE status='cancelled'", False),
    ]
    
    print("Testing Natural Language vs Code Classification:\n")
    print("-" * 70)
    
    for prompt, expected in test_cases:
        result = is_nl_query(prompt)
        status = "✓" if result == expected else "✗"
        classification = "Natural Language" if result else "Code/SQL"
        
        print(f"{status} {classification:20} | {prompt}")
    
    print("-" * 70)