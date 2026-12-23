#!/usr/bin/env node
'use strict';

// Figure B2. Time horizon and complexity of goals
// Node.js 24. Install with npm install @napi-rs/canvas@0.1.100
// node goal-gradient.js [output-directory] [--png]
// By default the script writes goal-gradient.jpg beside itself.
// The optional PNG preserves the exact sRGB samples for colour comparisons.
const fs = require('node:fs');
const path = require('node:path');
const {createCanvas, ImageData} = require('@napi-rs/canvas');

const settings = {time: 33, goal: 50, contrast: 78};
const clamp = (v, lo, hi) => Math.max(lo, Math.min(v, hi));

// The Atlas and Figure 2 use this continuous field before spatial lightening.
// Adapted from ColorBrewer RdPu, YlGn and PRGn (https://colorbrewer2.org/).
// Interpolate in OKLab, then reduce chroma where needed to fit sRGB.
const rdpu=['#FDE0DD','#FCC5C0','#FA9FB5','#F768A1','#DD3497','#AE017E','#7A0177','#40004B'];
const ylgn=['#F7FCB9','#D9F0A3','#ADDD8E','#78C679','#41AB5D','#238443','#006837','#00441B'];
const prgn=['#40004B','#762A83','#9970AB','#C2A5CF','#E7D4E8','#F7F7F7','#D9F0D3','#A6DBA0','#5AAE61','#1B7837','#00441B'];
const rgb=h=>h.slice(1).match(/../g).map(x=>parseInt(x,16));
const linear=v=>v<=.04045?v/12.92:((v+.055)/1.055)**2.4;
function lab(h){
  const [r,g,b]=rgb(h).map(c=>linear(c/255));
  const l=Math.cbrt(.4122214708*r+.5363325363*g+.0514459929*b);
  const m=Math.cbrt(.2119034982*r+.6806995451*g+.1073969566*b);
  const s=Math.cbrt(.0883024619*r+.2817188376*g+.6299787005*b);
  return [.2104542553*l+.793617785*m-.0040720468*s,1.9779984951*l-2.428592205*m+.4505937099*s,.0259040371*l+.7827717662*m-.808675766*s];
}
function toRGB([L,a,b],raw=false){
  function channels(k){
    const l=(L+k*(.3963377774*a+.2158037573*b))**3;
    const m=(L-k*(.1055613458*a+.0638541728*b))**3;
    const s=(L-k*(.0894841775*a+1.291485548*b))**3;
    return [4.0767416621*l-3.3077115913*m+.2309699292*s,-1.2684380046*l+2.6097574011*m-.3413193965*s,-.0041960863*l-.7034186147*m+1.707614701*s];
  }
  if(raw)return channels(1);
  const fits=cs=>cs.every(c=>c>=-1e-6&&c<=1.000001);
  let lo=0,hi=1;
  if(!fits(channels(1))){
    for(let i=0;i<15;i++){
      const k=(lo+hi)/2;
      if(fits(channels(k)))lo=k;else hi=k;
    }
  }else lo=1;
  return channels(lo).map(c=>Math.round(255*(c<=.0031308?12.92*c:1.055*c**(1/2.4)-.055)));
}
const mix=(a,b,t)=>a.map((v,i)=>v+(b[i]-v)*t);
function spline(colours){
  const n=colours.length-1;
  const p=[mix(colours[0],colours[1],-1),...colours,mix(colours[n],colours[n-1],-1)];
  return t=>{
    const i=Math.min(n-1,Math.floor(t*n)),s=t*n-i,f=1-s;
    const a=f*f*f/6,b=(4-6*s*s+3*s*s*s)/6,c=(4-6*f*f+3*f*f*f)/6,d=s*s*s/6;
    return [0,1,2].map(k=>a*p[i][k]+b*p[i+1][k]+c*p[i+2][k]+d*p[i+3][k]);
  };
}
const left=spline(rdpu.map(lab)),right=spline(ylgn.map(lab));
const stops=prgn.slice(0,5).concat(prgn.slice(-4)).map(lab);
for(let k=1;k<=2;k++)stops[4][k]=(6*stops[4][k]-stops[3][k]-stops[5][k])/4;
const bottom=spline(stops),white=[1,0,0],bl=bottom(0),br=bottom(1);
function warp(v,m){
  if(m>.5)return 1-warp(1-v,1-m);
  const q=clamp((v/m-.28)/.72,0,1);
  return v+(1-v)*(.5-m)/(1-m)*q*q*(3-2*q);
}
function field(tx,cy,gain){
  function column(t){
    const u=Math.sign(t)*warp(Math.abs(t),tx);
    return {a:Math.max(0,-u)**1.28,b:Math.max(0,u)**1.28,edge:bottom((1+u)/2),u};
  }
  function row(d){
    const y=warp(d,cy),w=y+.29*y*(1-y);
    const l=left(y),r=right(y),pl=mix(white,bl,w),pr=mix(white,br,w);
    return ({a,b,edge,u})=>{
      const fade=.76*Math.exp(-(u*u*.25+y*y)/.105)*(1-u*u)*(1-y*y);
      const s=1-fade;
      const L=1+s*(w*(edge[0]-1)+a*(l[0]-pl[0])+b*(r[0]-pr[0]));
      const A=s*(w*edge[1]+a*(l[1]-pl[1])+b*(r[1]-pr[1]));
      const B=s*(w*edge[2]+a*(l[2]-pl[2])+b*(r[2]-pr[2]));
      const amp=gain*17.65*(1-L)*L**6;
      return toRGB([L-.115*amp,A*(1+.62*amp),B*(1+.62*amp)]);
    };
  }
  return {column,row};
}

// Sample both endpoints. The white human reference is (time 0, complexity 0).
// A square of 6k + 1 samples places the midpoint and thirds on exact pixels.
const palette = field(settings.time / 100, settings.goal / 100, settings.contrast / 64);
function sample(side) {
  const rgba = Buffer.alloc(side * side * 4);
  const cols = Array.from({length: side}, (_, i) => palette.column(2 * i / (side - 1) - 1));
  let k = 0;
  for (let j = 0; j < side; j++) {
    const at = palette.row(j / (side - 1));
    for (const col of cols) {
      const rgb = at(col);
      rgba[k++] = rgb[0]; rgba[k++] = rgb[1]; rgba[k++] = rgb[2]; rgba[k++] = 255;
    }
  }
  return rgba;
}

// Each band spans one third of the same colour field. The rules mark the
// bands without rounding the underlying values to nine discrete colours.
function draw() {
  const side = 2401, third = (side - 1) / 3;
  const left = 145, top = 173, right = 14, bottom = 142;
  const figure = createCanvas(left + side + right, top + side + bottom);
  const ctx = figure.getContext('2d');
  const ink = '#22242b';
  const centre = left + side / 2;
  const rows = ['Representational', 'Anticipatory', 'Simple'];
  const columns = ['Short', 'Middle', 'Long'];
  ctx.fillStyle = '#ffffff';
  ctx.fillRect(0, 0, figure.width, figure.height);
  const rgba = new Uint8ClampedArray(sample(side));
  ctx.putImageData(new ImageData(rgba, side, side), left, top);

  // Nine pixels at this resolution keep the white lines visible on phones.
  for (const position of [third, 2 * third]) {
    ctx.fillRect(left + position - 4, top, 9, side);
    ctx.fillRect(left, top + position - 4, side, 9);
  }

  ctx.fillStyle = ink;
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';
  const family = '"Helvetica Neue", Arial, sans-serif';
  ctx.font = '400 89px ' + family;
  rows.forEach((name, index) => {
    ctx.save();
    ctx.translate(left - 76, top + .5 + (index + .5) * third);
    ctx.rotate(-Math.PI / 2);
    ctx.fillText(name, 0, 0, third - 70);
    ctx.restore();
  });
  columns.forEach((name, index) => {
    ctx.fillText(name, left + .5 + (index + .5) * third, top + side + 68);
  });

  // Middle time and representational complexity meet at the top edge.
  ctx.font = '600 91px ' + family;
  ctx.fillText('Humans', centre, 59);
  ctx.strokeStyle = ink;
  ctx.lineWidth = 5;
  ctx.beginPath();
  ctx.moveTo(centre, 112);
  ctx.lineTo(centre, top + .5 - 20);
  ctx.stroke();
  ctx.beginPath();
  ctx.arc(centre, top + .5, 20, 0, 2 * Math.PI);
  ctx.fillStyle = '#ffffff';
  ctx.fill();
  ctx.lineWidth = 6;
  ctx.stroke();
  return figure;
}

if (require.main === module) {
  const args = process.argv.slice(2);
  const out = path.resolve(args.find(s => !s.startsWith('--')) || __dirname);
  const png = args.includes('--png');
  const file = path.join(out, 'goal-gradient.' + (png ? 'png' : 'jpg'));
  const figure = draw();
  fs.mkdirSync(out, {recursive: true});
  fs.writeFileSync(file, png ? figure.encodeSync('png') : figure.encodeSync('jpeg', 100));
  console.log(file);
}

module.exports = {draw, sample, settings};
