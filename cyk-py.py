#!/usr/bin/env python3
"""CYK parser for context-free grammars in Chomsky Normal Form."""
import sys

def cyk(grammar, start, tokens):
    """grammar: dict mapping non-terminal -> list of (A,B) or (terminal,)"""
    n = len(tokens)
    if n == 0: return False
    table = [[set() for _ in range(n)] for _ in range(n)]
    # Fill diagonal (length 1)
    for i, t in enumerate(tokens):
        for nt, prods in grammar.items():
            for p in prods:
                if len(p) == 1 and p[0] == t:
                    table[i][i].add(nt)
    # Fill upper triangle
    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            for k in range(i, j):
                for nt, prods in grammar.items():
                    for p in prods:
                        if len(p) == 2 and p[0] in table[i][k] and p[1] in table[k+1][j]:
                            table[i][j].add(nt)
    return start in table[0][n-1]

def main():
    # Grammar: S -> AB | BC, A -> BA | a, B -> CC | b, C -> AB | a
    grammar = {
        'S': [('A', 'B'), ('B', 'C')],
        'A': [('B', 'A'), ('a',)],
        'B': [('C', 'C'), ('b',)],
        'C': [('A', 'B'), ('a',)],
    }
    if len(sys.argv) > 1 and sys.argv[1] == "--test":
        assert cyk(grammar, 'S', list("baaba"))
        assert cyk(grammar, 'S', list("ab"))
        assert not cyk(grammar, 'S', list("bb"))
        # Simple grammar: S -> AB, A -> a, B -> b
        g2 = {'S': [('A', 'B')], 'A': [('a',)], 'B': [('b',)]}
        assert cyk(g2, 'S', ['a', 'b'])
        assert not cyk(g2, 'S', ['b', 'a'])
        print("All tests passed!")
    else:
        w = list(sys.argv[1]) if len(sys.argv) > 1 else list("baaba")
        print(f"Parse '{''.join(w)}': {cyk(grammar, 'S', w)}")

if __name__ == "__main__":
    main()
