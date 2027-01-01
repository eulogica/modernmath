"""Regression tests for the two circle conventions. Run with Python 3, offline."""
import cmath
from fractions import Fraction
import math
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[3]
A = '42-harmonic-analysis/04-summability-fourier-series'
B = '43-abstract-harmonic-analysis/03-fourier-series-on-compact-abelian-groups'
C = '43-abstract-harmonic-analysis/04-sidon-sets'
GENERAL = 'thm:fejer-uniform-summability'
LOCAL = 'thm:fejer-theorem'
EX = 'ex:fejer-kernel'
DEF = 'def:fejer-kernel'
PROP = 'prop:fejer-kernel'
RIESZ = 'prop:riesz-product'


def page(name, md=False):
    return (ROOT / (('myst/' + name + '.md') if md else
                    ('latex/entries/' + name + '.tex'))).read_text(encoding='utf-8')


def uses(name, label):
    body = page(name).split(r'\label{' + label + '}', 1)[1].split(r'\end{proof}', 1)[0]
    statement, proof = body.split(r'\begin{proof}', 1)
    return tuple({x.strip() for group in re.findall(r'\\uses\{([^}]+)\}', part)
                  for x in group.split(',')} for part in (statement, proof))


def short(s):
    return ''.join(s.split())


def wave(t):
    return cmath.exp(2j * math.pi * t)


def kernel(h, t):
    return abs(sum(wave(j*t) for j in range(h)))**2 / h


class Fejer(unittest.TestCase):
    def test_identifiers(self):
        rows = [s.split() for s in (ROOT / 'latex/tags').read_text().splitlines()
                if s.strip() and not s.startswith('#')]
        published = {DEF: 'Z61R', PROP: 'Z61T', GENERAL: 'Z61U',
                     'thm:fejer-means-almost-everywhere': 'Z61W'}
        for name, labels in [(A, published), (B, ['sec:fejer-kernel-circle', EX, LOCAL, RIESZ])]:
            for key in labels:
                tags = [code for code, label in rows if label == key]
                self.assertEqual(len(tags), 1, key)
                self.assertEqual(sum(code == tags[0] for code, _ in rows), 1)
                if key in published:
                    self.assertEqual(tags[0], published[key])
                slug = key.replace(':', '-')
                self.assertEqual(page(name).count(r'\label{' + key + '}'), 1)
                self.assertEqual(len(re.findall(r'^(?::label: ' + slug + r'|\(' + slug +
                                                r'\)=)\s*$', page(name, True), re.M)), 1)
                other = B if name == A else A
                self.assertNotIn(r'\label{' + key + '}', page(other))
                self.assertNotIn(':label: ' + slug + '\n', page(other, True))

    def test_dependencies(self):
        self.assertTrue({DEF, PROP, 'lem:orthogonality-of-characters-compact'} <= uses(B, EX)[1])
        stmt, proof = uses(B, LOCAL)
        self.assertTrue({EX, 'def:fourier-stieltjes-transform', 'ex:characters-of-tori'} <= stmt)
        self.assertTrue({EX, DEF, PROP, GENERAL, 'def:fourier-series', 'ex:characters-of-tori',
                         'prop:haar-measure-compact-abelian', 'thm:trigonometric-polynomials-dense',
                         'lem:orthogonality-of-characters-compact'} <= proof)
        self.assertIn(EX, uses(B, RIESZ)[1])
        for key in ['lem:quasi-independent-test-polynomial', 'thm:weighted-independent-extraction']:
            self.assertIn(RIESZ, uses(C, key)[1])
        for key in ['cor:coefficients-of-order-one-over-n', 'thm:abel-means-fourier-series']:
            self.assertIn(GENERAL, uses(A, key)[1])
        self.assertIn(PROP, uses(A, GENERAL)[1])
        for key in [EX, LOCAL]:
            self.assertNotIn(key, page(A))
        for key in [DEF, PROP, GENERAL, 'def:fourier-series']:
            self.assertIn(r'\ref{' + key + '}', page(B))
            self.assertIn('{prf:ref}`' + key.replace(':', '-') + '`', page(B, True))

    def test_edition_parity(self):
        tex = page(B).split(r'\label{sec:fejer-kernel-circle}')[1].split(r'\subsection')[0]
        md = page(B, True).split('(sec-fejer-kernel-circle)=')[1].split('(sec-height-independence')[0]
        self.assertEqual([short(x) for x in re.findall(r'\\\[(.*?)\\\]', tex, re.S)],
                         [short(x) for x in re.findall(r'\$\$(.*?)\$\$', md, re.S)])
        for body in [tex, md]:
            for expr in (r'H=N+1', r'x=2\pi s', r'dx/(2\pi)', r'\widehat g(j)=\widehat f(j)',
                         r'K_H(s+\mathbb{Z})=K_N^{(2\pi)}(2\pi s)',
                         r'\sigma_Hf(s+\mathbb{Z})=(\sigma_N^{(2\pi)}g)(2\pi s)',
                         r'\sum_{|j|<H}\Bigl(1-\frac{|j|}H\Bigr)\widehat f(j)e(jt)',
                         r'\int_{\mathbb{T}}f(t-s)K_H(s)\,dm(s)',
                         r'\|\sigma_Hf\|_\infty\le\|f\|_\infty',
                         r'a\le\sigma_Hf\le b', r'\sigma_Hf\to f',
                         r'\le 2\|f-p\|_\infty+\frac1H\sum_{|j|\le n}|j|\,|a_j|',
                         r'\widehat{K_H}(-1)=1-\frac1H'):
                self.assertIn(short(expr), short(body))
        for md in [False, True]:
            for expr in (r'\frac1{N+1}\sum_{n=0}^ND_n', r'1\le p<\infty',
                         r'\|\sigma_Nf\|_p\le\|f\|_p', r'\|\sigma_Nf-f\|_p\to0',
                         r'\frac12\bigl(f(x+)+f(x-)\bigr)'):
                self.assertIn(short(expr), short(page(A, md)))
            self.assertIn('Fejer1904', page(B, md))

    def test_partial_links(self):
        for name, keys in [(A, (DEF, PROP)), (B, (EX,))]:
            y = (ROOT / 'formal/links' / (name.split('/')[0] + '.yaml')).read_text()
            for key in keys:
                block = re.split(r'(?m)^\S', y.split(key + ':\n')[1], maxsplit=1)[0]
                self.assertIn('source: tauceti', block)
                self.assertIn('match: partial', block)
                self.assertIn('TauCeti.', block)
            for key in (GENERAL, LOCAL):
                self.assertNotIn('\n' + key + ':\n', y)

    def test_index_and_coefficients(self):
        for h in (1, 2, 3, 5, 11, 23):
            n = h - 1
            for j in range(-h-1, h+2):
                count = sum(abs(j) <= k for k in range(n+1))
                pairs = sum(a-b == j for a in range(h) for b in range(h))
                self.assertEqual(Fraction(count, n+1), Fraction(pairs, h))
                self.assertEqual(count, max(h-abs(j), 0))
            self.assertEqual(kernel(h, 0), h)
            for t in (0, 1, -1, 0.5, 1/h, -0.07, 0.391):
                x = 2*math.pi*t
                avg = sum(sum(cmath.exp(1j*j*x) for j in range(-k, k+1))
                          for k in range(n+1))/(n+1)
                k = kernel(h, t)
                self.assertLess(abs(avg-k), 1e-10)
                self.assertLessEqual(k, h+1e-10)
                self.assertAlmostEqual(k, kernel(h, -t))
                if t % 1:
                    self.assertAlmostEqual(k, (math.sin(math.pi*h*t)/math.sin(math.pi*t))**2/h)

    def test_convolution_and_estimate(self):
        # The grid is longer than twice the highest frequency in the product.
        for h in (1, 2, 4, 9):
            m = 4*h+9
            weights = [kernel(h, j/m)/m for j in range(m)]
            self.assertAlmostEqual(sum(weights), 1)
            coeff = {j: complex(1, j + 2)/(j*j+1) for j in range(-h-1, h+2)}
            f = [sum(a*wave(j*t/m) for j, a in coeff.items()) for t in range(m)]
            p = [sum(a*wave(j*t/m) for j, a in coeff.items() if abs(j)<h) for t in range(m)]
            bound = 2*max(abs(a-b) for a,b in zip(f,p)) + sum(
                abs(j*a)/h for j,a in coeff.items() if abs(j)<h)
            for t in range(m):
                value = sum(w*f[(t-k)%m] for k,w in enumerate(weights))
                direct = sum(a*max(0,1-abs(j)/h)*wave(j*t/m) for j,a in coeff.items())
                self.assertLess(abs(value-direct), 1e-10)
                self.assertLessEqual(abs(value), max(map(abs,f))+1e-10)
                self.assertLessEqual(abs(value-f[t]), bound+1e-10)
                self.assertLessEqual(min(z.real for z in f)-1e-10, value.real)
                self.assertLessEqual(value.real, max(z.real for z in f)+1e-10)


if __name__ == '__main__':
    unittest.main()
