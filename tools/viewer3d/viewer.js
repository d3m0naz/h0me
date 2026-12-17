/* 3D-Viewer für Projekt-Unterseiten (Quelle; gebaut mit `npm run build` nach site/assets/vendor/three-viewer.min.js).
   Lädt nur die übergebene .glb vom eigenen Server. Speichert nichts, sendet nichts.
   Aufruf: window.oh3d(stage, url, opts) → Promise. opts.label: aria-label der Zeichenfläche. */
import {
  WebGLRenderer, Scene, PerspectiveCamera, PMREMGenerator, DirectionalLight, HemisphereLight,
  Mesh, CircleGeometry, MeshStandardMaterial, CanvasTexture, Box3, Vector3, SRGBColorSpace,
  AgXToneMapping, PCFShadowMap, Color
} from "three";
import { GLTFLoader } from "three/examples/jsm/loaders/GLTFLoader.js";
import { OrbitControls } from "three/examples/jsm/controls/OrbitControls.js";
import { RoomEnvironment } from "three/examples/jsm/environments/RoomEnvironment.js";

function fadeTexture() {
  // runder Boden, der zum Rand hin ausblendet (lokal erzeugt, kein Bild)
  const c = document.createElement("canvas");
  c.width = c.height = 256;
  const g = c.getContext("2d");
  const r = g.createRadialGradient(128, 128, 20, 128, 128, 128);
  r.addColorStop(0, "#fff"); r.addColorStop(.55, "#fff"); r.addColorStop(1, "#000");
  g.fillStyle = r; g.fillRect(0, 0, 256, 256);
  return new CanvasTexture(c);
}

function mount(stage, url, opts = {}) {
  const renderer = new WebGLRenderer({ antialias: true, alpha: true, powerPreference: "high-performance" });
  renderer.setPixelRatio(Math.min(devicePixelRatio || 1, 2));
  renderer.outputColorSpace = SRGBColorSpace;
  renderer.toneMapping = AgXToneMapping;
  renderer.toneMappingExposure = 1.1;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = PCFShadowMap;
  const canvas = renderer.domElement;
  canvas.setAttribute("role", "img");
  if (opts.label) canvas.setAttribute("aria-label", opts.label);

  const scene = new Scene();
  const pmrem = new PMREMGenerator(renderer);
  scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;
  scene.environmentIntensity = 0.45;
  scene.add(new HemisphereLight(0xdfe8f2, 0x4a5a38, 0.45));
  const sun = new DirectionalLight(0xffe2bd, 3.0);
  sun.castShadow = true;
  sun.shadow.mapSize.set(2048, 2048);
  sun.shadow.bias = -0.0004;
  sun.shadow.normalBias = 0.03;
  scene.add(sun, sun.target);

  const camera = new PerspectiveCamera(35, 16 / 10, 0.1, 500);
  const controls = new OrbitControls(camera, canvas);
  controls.enableDamping = true;
  controls.dampingFactor = 0.08;
  controls.maxPolarAngle = Math.PI * 0.495;   // nicht unter den Boden

  let dirty = true;
  const size = () => {
    const w = stage.clientWidth, h = stage.clientHeight;
    if (!w || !h) return;
    renderer.setSize(w, h, false);
    camera.aspect = w / h;
    camera.updateProjectionMatrix();
    dirty = true;
  };
  new ResizeObserver(size).observe(stage);
  controls.addEventListener("change", () => { dirty = true; });

  return new GLTFLoader().loadAsync(url).then((gltf) => {
    const model = gltf.scene;
    model.traverse((o) => {
      if (o.isMesh) {
        o.castShadow = true;
        o.receiveShadow = true;
      }
    });
    scene.add(model);

    // Maße aus dem Modell: Mittelpunkt, Größe, Boden
    const box = new Box3().setFromObject(model);
    const c = box.getCenter(new Vector3());
    const s = box.getSize(new Vector3());
    const r = Math.max(s.x, s.y, s.z);

    const ground = new Mesh(
      new CircleGeometry(r * 1.6, 96),
      new MeshStandardMaterial({ color: new Color(0x5f7448), roughness: 1, transparent: true, alphaMap: fadeTexture(), depthWrite: false })
    );
    ground.rotation.x = -Math.PI / 2;
    ground.position.set(c.x, box.min.y - 0.01, c.z);
    ground.receiveShadow = true;
    scene.add(ground);

    // Sonne tief aus Westnordwest, Schatten passend zum Modell
    sun.position.set(c.x + r * 0.9, box.min.y + r * 0.75, c.z - r * 0.6);
    sun.target.position.copy(c);
    const sc = sun.shadow.camera;
    sc.left = sc.bottom = -r; sc.right = sc.top = r; sc.near = 0.5; sc.far = r * 4;
    sc.updateProjectionMatrix();

    // Start: von Nordosten, leicht erhöht (glTF: x = Süd→Nord, z = West→Ost)
    controls.target.set(c.x, box.min.y + s.y * 0.42, c.z);
    camera.position.set(c.x + r * 1.45, box.min.y + r * 0.5, c.z + r * 1.25);
    controls.minDistance = r * 0.35;
    controls.maxDistance = r * 4;
    controls.update();

    stage.appendChild(canvas);
    size();
    renderer.setAnimationLoop(() => {
      if (controls.update() || dirty) { renderer.render(scene, camera); dirty = false; }
    });
    return { renderer, controls };
  });
}

window.oh3d = mount;
