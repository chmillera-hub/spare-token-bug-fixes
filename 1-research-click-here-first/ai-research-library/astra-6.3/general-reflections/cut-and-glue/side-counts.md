# 161 unique side-count patterns

[How to predict and count the codes](counting-codes.md) · [All 130 original layouts](README.md) · [The experiment](../a-triangle-130-ways.md)

[What can the pieces tell us about the cuts?](what-the-pieces-reveal.md) · [Check each code](junctions.txt)

**Four straight cuts give 144 codes.** Of those, 25 appeared with fewer cuts. That leaves **119 new codes** to add to the original 42.

Each digit counts the sides of one piece. Sort the digits from smallest to largest. **3333** means four triangles. **3345** means two triangles, a quadrilateral and a pentagon.

Each code gets one drawing. All cuts run through the entire original triangle and the pieces stay put. Cuts can cross, meet at the same point, share an endpoint or go through a corner.

**White digits on dark teal** mark the 119 codes that first appear at four cuts. Plain dark digits are the original 42. A repeated code keeps its earlier drawing.

Green pieces have three sides, blue four, gold five, pink six and lavender seven.

[2 pieces](#2-pieces) · [3 pieces](#3-pieces) · [4 pieces](#4-pieces) · [5 pieces](#5-pieces) · [6 pieces](#6-pieces) · [7 pieces](#7-pieces) · [8 pieces](#8-pieces) · [9 pieces](#9-pieces) · [10 pieces](#10-pieces) · [11 pieces](#11-pieces)

## 2 pieces

![2 unique codes for 2 pieces, 0 new. In reading order, 33, 34.](sides-2.svg)

## 3 pieces

![4 unique codes for 3 pieces, 0 new. In reading order, 333, 334, 335, 344.](sides-3.svg)

## 4 pieces

![7 unique codes for 4 pieces, 0 new. In reading order, 3333, 3334, 3335, 3336, 3344, 3345, 3444.](sides-4.svg)

## 5 pieces

The first two new codes are **33336** and **34444**. Both use four cuts without an interior crossing.

![11 unique codes for 5 pieces, 2 new. In reading order, 33333, 33334, 33335, 33336, 33344, 33345, 33346, 33355, 33444, 33445, 34444.](sides-5.svg)

## 6 pieces

Look for **333347**. Four cuts can leave a seven-sided piece.

![17 unique codes for 6 pieces, 8 new. In reading order, 333333, 333334, 333335, 333336, 333344, 333345, 333346, 333347, 333355, 333356, 333444, 333445, 333446, 333455, 334444, 334445, 344444.](sides-6.svg)

## 7 pieces

![21 unique codes for 7 pieces, 10 new. In reading order, 3333333, 3333334, 3333335, 3333344, 3333345, 3333346, 3333355, 3333444, 3333445, 3333446, 3333447, 3333455, 3333456, 3333555, 3334444, 3334445, 3334446, 3334455, 3344444, 3344445, 3444444.](sides-7.svg)

## 8 pieces

Everything from here down is new. Three cuts can make at most seven pieces.

![25 unique codes for 8 pieces, 25 new. In reading order, 33333333, 33333334, 33333344, 33333345, 33333444, 33333445, 33333446, 33333455, 33333456, 33333555, 33333556, 33334444, 33334445, 33334446, 33334447, 33334455, 33334456, 33334555, 33344444, 33344445, 33344446, 33344455, 33444444, 33444445, 34444444.](sides-8.svg)

## 9 pieces

![27 unique codes for 9 pieces, 27 new. In reading order, 333333344, 333333345, 333333355, 333333444, 333333445, 333333446, 333333455, 333333555, 333334444, 333334445, 333334446, 333334455, 333334456, 333334555, 333344444, 333344445, 333344446, 333344455, 333344456, 333344555, 333444444, 333444445, 333444446, 333444455, 334444444, 334444445, 344444444.](sides-9.svg)

## 10 pieces

![30 unique codes for 10 pieces, 30 new. In reading order, 3333334444, 3333334445, 3333334446, 3333334455, 3333334456, 3333334555, 3333334556, 3333335555, 3333335556, 3333344444, 3333344445, 3333344446, 3333344455, 3333344456, 3333344555, 3333344556, 3333345555, 3333444444, 3333444445, 3333444446, 3333444455, 3333444456, 3333444555, 3334444444, 3334444445, 3334444446, 3334444455, 3344444444, 3344444445, 3444444444.](sides-10.svg)

## 11 pieces

All six pairs of lines cross inside the triangle at six distinct points. Even here, at the maximum number of pieces, there are 17 different codes.

![17 unique codes for 11 pieces, 17 new. In reading order, 33333444445, 33333444446, 33333444455, 33333444456, 33333444555, 33333444556, 33333445555, 33334444445, 33334444446, 33334444447, 33334444455, 33334444456, 33334444555, 33344444445, 33344444446, 33344444455, 33444444445.](sides-11.svg)

## How the 119 new codes break down

| Pieces | Earlier | Four cuts | Repeats | New | Combined |
|---:|---:|---:|---:|---:|---:|
| 2 | 2 | 0 | 0 | 0 | 2 |
| 3 | 4 | 0 | 0 | 0 | 4 |
| 4 | 7 | 0 | 0 | 0 | 7 |
| 5 | 9 | 10 | 8 | 2 | 11 |
| 6 | 9 | 16 | 8 | 8 | 17 |
| 7 | 11 | 19 | 9 | 10 | 21 |
| 8 | 0 | 25 | 0 | 25 | 25 |
| 9 | 0 | 27 | 0 | 27 | 27 |
| 10 | 0 | 30 | 0 | 30 | 30 |
| 11 | 0 | 17 | 0 | 17 | 17 |
| **Total** | **42** | **144** | **25** | **119** | **161** |

[Read the codes as text](four-counts.txt) · [Check the coordinates](four-examples.json) · [See the counting rule and the fifth-cut test](counting-codes.md)

↩ [Original atlas](README.md) · [A Triangle, 130 Ways](../a-triangle-130-ways.md) · [General Reflections](../README.md)
