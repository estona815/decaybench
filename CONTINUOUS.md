# Removing the whole-degree assumption

Run `python3 -B continuous.py` for the full range of candidate times and `python3 -B validate.py` for a second feasibility check. Both use the Python 3.9+ standard library. Open continuous.html for the teaching examples. Generated with OpenAI Codex.

This check varies all three quantities continuously, unlike rate_bounds.py, where temperatures stay on the integer grid. It minimizes the worst spread within minutes 3 through 20, with no charge for waiting. All readings are synthetic.

## Feasibility

In half-degree units let S be the starting temperature, A the air temperature and M the temperature after two minutes. The first two displays imply 157 ≤ S < 163 and 107 ≤ M < 113. Air lies in [20,70]. Fix retention r in [0.65,0.98], q = r², z = rᵗ. Then M = A + (S−A)q. Feasibility first requires 20+137q < 113 and 70+93q > 107.

At a later time the temperature T can be expressed in three ways.

- A + (S−A)z
- A + (M−A)z/q
- S − (S−M)(1−z)/(1−q)

The first two increase with both arguments. The last increases with M but decreases with S. The feasible region in (A,S) is a rectangle clipped by the two parallel lines bounding M. Its linear image is an interval. To minimize T choose the smallest possible A, then the smallest compatible S. If the lower air limit binds, either the lower S or lower M limit binds too. Otherwise the lower M and upper S limits bind. Reversing these choices maximizes T. Thus the lower envelope is the maximum of the three lower bounds above, the upper envelope the minimum of their upper bounds.

For display v, require all lower bounds below 2v+3 and all upper bounds above 2v−3. The latter comparison is strict because each upper bound uses at least one excluded upper endpoint. Each test is monotone in r. In particular (1−rᵗ)/(1−r²) increases for t>2, as the secant slope of x^(t/2) between r² and 1.

## Numerical checks

Intersect the monotone tests using rational bisection on billionths of retention. The extreme feasible probes bound each endpoint to within one step. Any ambiguous adjacent bracket with no interior probe triggers an assertion. The spread error is below 0.0000002 percentage points. The script checks all permitted displays 7–98 and separates the winning minute from every earlier one by more than that error.

validate.py independently writes T = A + D x with D = S−A and x in {1,r²,rᵗ,0}. It intersects pairwise bounds on D from all four intervals, then reconstructs A. It checks both inside probes and their immediate outside neighbors for every nonempty result. For empty results it only samples eight rates as a cross-check. The exclusion argument uses the monotone tests.

Each interactive example moves the two probes inward by 0.0001 retention before rounding temperatures to six decimals. The plotted examples illustrate the bound without claiming that an open endpoint can be attained.
