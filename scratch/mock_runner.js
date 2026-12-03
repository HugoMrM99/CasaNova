const fs = require('fs');

// Mock browser globals
global.window = {
    innerWidth: 1920,
    innerHeight: 1080,
    addEventListener: () => {},
    removeEventListener: () => {}
};
global.document = {
    getElementById: (id) => ({
        style: {},
        classList: { add: () => {}, remove: () => {} },
        appendChild: () => {},
        addEventListener: () => {},
        innerHTML: '',
        textContent: '',
        offsetWidth: 800,
        offsetHeight: 600
    }),
    querySelectorAll: () => [],
    createElement: () => ({
        style: {},
        classList: { add: () => {}, remove: () => {} },
        appendChild: () => {},
        addEventListener: () => {},
        getContext: () => ({
            fillRect: () => {}, strokeRect: () => {},
            clearRect: () => {},
            beginPath: () => {},
            arc: () => {},
            fill: () => {},
            stroke: () => {},
            moveTo: () => {},
            lineTo: () => {},
            quadraticCurveTo: () => {},
            bezierCurveTo: () => {},
            closePath: () => {},
            drawImage: () => {},
            getImageData: () => ({ data: new Uint8ClampedArray(400) }),
            putImageData: () => {},
            createLinearGradient: () => ({ addColorStop: () => {} }),
            createRadialGradient: () => ({ addColorStop: () => {} })
        })
    }),
    body: {
        appendChild: () => {},
        classList: { add: () => {}, remove: () => {} }
    }
};

global.Image = class {
    constructor() {
        setTimeout(() => { if (this.onload) this.onload(); }, 1);
    }
};

let frameCount = 0;
global.requestAnimationFrame = (cb) => {
    if (++frameCount <= 3) {
        setTimeout(cb, 16);
    }
};

// Mock Three.js
global.THREE = {
    Scene: class { add() {} remove() {} },
    PerspectiveCamera: class { position = { set: () => {} }; lookAt() {} updateProjectionMatrix() {} },
    WebGLRenderer: class {
        constructor() {
            this.domElement = global.document.createElement();
            this.shadowMap = { enabled: false, type: 0 };
        }
        setSize() {}
        setPixelRatio() {}
        render() {}
    },
    Group: class {
        constructor() {
            this.position = { x: 0, y: 0, z: 0, set: (x,y,z) => { this.x=x; this.y=y; this.z=z; } };
            this.rotation = { x: 0, y: 0, z: 0 };
            this.scale = { x: 1, y: 1, z: 1, set: (x,y,z) => { this.x=x; this.y=y; this.z=z; } };
            this.children = [];
        }
        add(obj) { this.children.push(obj); }
    },
    Shape: class { moveTo() {} absellipse() {} absarc() {} lineTo() {} }, ExtrudeGeometry: class { rotateX() {} rotateY() {} rotateZ() {} }, BoxGeometry: class {},
    PlaneGeometry: class { attributes = { uv: { array: new Float32Array(8), needsUpdate: false, setXY: () => {} } }; },
    CylinderGeometry: class { scale() {} rotateX() {} rotateY() {} rotateZ() {} },
    MeshPhysicalMaterial: class { constructor(opt) { Object.assign(this, opt); } }, MeshStandardMaterial: class { constructor(opt) { Object.assign(this, opt); } },
    MeshBasicMaterial: class { constructor(opt) { Object.assign(this, opt); } },
    Mesh: class {
        constructor() {
            this.position = { x: 0, y: 0, z: 0, set: (x,y,z) => { this.x=x; this.y=y; this.z=z; } };
            this.rotation = { x: 0, y: 0, z: 0 };
            this.scale = { x: 1, y: 1, z: 1, set: (x,y,z) => { this.x=x; this.y=y; this.z=z; } };
            this.castShadow = false;
            this.receiveShadow = false;
        }
    },
    AmbientLight: class {},
    DirectionalLight: class { position = { set: () => {} }; shadow = { mapSize: {} }; },
    PointLight: class { position = { set: () => {} }; },
    Color: class { constructor(c) { this.c = c; } setHex() {} },
    CanvasTexture: class {
        constructor() {
            this.wrapS = 0; this.wrapT = 0; this.repeat = { set: () => {} }; this.needsUpdate = false;
        }
    },
    RepeatWrapping: 1000,
    Vector2: class { constructor(x,y) { this.x = x||0; this.y = y||0; } },
    Vector3: class {
        constructor(x,y,z) { this.x = x||0; this.y = y||0; this.z = z||0; }
        set(x,y,z) { this.x = x; this.y = y; this.z = z; return this; }
        copy(v) { this.x = v.x; this.y = v.y; this.z = v.z; return this; }
        project() { return this; } distanceTo(v) { return Math.hypot(this.x-v.x, this.y-v.y, this.z-v.z); }
        lerp(v, alpha) {
            this.x += (v.x - this.x) * alpha;
            this.y += (v.y - this.y) * alpha;
            this.z += (v.z - this.z) * alpha;
            return this;
        }
    },
    Raycaster: class {
        setFromCamera() {}
        intersectObjects() { return []; }
    },
    MathUtils: {
        lerp: (a, b, t) => a + (b - a) * t,
        degToRad: (deg) => deg * Math.PI / 180,
        radToDeg: (rad) => rad * 180 / Math.PI
    }
};

// Mock OrbitControls
global.THREE.OrbitControls = class {
    constructor() {
        this.target = new global.THREE.Vector3();
        this.enableDamping = true;
        this.dampingFactor = 0.05;
        this.maxPolarAngle = Math.PI;
        this.minDistance = 1;
        this.maxDistance = 100;
        this.update = () => {};
    }
};

// Execute main script
const bundleCode = fs.readFileSync('scratch/test_bundle.js', 'utf-8');
try {
    eval(bundleCode);
    console.log('SUCCESS: Bundle script executed without any runtime errors!');
} catch (e) {
    console.error('RUNTIME ERROR:', e);
    process.exit(1);
}
