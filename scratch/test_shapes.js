
const THREE = require('three');
const r = 0.55;
const halfStraight = 0.55;

// West shape
const westShape = new THREE.Shape();
westShape.moveTo(0, -r);
westShape.lineTo(-halfStraight, -r);
westShape.absarc(-halfStraight, 0, r, 3 * Math.PI / 2, Math.PI / 2, false);
westShape.lineTo(0, r);
westShape.lineTo(0, -r);

const extrudeSettings = {
    depth: 0.03,
    bevelEnabled: true,
    bevelSegments: 4,
    steps: 1,
    bevelSize: 0.010,
    bevelThickness: 0.008
};

const geoWest = new THREE.ExtrudeGeometry(westShape, extrudeSettings);
geoWest.computeBoundingBox();
console.log('West bounding box:', geoWest.boundingBox);

// East shape
const eastShape = new THREE.Shape();
eastShape.moveTo(0, -r);
eastShape.lineTo(halfStraight, -r);
eastShape.absarc(halfStraight, 0, r, -Math.PI / 2, Math.PI / 2, false);
eastShape.lineTo(0, r);
eastShape.lineTo(0, -r);

const geoEast = new THREE.ExtrudeGeometry(eastShape, extrudeSettings);
geoEast.computeBoundingBox();
console.log('East bounding box:', geoEast.boundingBox);
