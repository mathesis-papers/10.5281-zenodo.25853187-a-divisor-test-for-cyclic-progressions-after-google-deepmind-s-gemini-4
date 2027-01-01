"""Direct enumeration for the step, gcd and pair criteria. Python 3."""
from math import gcd

if not __debug__:
    raise RuntimeError("Run without -O so that all comparisons are enabled.")

cases = sets = comparisons = changes = long_tests = half = 0
for N in range(3, 49):
    p = next(i for i in range(2, N+1) if N % i == 0)
    for L in range(3, N+1):
        least = {}
        R = set()
        for d in range(1, N):
            for a in range(N):
                A = frozenset((a + j*d) % N for j in range(L))
                if len(A) == L:
                    least.setdefault(A, d)
                    R.add(gcd(d, L))
        D = {gcd(d, L) for d in least.values()}
        predicted = {d for d in range(1, N) if 2*d < N
                     and N // gcd(d, N) >= (L if N % d == 0 else L+2)}
        divisors = {g for g in range(1, L+1) if L % g == 0}
        assert set(least.values()) == predicted, (N, L)
        assert D == divisors & predicted, (N, L)
        assert R == {g for g in divisors if N // gcd(g, N) >= L}, (N, L)
        assert (D != R) == (L in R - D), (N, L)
        changes += D != R
        k = gcd(N, L)
        m, n = N // k, L // k
        assert R == {g for g in divisors if gcd(g, k) <= m // n}
        if N % L == 0:
            assert D == {g for g in divisors if g <= N // L}
        if (N, L) in [(6, 4), (12, 8), (12, 6), (11, 10), (12, 5), (14, 6), (6, 3)]:
            print(N, L, len(least), sorted(set(least.values())), sorted(D), sorted(R))
        if L == 4 and N in (16, 20):
            assert (frozenset((1, 7, 8, 14)) in least) == (N == 20)
        if (N, L) == (12, 5):
            assert least[frozenset((2, 4, 6, 8, 10))] == 2
        if (N, L) == (6, 3):
            assert least[frozenset((0, 2, 4))] == 2

        # Bit y in missed[x] means that some progression misses both x and y.
        missed = [0] * N
        for A in least:
            outside = ((1 << N) - 1) ^ sum(1 << x for x in A)
            for x in range(N):
                if (outside >> x) & 1:
                    missed[x] |= outside
        found = False
        for x in range(N):
            assert bool((missed[x] >> x) & 1) == (L < N)
            for y in range(x+1, N):
                hits = not ((missed[x] >> y) & 1)
                found |= hits
                assert hits == (gcd(y-x, N) >= N-L and
                                (2*L != N or L % 2 == 1)), (N, L, x, y)
                comparisons += 1
                long_tests += N < 2*L and L < N
                half += N == 2*L
        if L < N:
            assert found == (N-L <= N // p and (2*L != N or L % 2 == 1))
        cases += 1
        sets += len(least)
print("Modulus-length cases:", cases, "Distinct sets:", sets, "D != R:", changes)
print("Pairs:", comparisons, "Half-length:", half, "Strictly long and proper:", long_tests)
