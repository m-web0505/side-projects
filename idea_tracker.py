# Simple Idea Tracker
# A tiny personal tool to collect and list project ideas

ideas = [
    "Personal automation tools",
    "Simple AI-assisted scripts",
    "Small web utilities",
    "Experiment notes"
]

def show_ideas():
    print("=== My Project Ideas ===")
    for i, idea in enumerate(ideas, 1):
        print(f"{i}. {idea}")
    print("========================")

if __name__ == "__main__":
    show_ideas()