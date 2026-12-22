"""Recover three tests from aggregate counts and sums, without booking records."""
import json
from math import sqrt
from pathlib import Path

from scipy.stats import norm, t

s = json.loads(Path(__file__).with_name("summary.json").read_text())
assert sum(sum(m.values()) for m in s["status"].values()) == s["rows"]
for hotel, numbers in s["status"].items():
    print(hotel, "canceled", f'{numbers["Canceled"]/sum(numbers.values()):.2%}')


def report(name, estimate, se, df, expected):
    dist = t(df) if df else norm
    p = 2 * dist.sf(abs(estimate / se))
    margin = dist.ppf(.975) * se
    print(f"{name}   {estimate:.5f}  95% CI [{estimate-margin:.5f}, {estimate+margin:.5f}]  p={p:.6f}")
    assert abs(p - expected) < 1e-6


def mean_variance(group):
    n, total, squares = group
    return total/n, (squares-total**2/n)/(n-1)/n, n


# Weekend, weekday. Each group contains count, sum and sum of squares.
(a, va, na), (b, vb, nb) = map(mean_variance, s["family"])
assert na + nb == s["rows"]
df = (va+vb)**2 / (va**2/(na-1) + vb**2/(nb-1))
report("Children per booking", a-b, sqrt(va+vb), df, .980189)

# Direct, other channels. Pooled standard error for the test, unpooled for the CI.
(n, i), (m, j) = s["channel"]
assert n+m == s["rows"] and i+j == na
p1, p2, pool = i/n, j/m, (i+j)/(n+m)
se = sqrt(pool*(1-pool)*(1/n+1/m))
p = 2*norm.sf(abs(p1-p2)/se)
half = norm.ppf(.975)*sqrt(p1*(1-p1)/n+p2*(1-p2)/m)
print(f"Weekend share   {p1-p2:.2%}  95% CI [{p1-p2-half:.2%}, {p1-p2+half:.2%}]  p={p:.6f}")
assert abs(p-.825389) < 1e-6

# Positive planned nights x. The daily rate y is stored in hundredths.
v = s["stay"]
n, x, y = v["n"], v["x"], v["y"]
xx = v["xx"] - x*x/n
xy = v["xy"] - x*y/n
yy = v["yy"] - y*y/n
slope = xy / xx
sigma2 = (yy - slope*xy)/(n-2)
report("Daily rate per extra night", slope/100, sqrt(sigma2/xx)/100, n-2, .873699)
print(f"Intercept {(y-slope*x)/n/100:.4f}   R-squared {xy**2/(xx*yy):.7f}")
