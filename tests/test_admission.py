import itertools
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'skills/triple-hecate/scripts'))
from admission import enumerate_profile


class Admission(unittest.TestCase):
    def test_partition(self):
        axes = {'goal': ['read', 'verify'], 'evidence': ['none', 'receipt'],
                'effect': ['unknown', 'seen'], 'scope': ['one', 'all']}
        rules = {'no observation': {'evidence': ['none'], 'effect': ['seen']},
                 'overlap': {'goal': ['verify'], 'effect': ['seen'], 'evidence': ['none']}}
        inactive = {'scope': {'goal': ['read']}}
        report = enumerate_profile(axes, rules, inactive)
        expected = set()
        for g, e, f, s in itertools.product(*axes.values()):
            if e == 'none' and f == 'seen':
                continue
            expected.add((g, e, f, s if g == 'verify' else None))
        self.assertEqual(expected, {tuple(row['values'].get(k) for k in axes)
                                    for row in report['leaves']})
        self.assertEqual((report['population'], report['excluded'], report['folded']), (16, 4, 3))
        self.assertEqual(report, enumerate_profile(axes, rules, inactive))
        self.assertNotEqual(report['revision'], enumerate_profile(axes, {}, inactive)['revision'])
        self.assertTrue(any('scope' not in cut['values'] for cut in report['cuts']))

    def test_late_dependency(self):
        axes = {'a': ['yes', 'no'], 'b': ['unknown', 'true']}
        result = enumerate_profile(axes, {'late': {'a': ['yes'], 'b': ['true']}})
        self.assertEqual(len(result['leaves']), 3)
        self.assertEqual(result['excluded'], 1)
        with self.assertRaises(ValueError):
            enumerate_profile(axes, {'typo': {'c': ['unknown']}})
        with self.assertRaises(ValueError):
            enumerate_profile(axes, {'conflict': {'b': ['true']}}, {'b': {'a': ['yes']}})
        with self.assertRaises(ValueError):
            enumerate_profile(axes, {}, {'a': {'b': ['true']}})
        with self.assertRaises(ValueError):
            enumerate_profile({'a': ['yes', 'yes']}, {})
