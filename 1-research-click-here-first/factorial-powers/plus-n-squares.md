# A factorial plus a number landing on a perfect square

> **About this page:** An AI chatbot (Claude) ran the searches on this page on 30 November 2026 in a chat with the author of this repository and no other person has rechecked the numbers. The equation x! + 1 = y² is a famous open problem that is easy to look up and the page includes the problem as background for the searches about other values of n. The chatbot did not run a web search to check whether the square-n search results are already published. The program files sit in boring-things/research-program-files/factorial-powers-scripts (plus_n_search.py).

## Background: a factorial plus 1

The equation x! + 1 = y² has three known solutions because every computer search so far finds squares at x = 4 and x = 5 and x = 7 and nowhere else.

4! + 1 = 25 = 5²
5! + 1 = 121 = 11²
7! + 1 = 5041 = 71²

Rewriting the equation as x! = (y − 1)(y + 1) shows why these three work because the factorial has to split into two whole numbers that differ by exactly 2 (24 = 4 × 6 and 120 = 10 × 12 and 5040 = 70 × 72). Nobody has proven whether a fourth solution exists which makes the equation an open problem in number theory that has stood since the 1870s.

The usual way to prove a number is not a square fails here because the usual way looks for a small prime where the number leaves a remainder that no square can leave. The factorial x! is divisible by every prime up to x so x! + 1 leaves remainder 1 after division by each of those primes and a remainder of 1 is always possible for a square.

## When n is not a perfect square the whole question can be settled

For any n that is not a perfect square the equation x! + n = y² has finitely many solutions and a short check finds them all because a proven fact of number theory says that any non-square n leaves a forbidden remainder (a remainder no square can leave) after division by some prime p. Once x reaches p the factorial x! is divisible by p which means x! + n leaves the same forbidden remainder as n from then on and can never be a square.

For example n = 2 is fully settled because a square divided by 3 leaves remainder 0 or 1 but never 2 so x! + 2 leaves remainder 2 for every x of 3 or more and testing x = 0 and 1 and 2 by hand finds the one solution 2! + 2 = 2². The value n = −1 is settled the same way since x! − 1 leaves remainder 2 after division by 3 once x reaches 3 which leaves only 1! − 1 = 0² and 2! − 1 = 1².

The value n = 0 is also settled because for every x of 2 or more a prime between x/2 and x appears exactly once among the factors of x! and a perfect square needs every prime to appear an even number of times.

## When n is a perfect square every case stays open

When n = k² the remainder argument fails for every prime because k² is itself a square and leaves a square remainder everywhere which means every square n is an open problem of the same kind as n = 1. The factoring view still works because x! + k² = y² becomes x! = (y − k)(y + k) so the factorial has to split into two numbers that differ by exactly 2k.

A search of every square n from 1 to 900 with x up to 1499 found these solutions:

n = 1 gives 4! + 1 = 5² and 5! + 1 = 11² and 7! + 1 = 71²
n = 9 gives 6! + 9 = 27²
n = 25 gives 4! + 25 = 7²
n = 49 gives 5! + 49 = 13²
n = 64 gives 6! + 64 = 28²
n = 81 gives 8! + 81 = 201²
n = 121 gives 6! + 121 = 29²
n = 144 gives 7! + 144 = 72²
n = 169 gives 5! + 169 = 17²
n = 225 gives 10! + 225 = 1905²
n = 289 gives 7! + 289 = 73²
n = 324 gives 11! + 324 = 6318²
n = 484 gives 8! + 484 = 202²
n = 576 gives 6! + 576 = 36²
n = 729 gives 9! + 729 = 603²
n = 841 gives 5! + 841 = 31²

- The value n = 1 stands out because n = 1 has three solutions while every other square in the range has at most one.
- The squares n = 4 and 16 and 36 and 100 and 196 and 256 and 361 and 400 and 441 and 529 and 625 and 676 and 784 and 900 had no solution with x up to 1499 but nobody has a proof that those values have no solution anywhere.
- Every solution found has x of 11 or less and nothing turns up from there to x = 1499 which fits the picture that factorials grow so fast that a factorial plus a fixed square almost never lands exactly on another square.

The unproven abc conjecture (a guess about how the prime factors of a sum relate to the prime factors of the parts) would guarantee finitely many solutions for every square n but would still leave room for a solution too large for any computer search to reach.
