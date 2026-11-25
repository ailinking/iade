# Creative Programming

5 ECTS · FUC name: Programação Criativa

[Semester index](../../README.md) · [Assessment](../../assessment.md) · [Practice](practice.md) · [Solutions](solutions.md)

**学习说明：** 下文为根据 FUC 教学范围编写的原创复习笔记与补充示例，并非官方讲义或确认考题。先阅读概念，再独立完成练习，最后用英文复述。

## 1. Creative coding and digital systems
Creative programming uses algorithms as a medium of expression. Digital representations encode images, text and sound; distinguish raster pixels from vector shapes and sampling from quantization. Algorithmic thinking turns a visual idea into repeatable rules.

## 2. p5.js lifecycle and interaction
setup() runs once; draw() repeats. Coordinates start at top-left in default 2D canvas; x increases right, y down. mouseX/mouseY read pointer; mousePressed() is an event callback. Distinguish updating state each frame from redrawing static elements.

```javascript
let x = 0;
function setup() { createCanvas(400, 240); }
function draw() {
  background(20);
  x = (x + 80 * deltaTime / 1000) % width;
  circle(x, height / 2, 30);
}
```

## 3. Object orientation and transforms
Classes bundle state and behaviour; inheritance and method overriding enable polymorphism. translate, rotate (radians by default), scale change the coordinate system, not just a shape. Transform order matters. push/pop save and restore drawing state; forgetting pop affects later drawings.
```javascript
push();
translate(width/2, height/2);
rotate(frameCount * 0.02);
rectMode(CENTER);
rect(0, 0, 80, 20);
pop();
```
In WEBGL, origin is at the canvas center; use box(), sphere(), rotateX/Y(). Understand local vs world coordinates.

## 4. Media and generative art
Text: typography, alignment, size, font. Sound and video need compatible media resources and browser permissions; p5.sound is a separate library. Use events to activate audio where required. Generative art: define parameters and rules, vary them with randomness, evaluate output and iterate. randomSeed makes sequences reproducible; noise gives smooth variation. Feedback = prior output influences later state.

```javascript
randomSeed(42);
for (let i=0; i<50; i++) {
  fill(random(255), 100, 200);
  circle(random(width), random(height), random(5, 25));
}
```

## 5. Generative language
RiTa.js is an example named in the FUC. A simple grammar chooses alternatives for tokens; a Markov model predicts the next token using transition frequencies. Neither guarantees meaning. Example grammar: subject = ["a cloud","a machine"]; verb = ["dreams","moves"]; combine one of each. Verify the version/API used in class.

Resources: [p5.js reference](https://p5js.org/reference/) · [The Nature of Code](https://natureofcode.com/) · [RiTa](https://rednoise.org/rita/).

## Mastery check
- [ ] Explain each heading in your own words in English.
- [ ] Complete practice without looking at solutions or using AI.
- [ ] Correct errors and retest after 1, 3 and 7 days.
