function startAir3d(fallback, reducedMotion, useFallback) {
  const canvas = document.createElement('canvas');
  const gl = canvas.getContext('webgl', {antialias: true, alpha: false});
  if (!gl) return false;

  function shader(type, source) {
    const result = gl.createShader(type);
    gl.shaderSource(result, source);
    gl.compileShader(result);
    if (!gl.getShaderParameter(result, gl.COMPILE_STATUS)) {
      console.warn('3D scene shader unavailable:', gl.getShaderInfoLog(result));
      gl.deleteShader(result);
      return null;
    }
    return result;
  }
  const vertex = shader(gl.VERTEX_SHADER, `
    attribute vec3 position;
    attribute vec3 normal;
    uniform mat4 viewProjection;
    uniform vec3 offset;
    uniform vec3 scale;
    uniform float rotation;
    varying float light;
    void main() {
      float c = cos(rotation), s = sin(rotation);
      mat3 turn = mat3(c,0.,-s, 0.,1.,0., s,0.,c);
      vec3 n = normalize(turn * (normal / scale));
      light = .55 + .45 * max(dot(n, normalize(vec3(-.4,.9,.6))), 0.);
      gl_Position = viewProjection * vec4(turn * (position * scale) + offset, 1.);
    }`);
  const fragment = shader(gl.FRAGMENT_SHADER, `
    precision mediump float;
    uniform vec3 color;
    varying float light;
    void main() { gl_FragColor = vec4(color * light, 1.); }`);
  if (!vertex || !fragment) return false;
  const program = gl.createProgram();
  gl.attachShader(program, vertex);
  gl.attachShader(program, fragment);
  gl.linkProgram(program);
  if (!gl.getProgramParameter(program, gl.LINK_STATUS)) {
    console.warn('3D scene program unavailable:', gl.getProgramInfoLog(program));
    return false;
  }
  gl.useProgram(program);
  gl.enable(gl.DEPTH_TEST);
  const locations = Object.fromEntries(
    ['viewProjection', 'offset', 'scale', 'rotation', 'color'].map(name => [name, gl.getUniformLocation(program, name)])
  );
  const position = gl.getAttribLocation(program, 'position');
  const normal = gl.getAttribLocation(program, 'normal');

  function mesh(vertices) {
    const buffer = gl.createBuffer();
    gl.bindBuffer(gl.ARRAY_BUFFER, buffer);
    gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(vertices), gl.STATIC_DRAW);
    return {buffer, count: vertices.length / 6};
  }
  const cube = [];
  function face(normal, corners) {
    for (const i of [0, 1, 2, 0, 2, 3]) cube.push(...corners[i], ...normal);
  }
  face([0,0,1], [[-1,-1,1],[1,-1,1],[1,1,1],[-1,1,1]]);
  face([0,0,-1], [[1,-1,-1],[-1,-1,-1],[-1,1,-1],[1,1,-1]]);
  face([1,0,0], [[1,-1,1],[1,-1,-1],[1,1,-1],[1,1,1]]);
  face([-1,0,0], [[-1,-1,-1],[-1,-1,1],[-1,1,1],[-1,1,-1]]);
  face([0,1,0], [[-1,1,1],[1,1,1],[1,1,-1],[-1,1,-1]]);
  face([0,-1,0], [[-1,-1,-1],[1,-1,-1],[1,-1,1],[-1,-1,1]]);
  const cone = [];
  for (let i = 0; i < 12; i++) {
    const a = i * Math.PI / 6, b = (i + 1) * Math.PI / 6;
    const n = [Math.cos((a+b)/2), .5, Math.sin((a+b)/2)];
    for (const p of [[0,1,0], [Math.cos(a),-1,Math.sin(a)], [Math.cos(b),-1,Math.sin(b)]]) cone.push(...p, ...n);
    for (const p of [[0,-1,0], [Math.cos(b),-1,Math.sin(b)], [Math.cos(a),-1,Math.sin(a)]]) cone.push(...p, 0,-1,0);
  }
  const box = mesh(cube), foliage = mesh(cone);
  function draw(shape, pos, size, color, rotation = 0) {
    gl.bindBuffer(gl.ARRAY_BUFFER, shape.buffer);
    gl.enableVertexAttribArray(position);
    gl.enableVertexAttribArray(normal);
    gl.vertexAttribPointer(position, 3, gl.FLOAT, false, 24, 0);
    gl.vertexAttribPointer(normal, 3, gl.FLOAT, false, 24, 12);
    gl.uniform3fv(locations.offset, pos);
    gl.uniform3fv(locations.scale, size);
    gl.uniform3fv(locations.color, color);
    gl.uniform1f(locations.rotation, rotation);
    gl.drawArrays(gl.TRIANGLES, 0, shape.count);
  }

  function multiply(a, b) {
    const out = new Float32Array(16);
    for (let col = 0; col < 4; col++) for (let row = 0; row < 4; row++)
      for (let k = 0; k < 4; k++) out[col*4+row] += a[k*4+row] * b[col*4+k];
    return out;
  }
  function camera(aspect) {
    const eye = [Math.sin(angle)*13, 8, Math.cos(angle)*13];
    const target = [0, .5, 0], unit = v => {const n = Math.hypot(...v); return v.map(x => x/n)};
    const cross = (a,b) => [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]];
    const z = unit(eye.map((v,i) => v-target[i])), x = unit(cross([0,1,0],z)), y = cross(z,x);
    const dot = (a,b) => a.reduce((sum,v,i) => sum+v*b[i],0);
    const view = [x[0],y[0],z[0],0, x[1],y[1],z[1],0, x[2],y[2],z[2],0, -dot(x,eye),-dot(y,eye),-dot(z,eye),1];
    const f = Math.min(1, aspect / .95) / Math.tan(Math.PI / 6), near = .1, far = 80;
    const projection = [f/aspect,0,0,0, 0,f,0,0, 0,0,(far+near)/(near-far),-1, 0,0,2*far*near/(near-far),0];
    return multiply(projection, view);
  }

  let angle = .35, time = 0, stored = 0, trees = 4, capture = true, running = !reducedMotion;
  let visible = false, frame = 0, previous = 0, disposed = false;
  const spots = [[-4,-1.7],[-2.8,-1.5],[-1.6,-1.9],[-.4,-1.4],[.6,-2.3],[-4.8,-2.7],[-3.4,-3],[-1.8,-3.1]];
  const colors = {ground:[.34,.57,.45], road:[.25,.3,.36], trunk:[.4,.27,.17], tree:[.06,.48,.36], unit:[.84,.91,.9], dark:[.15,.22,.28], red:[.75,.12,.13], gold:[.96,.68,.2]};
  function render() {
    if (disposed) return;
    const width = Math.max(1, canvas.clientWidth), height = Math.max(1, canvas.clientHeight);
    const ratio = Math.min(window.devicePixelRatio || 1, 2);
    if (canvas.width !== Math.round(width*ratio) || canvas.height !== Math.round(height*ratio)) {
      canvas.width = Math.round(width*ratio);
      canvas.height = Math.round(height*ratio);
    }
    gl.viewport(0,0,canvas.width,canvas.height);
    gl.clearColor(.82,.91,.93,1);
    gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    gl.uniformMatrix4fv(locations.viewProjection, false, camera(width/height));
    draw(box,[0,-.3,0],[6,.3,4],colors.ground);
    draw(box,[0,-.85,0],[6,.25,4],[.4,.33,.29]);
    draw(box,[0,.02,1.8],[6,.05,1],colors.road);
    draw(box,[0,.03,3.35],[6,.06,.55],[.75,.78,.76]);
    for (let i = -5; i <= 5; i += 2) draw(box,[i,.08,1.8],[.55,.02,.035],[.94,.91,.72]);
    for (let i = 0; i < 7; i++) {
      const h = 1 + (i*7%5)*.24;
      draw(box,[-5+i*1.6,h/2,-3.35],[.55,h/2,.45],[[.56,.68,.72],[.72,.69,.63],[.62,.75,.73]][i%3]);
    }
    for (let i = 0; i < trees; i++) {
      const [x,z] = spots[i];
      const growth = .85 + Math.min(.15,time*.002);
      draw(box,[x,.45*growth,z],[.1,.45*growth,.1],colors.trunk);
      draw(foliage,[x,1.35*growth,z],[.55*growth,.8*growth,.55*growth],colors.tree);
      draw(foliage,[x,1.85*growth,z],[.4*growth,.65*growth,.4*growth],[.1,.57,.4]);
    }
    draw(box,[3,.75,-1.2],[1,.75,.55],colors.unit);
    draw(box,[3,.9,-.63],[.55,.4,.04],colors.dark);
    for (let i=0;i<4;i++) {
      const a = i*Math.PI/2 + (capture ? time*3 : 0);
      draw(box,[3+Math.cos(a)*.25,.9+Math.sin(a)*.25,-.57],[.12,.12,.04],[.7,.84,.83]);
    }
    draw(box,[3,.13,1.3],[.1,.1,2.4],[.55,.61,.62]);
    draw(box,[3,-.4,4.08],[.1,.7,.1],[.55,.61,.62]);
    for (let i=0;i<Math.floor(stored);i++)
      draw(box,[2.45+(i%6)*.2,-.92+Math.floor(i/6)*.1,4.1],[.055,.035,.035],colors.gold);
    const car = ((time*.85 + 6) % 14) - 7;
    draw(box,[car,.36,1.8],[.8,.22,.38],colors.red);
    draw(box,[car-.1,.65,1.8],[.4,.16,.32],[.55,.76,.8]);
    for (const dx of [-.5,.5]) for (const dz of [-.35,.35])
      draw(box,[car+dx,.18,1.8+dz],[.17,.17,.08],colors.dark);
    const people = [
      {height:.65, coat:[.9,.55,.12], skin:[.86,.66,.5], accessory:'balloon'},
      {height:1, coat:[.04,.47,.42], skin:[.47,.29,.2], accessory:'pram'},
      {height:1.04, coat:[.16,.33,.52], skin:[.72,.5,.36]},
      {height:.86, coat:[.63,.37,.15], skin:[.77,.57,.45], accessory:'cane'}
    ];
    for (let i=0;i<people.length;i++) {
      const x = ((time*(i%2 ? -.15 : .15)+i*2.7+12)%12+12)%12-6;
      const person = people[i], h = person.height;
      draw(box,[x,.07+.21*h,3.3],[.09*h,.21*h,.08*h],colors.dark);
      draw(box,[x,.07+.58*h,3.3],[.18*h,.2*h,.11*h],person.coat);
      draw(box,[x,.07+.95*h,3.3],[.13*h,.14*h,.12*h],person.skin);
      if (person.accessory === 'cane') draw(box,[x+.27,.35,3.3],[.025,.28,.025],colors.trunk);
      if (person.accessory === 'balloon') {
        draw(box,[x+.22,1.05,3.3],[.012,.35,.012],colors.dark);
        draw(box,[x+.22,1.45,3.3],[.13,.16,.13],colors.red);
      }
      if (person.accessory === 'pram') {
        draw(box,[x+.45,.26,3.3],[.25,.13,.16],colors.tree);
        for (const dx of [.3,.6]) draw(box,[x+dx,.1,3.3],[.07,.07,.18],colors.dark);
      }
    }
    for (let i=0;i<9;i++) {
      const phase = (time*.16+i/9)%1;
      let x = -4.7 + phase*9.4, y = 2.5 + .32*Math.sin(time+i*2), z = -.4+(i%3)*.65;
      const toTree = i%3===0;
      if ((capture || toTree) && phase>.62) {
        const progress = (phase-.62)/.38;
        const [tx,tz] = toTree ? spots[i%trees] : [3,-.6];
        x += (tx-x)*progress;
        y += ((toTree ? 1.65 : .9)-y)*progress;
        z += (tz-z)*progress;
      }
      draw(box,[x,y,z],[.11,.11,.11],(capture || toTree) && phase>.62 ? [.4,.74,.68] : colors.gold, time*.3+i);
    }
    if (capture) for (let i=0;i<3;i++) {
      const progress = (time*.22+i/3)%1;
      draw(box,[3,.26,-1.1+progress*5.15],[.06,.06,.06],colors.gold);
    }
  }
  function tick(now) {
    frame = 0;
    if (!running || !visible || disposed) { previous = 0; return; }
    if (previous && now-previous < 1000/30) { frame = requestAnimationFrame(tick); return; }
    if (previous) {
      const elapsed = Math.min(.1,(now-previous)/1000);
      time += elapsed;
      if (capture) stored = Math.min(24,stored+elapsed*.8);
    }
    previous = now;
    render();
    frame = requestAnimationFrame(tick);
  }
  function schedule() {
    if (running && visible && !frame && !disposed) frame = requestAnimationFrame(tick);
  }
  function updatePause() { document.getElementById('halt').textContent = running ? 'Pause' : 'Play'; }

  canvas.setAttribute('role','img');
  canvas.setAttribute('aria-label','Interactive 3D illustration of a city, people of different ages, a car, trees, drifting carbon dioxide and a capture unit. Use the left and right arrow keys to rotate the view.');
  canvas.tabIndex = 0;
  fallback.after(canvas);
  fallback.hidden = true;
  const observer = new IntersectionObserver(entries => {
    visible = entries[entries.length-1].isIntersecting;
    if (!visible) previous = 0;
    schedule();
  });
  observer.observe(canvas);
  const resize = new ResizeObserver(render);
  resize.observe(canvas);
  let startX = null;
  canvas.addEventListener('pointerdown', e => { startX = e.clientX; canvas.setPointerCapture(e.pointerId); });
  canvas.addEventListener('pointermove', e => {
    if (startX === null) return;
    angle += (e.clientX-startX)*.008;
    startX = e.clientX;
    render();
  });
  canvas.addEventListener('pointerup', () => {startX = null;});
  canvas.addEventListener('pointercancel', () => {startX = null;});
  canvas.addEventListener('keydown', e => {
    if (e.key !== 'ArrowLeft' && e.key !== 'ArrowRight') return;
    e.preventDefault();
    angle += e.key === 'ArrowLeft' ? -.15 : .15;
    render();
  });
  document.getElementById('halt').onclick = () => {running = !running; previous = 0; updatePause(); schedule();};
  document.getElementById('plant').onclick = e => {
    if (trees >= spots.length) { say('The ground is full of trees'); return; }
    trees++;
    if (trees === spots.length) e.target.textContent = 'All trees planted';
    say(trees + ' trees');
    render();
  };
  document.getElementById('unit').onclick = e => {
    capture = !capture;
    e.target.textContent = capture ? 'Switch capture unit off' : 'Switch capture unit on';
    render();
  };
  canvas.addEventListener('webglcontextlost', e => {
    e.preventDefault();
    disposed = true;
    if (frame) cancelAnimationFrame(frame);
    observer.disconnect();
    resize.disconnect();
    canvas.remove();
    fallback.hidden = false;
    useFallback({trees, capture, running});
    say('3D unavailable; showing the original animation.');
  });
  updatePause();
  render();
  return true;
}
