A divisor test for cyclic progressions after Google DeepMind's Gemini 4 refutation of Liber's Conjecture 5.1
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.

Build with Tectonic 0.17.0 using tectonic note.tex, or run pdflatex
note.tex twice. All references are in the source.

Run python3 check.py with assertions enabled. Only the standard library
is needed. The program tries each base and each step from 1 to N-1
in increasing step order for every 3 <= L <= N <= 48. It discards
listings with repeated residues and keeps the first step for each set.
It compares the least steps and their gcds with Theorem 1, and all
representing gcds with Proposition 3. To check Theorem 5 it marks
each pair of points missing from a common progression. A pair meets
all progressions precisely when it remains unmarked. The existence
test for L < N also checks Corollary 6.

Each example gives N, L, the number of sets, the least steps, D and R.
The final lines count parameter choices, sets (per choice), differences
between the two gcd conventions and all unordered pair tests.
Expected standard output (UTF-8 with LF) has SHA-256
2ec8eb928cdd91c218d430563dcaf0483ac243109a7275b2b8501ee897c78e24
