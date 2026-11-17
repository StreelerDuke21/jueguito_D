/**
 * Halcón 3D low-poly – silueta mejorada, animaciones suaves, pocos polígonos
 */

class Bird3D {
  constructor(scene) {
    this.scene = scene;
    this.group = new THREE.Group();
    scene.add(this.group);
    this.model = new THREE.Group();
    this.group.add(this.model);
    // Placeholder temporal - el contenido completo se actualiza en el siguiente commit
    const bodyMat = new THREE.MeshStandardMaterial({ color: 0x4a3728, roughness: 0.7, metalness: 0 });
    const bodyGeo = new THREE.SphereGeometry(0.42, 10, 8);
    bodyGeo.scale(0.9, 0.78, 1.7);
    this.body = new THREE.Mesh(bodyGeo, bodyMat);
    this.model.add(this.body);
    this.leftWing = new THREE.Group();
    this.rightWing = new THREE.Group();
    this.tail = new THREE.Group();
    this.leftLeg = new THREE.Group();
    this.rightLeg = new THREE.Group();
    this.model.add(this.leftWing, this.rightWing, this.tail, this.leftLeg, this.rightLeg);
    this.position = new THREE.Vector3(0, 8, 0);
    this.velocity = new THREE.Vector3(0, 0, 0);
    this.yaw = 0;
    this.action = 'NONE';
    this.wingFlapPhase = 0;
    this.walkPhase = 0;
    this.state = 'FLYING';
    this.takeoffTimer = 0;
    this.onGround = false;
    this.flapCount = 0;
    this.flapCooldown = 0;
    this.wasAscending = false;
    this.preparingTakeoff = false;
    this.turnIntensity = 0;
    this._wingTX = 0;
    this._wingTZ = 0.2;
    this._wingTY = 0;
    this.group.position.copy(this.position);
  }
  _setWingTargets() {}
  _applyWingLerp() {}
  checkCollisions() {}
  update(action, leanFactor = 0, flapIntensity = 0.5) {
    this.action = action;
  }
}
