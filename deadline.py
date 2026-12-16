"""One extra reading with a deadline. Run python3 -B deadline.py from the extracted ZIP.
Synthetic data. Python standard library. Generated with OpenAI Codex.
"""
from fractions import Fraction as F
from math import sqrt
from pathlib import Path
import json
from validate import table


def room(error):
    # Half-degree units. For a fixed r, minute 2 is monotone in start and air.
    # The infimum uses the largest start and air, the supremum the smallest.
    answers = []
    for v in range(7, 39):
        a, b = max(20, 2*v-2*error-1), min(70, 2*v+2*error+1)
        if a >= b:
            continue
        low = max(F(65, 100)**2, F(107-b, 163-b))
        high = min(F(98, 100)**2, F(113-a, 157-a))
        if low >= high:
            continue
        # Check the projected interval by directly intersecting attainable
        # minute-2 temperatures with [53.5,56.5) at rational squared rates.
        for q in (low-F(1,10**9), low+F(1,10**9), (low+high)/2,
                  high-F(1,10**9), high+F(1,10**9)):
            feasible = (F(65,100)**2 <= q <= F(98,100)**2
                        and a+(157-a)*q < 113 and b+(163-b)*q > 107)
            assert feasible == (low < q < high)
        answers.append([100*(sqrt(high)-sqrt(low)), v])
    return max(answers)


def build():
    readings = [[w, v, t] for t, v, w, *_ in table()]
    air = [room(e) for e in range(4)]
    for i in range(18):
        best = min(readings[:i+1], key=lambda r: (r[0],r[2]))
        assert all(abs(best[0]-width)>2e-7 for width, _ in air)
    return dict(sample=readings, air=air)


if __name__ == '__main__':
    data = build()
    html = Path(__file__).with_name('deadline.html')
    if html.exists():
        assert data == json.loads(html.read_text().split('id="numbers">')[1].split('</script>')[0])
    print(json.dumps(data))
