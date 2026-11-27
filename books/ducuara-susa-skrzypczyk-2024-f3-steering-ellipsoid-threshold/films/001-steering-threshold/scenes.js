'use strict';

const caption = (label, x, y, colour = C.white, size = 40, opacity = 1) =>
  txt(label, x, y, {size, fam: F.math, w: 700, align: 'center', c: colour, a: opacity});

const contour = (centreX, centreY, radiusX, radiusY, colour, opacity) => {
  ctx.save();
  ctx.globalAlpha = opacity;
  ctx.strokeStyle = colour;
  ctx.lineWidth = 4;
  ctx.beginPath();
  ctx.ellipse(centreX, centreY, radiusX, radiusY, 0, 0, Math.PI * 2);
  ctx.stroke();
  ctx.restore();
};

SCENES.centre = scene => {
  caption('Offset, not size', 960, 245, C.white, 58);
  contour(710, 535, 220, 220, C.cyan, at(scene, 0, 0.8));
  contour(820, 535, 117, 66, C.now, at(scene, 1, 0.8));
  arrow(710, 535, 820, 535, C.now, at(scene, 1, 0.8), 4);
  caption('c_B', 766, 503, C.now, 33, at(scene, 1, 0.8));
  caption('Three perpendicular settings', 1360, 480, C.white, 36, at(scene, 2, 0.7));
  caption('Violation iff F₃ > 1', 1360, 555, C.cyan, 44, at(scene, 2, 0.7));
};

SCENES.ceiling = scene => {
  caption('An affine ceiling for F₃²', 960, 245, C.white, 56);
  arrow(440, 770, 1430, 770, C.cyan, 1);
  arrow(440, 770, 440, 321, C.cyan, 1);
  caption('r = 0', 440, 819);
  caption('r = 1', 1370, 819);
  dashed(440, 550, 1370, 550, C.cyan, 0.65);
  caption('1', 386, 563, C.cyan);
  const descend = at(scene, 2, 2.2);
  const interceptY = 381 + 169 * descend;
  const visible = at(scene, 1, 0.8);
  line(440, interceptY, 1370, 550, C.now, visible, 6);
  dot(440, interceptY, 12, 'c', visible);
  dot(1370, 550, 12, 'c', visible);
  caption('3(1 − c_B)', 294, interceptY + 4, C.now, 34, visible);
  caption('Slope 3c_B − 2: zero at c_B = 2/3', 960, 893, C.now, 36, descend);
};

SCENES.witness = scene => {
  caption('A ceiling is not a witness', 960, 280, C.white, 60);
  caption('Choose t with 0 ≤ t < 2/3', 960, 416, C.cyan, 43);
  caption('F₃² − 1 = (2 − 3t)² / (2 − 2t − t²) > 0', 960, 532, C.now, 56, at(scene, 1, 0.9));
  const reveal = at(scene, 2, 0.9);
  line(500, 690, 1150, 690, C.cyan, reveal, 6);
  dot(500, 690, 13, 'c', reveal);
  contour(1150, 690, 13, 13, C.cyan, reveal);
  caption('0', 500, 754, C.white, 36, reveal);
  caption('2/3 excluded', 1150, 754, C.white, 36, reveal);
  caption('Ma & Zhang, version 3 · DOI 10.5281/zenodo.24406592', 960, 858, C.white, 29, reveal);
};

FILM.poster = () => {
  caption('The two-thirds steering threshold', 960, 390, C.white, 81);
  caption('A universal ceiling and a state that crosses it', 960, 555, C.cyan, 49);
  caption('0 ≤ c_B < 2/3', 960, 710, C.now, 74);
};
