# Experiment 16: Write a Python program to represent knowledge using a Semantic Network (as a graph/dictionary) and infer new facts using Forward Chaining.

knowledge = {
    "Dog": ["Animal"],
    "Cat": ["Animal"],
    "Animal": ["Living Thing"],
    "Living Thing": []
}

facts = ["Dog"]

print("Initial Facts:", facts)

def forward_chaining(facts, knowledge):
    new_facts = True

    while new_facts:
        new_facts = False

        for fact in facts.copy():
            if fact in knowledge:
                for result in knowledge[fact]:
                    if result not in facts:
                        facts.append(result)
                        new_facts = True
                        print("Inferred:", result)

    return facts

result = forward_chaining(facts, knowledge)

print("\nFinal Knowledge:")
print(result)