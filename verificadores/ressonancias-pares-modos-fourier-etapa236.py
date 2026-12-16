#!/usr/bin/env python3
"""Etapa 236: classificação exata das ressonâncias de pares de modos."""
import itertools
import unittest

ZERO2 = (0, 0)

def add(a, b):
    return tuple(x+y for x, y in zip(a, b))

def neg(a):
    return tuple(-x for x in a)

def scale(n, a):
    return tuple(n*x for x in a)

def modes_of(p, q):
    return {p, neg(p), q, neg(q)}

def ordered_channels(p, q, g):
    modes = modes_of(p, q)
    target = neg(g)
    return {(r, s) for r in modes for s in modes if add(r, s) == target}

def classify(p, q):
    k = add(p, q)
    modes = modes_of(p, q)
    plus = ordered_channels(p, q, k)
    minus = ordered_channels(p, q, neg(k))
    # Conjugation is a bijection between the two output sectors.
    assert len(plus) == len(minus)
    repeated = sorted((r, s) for r, s in plus if r == s)
    distinct_unordered = {tuple(sorted((r, s))) for r, s in plus if r != s}
    return {
        "modes": modes,
        "channels_g_plus": plus,
        "channels_g_minus": minus,
        "count_per_output": len(plus),
        "repeated_slot_channels": repeated,
        "distinct_unordered_pairs": distinct_unordered,
        "zero_output": k == ZERO2,
    }

def candidate_relations(p, q):
    # Complete list of sums of two signed input modes. Conditions are
    # evaluated as exact vector equalities, so overlaps are handled safely.
    S = modes_of(p, q)
    target = neg(add(p, q))
    labels = {
        "(+p,+p)": (p, p),
        "(-p,-p)": (neg(p), neg(p)),
        "(+q,+q)": (q, q),
        "(-q,-q)": (neg(q), neg(q)),
        "(+p,+q)": (p, q),
        "(+p,-q)": (p, neg(q)),
        "(-p,+q)": (neg(p), q),
        "(-p,-q)": (neg(p), neg(q)),
        "(+p,-p)": (p, neg(p)),
        "(+q,-q)": (q, neg(q)),
    }
    # Keep only pairs whose entries are actual distinct-set modes and whose
    # vector sum closes. Labels can coincide in degenerate configurations.
    hits = {}
    for label, (r, s) in labels.items():
        if r in S and s in S and add(r, s) == target:
            hits[label] = (r, s)
    return hits

class Stage236Tests(unittest.TestCase):
    def test_generic_independent_examples_have_two_channels_per_output(self):
        for p, q in (((2, 0), (0, 1)), ((2, 0), (1, 1))):
            result = classify(p, q)
            self.assertEqual(result["count_per_output"], 2)
            self.assertEqual(len(result["repeated_slot_channels"]), 0)

    def test_q_minus_three_p_adds_exactly_one_diagonal_channel(self):
        p, q = (1, 0), (-3, 0)
        result = classify(p, q)
        self.assertEqual(result["count_per_output"], 3)
        self.assertIn((p, p), result["channels_g_plus"])
        self.assertEqual(len(result["repeated_slot_channels"]), 1)

    def test_p_minus_three_q_is_the_symmetric_resonance(self):
        p, q = (3, 0), (-1, 0)
        result = classify(p, q)
        self.assertEqual(result["count_per_output"], 3)
        self.assertIn((q, q), result["channels_g_plus"])

    def test_coincidence_p_equals_q(self):
        result = classify((1, 0), (1, 0))
        self.assertEqual(result["count_per_output"], 1)
        self.assertEqual(len(result["modes"]), 2)

    def test_zero_output_p_equals_minus_q(self):
        result = classify((1, 0), (-1, 0))
        self.assertTrue(result["zero_output"])
        self.assertEqual(result["count_per_output"], 2)

    def test_candidate_list_is_complete_against_direct_enumeration(self):
        # Exhaustive exact comparison on a finite lattice is a regression
        # test of the candidate decomposition, not a proof over R^2.
        vals = range(-2, 3)
        vectors = list(itertools.product(vals, repeat=2))
        for p in vectors:
            for q in vectors:
                direct = ordered_channels(p, q, add(p, q))
                hits = candidate_relations(p, q)
                # Every direct ordered channel must be represented by one
                # of the candidate unordered types, accounting for reversal.
                represented = set()
                for r, s in hits.values():
                    represented.add((r, s))
                    represented.add((s, r))
                self.assertEqual(direct, direct & represented)

    def test_conjugate_output_counts_match_on_lattice(self):
        vals = range(-1, 2)
        vectors = list(itertools.product(vals, repeat=2))
        for p in vectors:
            for q in vectors:
                result = classify(p, q)
                self.assertEqual(len(result["channels_g_plus"]),
                                 len(result["channels_g_minus"]))

if __name__ == "__main__":
    unittest.main(verbosity=2)
