# Fundamentals of Programming — answer key

Check only after an independent attempt. For open questions this is a suggested answer, not an official marking scheme.

## Q1
6: the loop adds 2 and 4.

## Q2
Initialize max to values[0], loop over values, update when value>max; reject empty array explicitly. Initializing to 0 fails for all-negative data.

## Q3
List grows and is indexed; rectangular array uses row/column indices and fixed shape; Dictionary maps unique keys to values.

## Q4
Area is the abstract essential operation; private side protects state; Square derives from Shape; Shape reference dispatches overridden Area.

## Q5
At 60 FPS it moves 180 units/s, at 30 FPS 90. Multiply desired units/s by Time.deltaTime.

## Q6
Indices 0,1,2 -> space, dot, #.

## Q7
switch(state) { case State.Idle: break; case State.Running: break; default: throw new ArgumentOutOfRangeException(); } Add desired actions in each case.

## Q8
Use Input.GetAxisRaw and transform.Translate with deltaTime as in notes; RGBA represents red, green, blue, alpha (opacity), with transparency dependent on material.
