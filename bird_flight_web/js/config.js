const CONFIG = {
  // Pose – por defecto ligero (Pi / rendimiento). En PC potente sube a Thunder + 1280x720
  videoWidth: 640,
  videoHeight: 480,
  modelType: 'SinglePose.Lightning',
  poseEveryNFrames: 2,

  openArmsWristDistance: 0.42,
  closedArmsWristDistance: 0.20,
  maxWristHeightDiff: 0.15,
  leanShoulderDiff: 0.08,
  maxLeanForFullTurn: 0.45,
  turnSpeedMinFactor: 0.25,

  flapMovementThreshold: 0.04,
  flapMovementMax: 0.16,
  flapHistorySize: 10,

  glideSpeed: 0.115,
  ascendForce: 0.030,
  ascendPower: 1.55,
  ascendMinMul: 0.08,
  ascendMaxClimbMin: 0.035,
  ascendMaxClimbRange: 0.15,

  diveForce: 0.055,
  turnSpeed: 0.021,
  gravity: 0.009,
  glideGravityFactor: 0.28,
  maxFallSpeed: 0.28,
  drag: 0.985,

  groundY: 1.6,
  walkSpeed: 0.040,
  takeoffForce: 0.042,
  takeoffDuration: 55,
  flapsNeededToTakeoff: 3,
  flapCooldownFrames: 12,
  pauseFistCount: 3,
  pauseFistWindowMs: 2500,
  pauseFistCooldownMs: 280,

  treeCollisionRadius: 1.8,
  treeCollisionRadiusGround: 0.7,
  collisionPushBack: 1.4,

  ringCount: 12,
  ringRadius: 3.2,
  ringTube: 0.28,
  ringSpacing: 28,

  cameraDistance: 12,
  cameraHeight: 3.5,
  cameraLookAhead: 2.8,
  cameraLerp: 0.055,

  worldSize: 320,

  pixelRatioMax: 1,
  enableShadows: false,
  billboardMaxDist: 140,

  poseIntervalMs: Math.round((1000 / 60) * 2),
};
