/* A walking cat for the WebGL studies. It faces +x, stands on y = 0 and is about 0.45 m long without the tail.
   makeCat(THREE, material, eyeMaterial) returns { group, pose(distance, moving, tail, look) }:
   distance is the ground covered in metres (it drives the legs), moving 0..1 blends from standing to walking,
   tail 0..1 raises the tail, look turns the head in radians. Everything is a pure function of its arguments. */
export function makeCat(THREE, mat, eyeMat) {
  function loft(rows, seg) {
    var pos = [], idx = [], n = seg || 14, i, j;
    for (i = 0; i < rows.length; i++) for (j = 0; j < n; j++) {
      var a = j / n * Math.PI * 2;
      pos.push(rows[i][0], rows[i][1] + Math.sin(a) * rows[i][2], Math.cos(a) * rows[i][3]);
    }
    for (i = 0; i < rows.length - 1; i++) for (j = 0; j < n; j++) {
      var p = i * n + j, q = i * n + (j + 1) % n;
      idx.push(p, p + n, q, q, p + n, q + n);
    }
    var g = new THREE.BufferGeometry();
    g.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3));
    g.setIndex(idx); g.computeVertexNormals();
    return g;
  }
  function turned(pts) { return new THREE.LatheGeometry(pts.map(function (q) { return new THREE.Vector2(q[0], q[1]); }).reverse(), 12); }
  function part(geo, parent, m) { var o = new THREE.Mesh(geo, m || mat); o.castShadow = true; o.receiveShadow = true; parent.add(o); return o; }
  var group = new THREE.Group(), body = new THREE.Group(); group.add(body);
  part(loft([[-0.232, 0.236, 0.002, 0.002], [-0.222, 0.236, 0.036, 0.032], [-0.19, 0.226, 0.062, 0.05], [-0.14, 0.216, 0.077, 0.058], [-0.08, 0.212, 0.076, 0.058], [-0.01, 0.206, 0.071, 0.056],
    [0.06, 0.208, 0.073, 0.054], [0.12, 0.216, 0.074, 0.052], [0.165, 0.234, 0.066, 0.047], [0.2, 0.262, 0.05, 0.04], [0.228, 0.288, 0.036, 0.034], [0.24, 0.297, 0.002, 0.002]], 18), body);
  [-1, 1].forEach(function (s) {
    var th = new THREE.SphereGeometry(0.06, 14, 10); th.scale(1.0, 1.15, 0.5); th.translate(-0.145, 0.19, s * 0.032); part(th, body);
    var sh = new THREE.SphereGeometry(0.048, 12, 10); sh.scale(0.85, 1.25, 0.5); sh.translate(0.135, 0.2, s * 0.03); part(sh, body);
  });
  var head = new THREE.Group(); head.position.set(0.235, 0.308, 0); head.scale.setScalar(1.14); body.add(head);
  part(loft([[-0.04, 0.004, 0.002, 0.002], [-0.03, 0.006, 0.03, 0.032], [0.0, 0.01, 0.042, 0.045], [0.028, 0.008, 0.039, 0.042], [0.05, 0.0, 0.026, 0.028], [0.066, -0.006, 0.017, 0.019], [0.072, -0.006, 0.002, 0.002]], 14), head);
  var noseMat = mat.clone(); noseMat.color.lerp(new THREE.Color(0x8a4a44), 0.6);
  var nose = part(new THREE.SphereGeometry(0.0062, 8, 6), head, noseMat); nose.position.set(0.0705, -0.001, 0); nose.scale.set(0.7, 0.8, 1.2);
  [-1, 1].forEach(function (s) {
    var chop = part(new THREE.SphereGeometry(0.0125, 10, 8), head); chop.position.set(0.058, -0.012, s * 0.0085);
    var ear = new THREE.ConeGeometry(0.021, 0.04, 6); ear.scale(0.6, 1, 1); ear.translate(-0.002, 0.056, s * 0.027);
    part(ear, head);
    if (eyeMat) { var e = part(new THREE.SphereGeometry(0.0072, 10, 8), head, eyeMat); e.position.set(0.043, 0.013, s * 0.0215); e.castShadow = false; }
  });
  var LEGS = [[0.135, -1, 0], [0.135, 1, 0.5], [-0.155, -1, 0.75], [-0.155, 1, 0.25]].map(function (L) {
    var front = L[0] > 0, hip = new THREE.Group(), knee = new THREE.Group();
    hip.position.set(L[0], 0.2, L[1] * 0.032); body.add(hip); hip.add(knee); knee.position.y = -0.1;
    /* both halves have the same width at the joint, so a straight leg shows no seam */
    part(turned(front ? [[0.004, 0.03], [0.022, 0.018], [0.026, -0.01], [0.023, -0.045], [0.018, -0.08], [0.0165, -0.1], [0.012, -0.112], [0.001, -0.1165]]
      : [[0.004, 0.045], [0.03, 0.028], [0.038, -0.005], [0.032, -0.04], [0.021, -0.078], [0.0165, -0.1], [0.012, -0.112], [0.001, -0.1165]]), hip);
    part(turned([[0.001, 0.0165], [0.012, 0.012], [0.0165, 0], [0.0145, -0.025], [0.0122, -0.055], [0.0128, -0.078], [0.013, -0.088], [0.001, -0.094]]), knee);
    var paw = new THREE.SphereGeometry(0.0158, 12, 8); paw.scale(1.4, 0.72, 1.05); paw.translate(0.007, -0.0885, 0); part(paw, knee);
    return { hip: hip, knee: knee, ph: L[2], front: front };
  });
  var tail = [], par = body, k;
  for (k = 0; k < 9; k++) {
    var j0 = new THREE.Group(); j0.position.set(k ? -0.034 : -0.212, k ? 0 : 0.246, 0); par.add(j0); par = j0; tail.push(j0);
    var sg = new THREE.CapsuleGeometry(0.0135 - k * 0.0007, 0.034, 3, 8); sg.rotateZ(Math.PI / 2); sg.translate(-0.017, 0, 0); part(sg, j0);
  }
  function pose(dist, moving, lift, look) {
    var c = dist / 0.4;
    LEGS.forEach(function (L) {
      var p = (c + L.ph) % 1; if (p < 0) p += 1;
      var stance = p < 0.62, q = stance ? p / 0.62 : (p - 0.62) / 0.38;
      var sw = stance ? 0.5 - q : -0.5 + q * q * (3 - 2 * q), up = stance ? 0 : Math.sin(q * Math.PI);
      var fold = L.front ? -1 : 1;
      L.hip.rotation.z = moving * (sw * 0.95 + up * 0.35 * (L.front ? 1 : 0.6)) + (L.front ? 0 : 0.12);
      L.knee.rotation.z = moving * (-up * 1.15) + (L.front ? 0 : -0.2) + 0.02 * fold;
    });
    body.position.y = moving * 0.006 * Math.sin(c * Math.PI * 4);
    body.rotation.x = moving * 0.03 * Math.sin(c * Math.PI * 2);
    head.rotation.y = look || 0; head.rotation.z = moving * 0.05 * Math.sin(c * Math.PI * 4 + 1) - 0.05;
    for (var i = 0; i < tail.length; i++) {
      tail[i].rotation.z = i === 0 ? 0.6 - lift * 1.55 : lift * (i < 4 ? -0.12 : i < 6 ? 0.06 : 0.42) + (1 - lift) * (i < 5 ? 0.02 : -0.2);
      tail[i].rotation.y = 0.09 * Math.sin(c * Math.PI * 2 - i * 0.5) * (0.6 + 0.4 * moving);
    }
  }
  pose(0, 0, 0.5, 0);
  return { group: group, pose: pose };
}
