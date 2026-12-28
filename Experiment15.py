# Experiment 15: Write a Python program to apply the Resolution Principle and Unification to prove a theorem in First Order Logic.

def unify(x, y, substitution):
    if x == y:
        return substitution

    if x.islower() and len(x) == 1:
        substitution[x] = y
        return substitution

    if y.islower() and len(y) == 1:
        substitution[y] = x
        return substitution

    return None


def resolution(clause1, clause2):
    for literal1 in clause1:
        for literal2 in clause2:
            if literal1[0] == "~" + literal2[0] or literal2[0] == "~" + literal1[0]:
                if literal1[1] == literal2[1]:
                    result = [x for x in clause1 if x != literal1]
                    result += [x for x in clause2 if x != literal2]
                    return result

    return None


# Example clauses:
# Human(Socrates)
# ~Human(x) OR Mortal(x)

clause1 = [("Human", "Socrates")]
clause2 = [("~Human", "Socrates"), ("Mortal", "Socrates")]

print("First Order Logic Resolution")

result = resolution(clause1, clause2)

print("Clause 1:", clause1)
print("Clause 2:", clause2)

if result is not None:
    print("Resolved Clause:", result)
    print("Theorem proved: Mortal(Socrates)")
else:
    print("Resolution not possible.")