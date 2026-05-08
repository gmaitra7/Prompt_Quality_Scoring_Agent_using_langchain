from scorer import evaluate_prompt
from dotenv import load_dotenv

load_dotenv()

def main():

    print("\\n=== Prompt Quality Scoring Agent ===\\n")

    user_prompt = input("Enter your prompt:\\n\\n")

    result = evaluate_prompt(user_prompt)

    print("\\n=== Evaluation Result ===\\n")

    if "error" in result:
        print(result)
        return

    print(f"Final Score: {result['final_score']}/10\\n")

    criteria = [
        ("Clarity", "clarity"),
        ("Specificity", "specificity"),
        ("Context", "context"),
        ("Output Format & Constraints", "output_format_constraints"),
        ("Persona Defined", "persona_defined")
    ]

    for label, key in criteria:
        print(f"{label}:")
        print(f"  Score: {result[key]['score']}/10")
        print(f"  Reason: {result[key]['reason']}\\n")

    print("Summary:")
    print(result["summary"])

    print("\\nSuggestions:")
    for suggestion in result["suggestions"]:
        print(f"- {suggestion}")

if __name__ == "__main__":
    main()