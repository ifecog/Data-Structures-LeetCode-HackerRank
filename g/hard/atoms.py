"""Given a string formula representing a chemical formula, return the count of each atom.

The atomic element always starts with an uppercase character, then zero or more lowercase letters, representing the name.

One or more digits representing that element's count may follow if the count is greater than 1. If the count is 1, no digits will follow.

For example, "H2O" and "H2O2" are possible, but "H1O2" is impossible.
Two formulas are concatenated together to produce another formula.

For example, "H2O2He3Mg4" is also a formula.
A formula placed in parentheses, and a count (optionally added) is also a formula.

For example, "(H2O2)" and "(H2O2)3" are formulas.
Return the count of all elements as a string in the following form: the first name (in sorted order), followed by its count (if that count is more than 1), followed by the second name (in sorted order), followed by its count (if that count is more than 1), and so on.

The test cases are generated so that all the values in the output fit in a 32-bit integer.

"""
from collections import defaultdict


def countOfAtoms(formula: str) -> str:
    n = len(formula)

    def parse(i):
        counts = defaultdict(int) # atom -> count

        while i < n and formula[i] != ")":

            # Start of a group
            if formula[i] == "(":
                group, i = parse(i + 1)

                # Skip ')'
                i += 1

                # Read multiplier after ')'
                start = i
                while i < n and formula[i].isdigit():
                    i += 1

                multiplier = int(formula[start:i]) if start < i else 1

                # Add multiplied group to current counts
                for atom, count in group.items():
                    counts[atom] += count * multiplier

            else:
                # Parse atom name
                start = i
                i += 1

                while i < n and formula[i].islower():
                    i += 1

                atom = formula[start:i]

                # Parse optional count
                start = i
                while i < n and formula[i].isdigit():
                    i += 1

                count = int(formula[start:i]) if start < i else 1

                counts[atom] += count

        return counts, i

    counts, _ = parse(0)

    result = []

    for atom in sorted(counts):
        result.append(atom)

        if counts[atom] > 1:
            result.append(str(counts[atom]))

    return "".join(result)


formula = "Mg(OH)2"
print(countOfAtoms(formula))