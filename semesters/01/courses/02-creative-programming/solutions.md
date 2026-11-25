# Creative Programming — answer key

Check only after an independent attempt. For open questions this is a suggested answer, not an official marking scheme.

## Q1
setup initializes once; draw repeatedly renders/updates; mousePressed fires on pointer press.

## Q2
Transforms compose in order; rotation can change direction of subsequent translation. With local origin centered first, subsequent rotation is around that origin.

## Q3
They isolate local drawing style/transform state so later drawing is unaffected.

## Q4
Store position/velocity; update adds velocity scaled by deltaTime if speed is per second; show draws at position; create multiple instances and iterate.

## Q5
Use randomSeed before generating the sequence; random samples independent pseudorandom values while noise varies smoothly with input.

## Q6
Load media using compatible p5.sound functions, start audio after a user gesture if browser requires, handle unavailable audio, give visual feedback.

## Q7
Choose one subject and verb from arrays; e.g. cloud moves, machine dreams; RiTa is an optional tool named by FUC.

## Q8
createCanvas(w,h,WEBGL); rotateY(frameCount*0.01); box(50); use mousePressed to toggle state/color; wrap transforms in push/pop.
