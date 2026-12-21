/* The five car scenes on /art/ (renault-kadjar, dacia-sandero, opel-astra, ford-focus,
   toyota-corolla-cross). tools/art_cars.py draws each car and writes it into the page as
   `var CAR = {...}`; this file unpacks it and answers where the car, its shadow and its
   reflection fall in the W x H buffer. */
(function () {
  "use strict";
  var CH = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_";

  window.ArtCar = function (car, W, H) {
    var w = car.w, h = car.h, X = car.x, Y = car.y, G = car.ground;
    var on = new Uint8Array(W * H), rgb = new Float32Array(W * H * 3), cell = new Int16Array(w * h);
    var pal = [];
    for (var p = 0; p < car.pal.length; p += 2) pal.push(parseInt(car.pal.substr(p, 2), 16));
    for (var i = 0; i < w * h; i++) {
      var c = cell[i] = CH.indexOf(car.px.charAt(i)) - 1;
      var x = X + i % w, y = Y + Math.floor(i / w);
      if (c < 0 || x < 0 || y < 0 || x >= W || y >= H) continue;
      var o = y * W + x;
      on[o] = 1;
      for (var k = 0; k < 3; k++) rgb[o * 3 + k] = pal[c * 3 + k];
    }
    /* the line where the tyres stand, per column of the car */
    function ground(u) {
      var n = G.length;
      if (u <= G[0][0]) return G[0][1];
      for (var g = 1; g < n; g++) if (u <= G[g][0]) return G[g - 1][1] + (G[g][1] - G[g - 1][1]) * (u - G[g - 1][0]) / (G[g][0] - G[g - 1][0]);
      return G[n - 1][1];
    }
    function solid(u, v) { u = Math.round(u); v = Math.round(v); return u >= 0 && v >= 0 && u < w && v < h && cell[v * w + u] >= 0; }
    return {
      on: on, rgb: rgb,
      /* how much light is left on the ground at a pixel: dark under the sills, soft beside them */
      shade: function (x, y, soft) {
        var u = x - X, d = y - Y - ground(u), end = Math.min(1, (u - w * 0.02) / 8, (w * 0.98 - u) / 8);
        if (end <= 0) return 1;
        return 1 - end * (d < 0 ? 0.8 * Math.exp(Math.min(0, d + 9) / 3) : 0.74 * Math.exp(-d / (soft || 2.6)));
      },
      /* the car's colour mirrored in the ground at a pixel, or null */
      mirror: function (x, y) {
        var u = x - X, g = ground(u), v = Math.round(2 * g - (y - Y));
        if (y - Y < g || !solid(u, v)) return null;
        var q = cell[v * w + u] * 3;
        return [pal[q], pal[q + 1], pal[q + 2]];
      },
      /* a long shadow: is the pixel inside the outline laid on the ground, leaning by lean and stretched by len */
      cast: function (x, y, lean, len) {
        var u = x - X, d = y - Y - ground(u);
        if (d < 0) return false;
        var uu = u - d * lean;
        return solid(uu, ground(uu) - (y - Y - ground(uu)) / len);
      }
    };
  };
})();
