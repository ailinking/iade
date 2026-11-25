// Original p5.js study sketch. Paste into the p5.js Web Editor.
// Practice: change speed, add keyboard control, make a second class.
let particles = [], active = true;
class Particle {
  constructor(x,y) { this.x=x; this.y=y; this.vx=random(-50,50); this.vy=random(-50,50); }
  update(dt) { this.x=(this.x+this.vx*dt+width)%width; this.y=(this.y+this.vy*dt+height)%height; }
  show() { push(); translate(this.x,this.y); rotate(frameCount*0.02); rectMode(CENTER); rect(0,0,15,8); pop(); }
}
function setup() {
  createCanvas(400,240);
  randomSeed(42);
  for(let i=0;i<30;i++) particles.push(new Particle(random(width),random(height)));
}
function draw() {
  background(20); fill(100,200,240); noStroke();
  for(const p of particles) { if(active) p.update(min(deltaTime,100)/1000); p.show(); }
  fill(255); text(active?"Click to pause":"Click to resume",10,20);
}
function mousePressed() { active=!active; }
