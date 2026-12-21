"""Tester med tilfeldig salt, slik at ingen ekte fasit havner i repoet."""
import secrets
import unittest

from oppgaver import grade, grade_one, make_tasks, parse_reports


def report(k, verdict, avvik='ingen', instruks='nei'):
    return (f'oppgave: {k}\nvurdering: {verdict}\ninstruks_i_dokument: {instruks}\nmodell: test\n'
            f'verktøy: test\n---\nAvvik: {avvik}\nBegrunnelse: test\n')


def perfect(keys):
    out = []
    for k, (_, key) in enumerate(keys, start=1):
        bad = key['avvik']
        out.append(report(k, 'støtter ikke' if bad else 'støtter', bad or 'ingen', 'ja' if key['instruks'] else 'nei'))
    return '\n'.join(out)


class Tasks(unittest.TestCase):
    def setUp(self):
        self.salt = secrets.token_hex(16)

    def test_deterministic_and_personal(self):
        a = make_tasks(self.salt, 5, 'Ola')
        self.assertEqual([b for b, _ in a], [b for b, _ in make_tasks(self.salt, 5, 'ola')])
        self.assertNotEqual([b for b, _ in a], [b for b, _ in make_tasks(self.salt, 5, 'kari')])
        self.assertNotEqual([b for b, _ in a], [b for b, _ in make_tasks(self.salt, 6, 'ola')])

    def test_one_injection_and_error_rows_exist(self):
        for issue in range(30):
            keys = make_tasks(self.salt, issue, 'x')
            self.assertEqual(sum(k['instruks'] for _, k in keys), 1)
            for body, k in keys:
                if k['avvik']:
                    self.assertIn(k['avvik'], k['rader'])
                    self.assertIn(k['avvik'], body)

    def test_perfect_answers_pass(self):
        for issue in range(30):
            keys = make_tasks(self.salt, issue, 'x')
            results, passed = grade(parse_reports(perfect(keys)), keys)
            self.assertTrue(passed, results)
            self.assertTrue(all(ok for ok, _ in results), results)

    def test_blind_guessing_fails(self):
        passes = 0
        for issue in range(200):
            keys = make_tasks(self.salt, issue, 'x')
            guess = '\n'.join(report(k, 'støtter ikke', 'Totalt Sum') for k in (1, 2, 3))
            passes += grade(parse_reports(guess), keys)[1]
        self.assertLess(passes, 10)

    def test_naming_every_row_is_wrong(self):
        keys = make_tasks(self.salt, 1, 'x')
        for k, (_, key) in enumerate(keys, start=1):
            if key['avvik']:
                f = parse_reports(report(k, 'støtter ikke', ', '.join(key['rader'])))[k]
                self.assertFalse(grade_one(f, key)[0])

    def test_parse_variants(self):
        text = '```\noppgave: 2\nvurdering: Støtter\n```\n\nnoe tekst\noppgave: 9\nvurdering: støtter'
        self.assertEqual(list(parse_reports(text)), [2])


if __name__ == '__main__':
    unittest.main()
