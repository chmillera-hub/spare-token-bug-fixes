# Circles and diamonds packed on the number line

> **About this page:** One AI model (Claude) wrote this page on 5 December 2026 after the author of this repository asked whether the pattern of circles that gives every fraction its own circle still holds when the circles are replaced by squares turned into diamonds with one corner touching the number line. The author then asked for the stage by stage lists for both shapes. The lists and checks were made with the program circles_and_diamonds.py in the folder boring-things/research-program-files/circles-diamonds-scripts with the printed results beside it. The circle pattern is a known construction in number theory and the diamond comparison is this chatbot's own work. No other person has reviewed the page.

![Circles land at 1/3 and 1/2 and 2/3 while diamonds land at 1/4 and 1/2 and 3/4](picture.svg)

## The two building rules

- **Circles:** two big circles sit on the number line at 0 and 1 and touch each other. Each new circle is the biggest circle that fits in a gap between two touching circles while still touching the line. The circle at the fraction p/q in lowest terms has a diameter of 1/q².
- **Diamonds:** two big squares stand on one corner at 0 and 1 and touch each other at their side corners. Each new diamond is the biggest diamond that fits in a gap between two touching diamonds while standing on one corner on the line.

## The short answer

The pattern changes. The circles reach every fraction between 0 and 1 in lowest terms exactly once while the diamonds only land on fractions made by repeated halving (1/2 then 1/4 and 3/4 then the eighths) so 1/3 and 2/3 never get a diamond. The diamonds also share whole edges and fill their gaps completely while the circles touch at single points and always leave holes.

## The stage lists

Circles (each new circle lands at the sum of the two neighboring tops over the sum of the two neighboring bottoms):

- Start: 0/1 and 1/1
- Stage 1: 1/2
- Stage 2: 1/3 and 2/3
- Stage 3: 1/4 2/5 3/5 and 3/4
- Stage 4: 1/5 2/7 3/8 3/7 4/7 5/8 5/7 and 4/5
- Stage 5: 1/6 2/9 3/11 3/10 4/11 5/13 5/12 4/9 5/9 7/12 8/13 7/11 7/10 8/11 7/9 and 5/6

Diamonds (each new diamond lands at the midpoint of its two neighbors):

- Start: 0 and 1
- Stage 1: 1/2
- Stage 2: 1/4 and 3/4
- Stage 3: 1/8 3/8 5/8 and 7/8
- Stage 4: the odd sixteenths from 1/16 up to 15/16
- Stage 5: the odd thirty-seconds from 1/32 up to 31/32

Both shapes double the number of new pieces at each stage (1 then 2 then 4 then 8 then 16) because every stage drops exactly one new piece into every gap the previous stage created.

## Why the circles reach every fraction

Two touching circles at a/b and c/d leave a gap whose biggest circle sits at (a + c)/(b + d). The new circle does not sit at the midpoint because the bigger neighbor bulges out farther near the number line and pushes the new circle toward the smaller neighbor. Between 0/1 and 1/2 the new circle lands at 1/3.

A fraction trapped between two touching circles has a bottom number at least as big as the two neighboring bottom numbers added together. Each squeeze raises that minimum until the trapped fraction itself is the next landing spot so no fraction can hide forever. The program checked every fraction in lowest terms with a bottom number up to 12 and all of them appeared within 12 stages.

One quirk: a circle's size depends only on its bottom number but circles with the same bottom number do not all arrive at the same stage. The circles at 2/5 and 3/5 arrive at stage 3 while 1/5 and 4/5 wait until stage 4 because 1/5 needs the circle at 1/4 to appear first before a gap opens next to 0.

## Why the diamonds only reach halves

- **The gap is a symmetric wedge:** the space under two touching diamonds is a triangle whose two walls both slope at exactly 45 degrees. The biggest diamond that fits therefore sits exactly at the midpoint no matter which neighbor is bigger. The program confirmed the case between the diamonds at 0 and 1/2 where the biggest new diamond sits at 1/4 and stands 1/4 tall.
- **The leftover gaps are half-size copies:** the new diamond's top corner slots exactly into the point where its neighbors touch and its upper edges lie flat against their edges. Two smaller triangles are left over and each one is a half-width copy of the original so the process repeats with halving forever. Every diamond lands on a fraction whose bottom number is 2 or 4 or 8 or 16 and onward.
- **1/3 gets skipped:** written in binary 1/3 is 0.010101 repeating forever so no finite number of halvings lands exactly on 1/3. Diamonds crowd closer and closer around 1/3 without one ever sitting there.

## How the two shapes fill space

- **Diamonds fill the gap completely:** the first middle diamond covers exactly half of the triangle between the two big diamonds and each later round covers half of what is left. The uncovered area shrinks toward zero.
- **Circles always leave holes:** round shapes cannot fill the curved slivers between them so some space stays uncovered no matter how many circles are added.

## A second way to use diamonds

A diamond could instead be placed at every fraction with the same height as that fraction's circle so each diamond fits exactly inside its circle with corners on the circle's top and bottom and sides. Those diamonds never overlap because the circles never overlap. Only the diamonds at 0 and 1 touch each other though because a diamond is narrowest near the line where neighboring circles sit closest. Every other diamond floats with gaps around it so that version loses the touching-neighbors part of the pattern.
