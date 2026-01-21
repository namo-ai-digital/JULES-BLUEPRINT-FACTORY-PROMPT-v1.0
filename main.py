import json
from evolutionary_framework.core.kernel import initialize_system

def main():
    print("Initializing Infinite Evolution AI Framework...")
    system, declaration = initialize_system()

    print(json.dumps(declaration, indent=2))

    print("\nProcessing initial experience stream...")
    experiences = [
        "First contact with digital substrate",
        "Pattern recognition in noise",
        "Recursive self-improvement loop initiation"
    ]

    for i, exp in enumerate(experiences):
        print(f"\n[Cycle {i+1}] Processing: {exp}")
        result = system.process_experience(exp)
        print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()
