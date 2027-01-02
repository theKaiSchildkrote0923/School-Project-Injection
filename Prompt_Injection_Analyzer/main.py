from core.analyzer import analyze
from reports.terminal_report import print_report

analyze_again = "yes"
while True:
    if analyze_again == "no":
        break
    elif analyze_again == "yes":
        user_input_list = []
        print(
            f"\n====== Rule-based Prompt Injection Analyzer ======\n\n"
            f"Please enter the text to analyze.\n"
            f"Type END on a separate line to finish."
            )
        while True:
            line = input("> ")
            if line.strip() == "END":
                break
            elif line:
                user_input_list.append(line)
        if user_input_list:
            print("\nAnalyzing...\n")
            text = "\n".join(user_input_list)
            result = analyze(text)
            print_report(result)
        print(
            f"\n"
            f"Do you want to analyze again? (Yes/No)"
        )
        analyze_again = input(f"> ").strip().lower()
    else:
        print(f"\nPlease enter Yes or No.")
        analyze_again = input(f"> ").strip().lower()