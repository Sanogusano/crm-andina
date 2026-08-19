import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="T-Rex Jurassic Odyssey",
    page_icon="🦖",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Estilos modernos para la app de Streamlit
st.markdown("""
<style>
    .stApp {
        background: radial-gradient(circle at 50% 20%, #1a1a2e 0%, #0f0f1b 100%);
        color: #e0e0e0;
        font-family: 'Inter', sans-serif;
    }
    .main-title {
        text-align: center;
        font-weight: 800;
        background: linear-gradient(135deg, #ff7b00, #ffae00, #00d2ff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 2.2rem;
        margin-bottom: 0.2rem;
    }
    .subtitle {
        text-align: center;
        color: #8a8d9b;
        font-size: 0.95rem;
        margin-bottom: 1.5rem;
    }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-title">🌋 T-REX: JURASSIC SURVIVAL</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Presiona <b>ESPACIO</b>, <b>FLECHA ARRIBA</b> o <b>TOCA LA PANTALLA</b> para saltar</div>', unsafe_allow_html=True)

# Motor HTML5 Canvas con interfaz moderna y renderizado dinámico realista
game_html = """
<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@500;800&family=Inter:wght@400;600&display=swap');
    
    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }
    body {
      display: flex;
      justify-content: center;
      align-items: center;
      background: transparent;
      font-family: 'Inter', sans-serif;
      overflow: hidden;
      user-select: none;
    }
    .game-wrapper {
      position: relative;
      background: rgba(18, 18, 30, 0.75);
      backdrop-filter: blur(12px);
      -webkit-backdrop-filter: blur(12px);
      border: 1px solid rgba(255, 255, 255, 0.1);
      border-radius: 20px;
      padding: 16px;
      box-shadow: 0 20px 50px rgba(0, 0, 0, 0.6), 0 0 30px rgba(255, 115, 0, 0.15);
    }
    canvas {
      display: block;
      border-radius: 14px;
      box-shadow: inset 0 0 20px rgba(0, 0, 0, 0.8);
      cursor: pointer;
    }
    .hud {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 10px;
      padding: 0 8px;
    }
    .score-badge {
      font-family: 'Orbitron', monospace;
      font-size: 13px;
      font-weight: 700;
      letter-spacing: 1px;
      color: #00e5ff;
      text-shadow: 0 0 8px rgba(0, 229, 255, 0.5);
    }
    .high-score-badge {
      font-family: 'Orbitron', monospace;
      font-size: 13px;
      font-weight: 700;
      letter-spacing: 1px;
      color: #ff9100;
      text-shadow: 0 0 8px rgba(255, 145, 0, 0.5);
    }
  </style>
</head>
<body>

<div class="game-wrapper">
  <div class="hud">
    <span class="high-score-badge" id="hiBadge">HI: 00000</span>
    <span class="score-badge" id="scoreBadge">SCORE: 00000</span>
  </div>
  <canvas id="gameCanvas" width="700" height="260"></canvas>
</div>

<script>
const canvas = document.getElementById("gameCanvas");
const ctx = canvas.getContext("2d");
const scoreBadge = document.getElementById("scoreBadge");
const hiBadge = document.getElementById("hiBadge");

let score = 0;
let highScore = 0;
let gameOver = false;
let gameSpeed = 6;
let frameCount = 0;

// Parallax offsets
let bgSkyOffset = 0;
let bgMountainsOffset = 0;
let bgHillsOffset = 0;
let groundOffset = 0;

// Partículas de polvo y chispas
let particles = [];

const dino = {
  x: 70,
  y: 190,
  width: 44,
  height: 48,
  vy: 0,
  gravity: 0.65,
  jumpForce: -11.5,
  grounded: true,
  runCycle: 0
};

let obstacles = [];
let spawnTimer = 0;

function createDust(x, y) {
  for (let i = 0; i < 3; i++) {
    particles.push({
      x: x + Math.random() * 10 - 5,
      y: y + Math.random() * 4,
      vx: -(Math.random() * 2 + 1),
      vy: -(Math.random() * 1.5),
      alpha: 0.7,
      size: Math.random() * 3 + 2,
      color: 'rgba(210, 140, 90,'
    });
  }
}

function resetGame() {
  score = 0;
  gameSpeed = 6;
  gameOver = false;
  dino.y = 190;
  dino.vy = 0;
  dino.grounded = true;
  obstacles = [];
  particles = [];
  spawnTimer = 0;
  loop();
}

function jump() {
  if (gameOver) {
    resetGame();
  } else if (dino.grounded) {
    dino.vy = dino.jumpForce;
    dino.grounded = false;
    createDust(dino.x + 10, dino.y + dino.height);
  }
}

window.addEventListener("keydown", (e) => {
  if (e.code === "Space" || e.code === "ArrowUp") {
    e.preventDefault();
    jump();
  }
});
canvas.addEventListener("touchstart", (e) => {
  e.preventDefault();
  jump();
});
canvas.addEventListener("mousedown", jump);

// DIBUJAR CAPAS DE FONDO REALISTAS (PARALLAX)
function drawRealisticBackground() {
  // 1. Cielo crepuscular con degradado y Luna
  const skyGrad = ctx.createLinearGradient(0, 0, 0, canvas.height);
  skyGrad.addColorStop(0, '#0c0721');
  skyGrad.addColorStop(0.4, '#241038');
  skyGrad.addColorStop(0.75, '#5c1d2e');
  skyGrad.addColorStop(1, '#a63e26');
  ctx.fillStyle = skyGrad;
  ctx.fillRect(0, 0, canvas.width, canvas.height);

  // Luna gigante jurásica con resplandor
  ctx.save();
  ctx.shadowColor = 'rgba(255, 230, 180, 0.4)';
  ctx.shadowBlur = 30;
  ctx.fillStyle = '#ffeed6';
  ctx.beginPath();
  ctx.arc(580, 60, 32, 0, Math.PI * 2);
  ctx.fill();
  ctx.restore();

  // 2. Montañas volcánicas distantes
  ctx.fillStyle = '#1e0d29';
  ctx.beginPath();
  ctx.moveTo(0, canvas.height);
  for (let x = 0; x <= canvas.width + 100; x += 100) {
    const nx = x - (bgMountainsOffset % 200);
    const h = 70 + Math.sin(x * 0.05) * 35;
    ctx.lineTo(nx, canvas.height - 70 - h);
  }
  ctx.lineTo(canvas.width, canvas.height);
  ctx.closePath();
  ctx.fill();

  // 3. Colinas intermedias con resplandor de lava
  ctx.fillStyle = '#2b101c';
  ctx.beginPath();
  ctx.moveTo(0, canvas.height);
  for (let x = 0; x <= canvas.width + 60; x += 60) {
    const nx = x - (bgHillsOffset % 120);
    const h = 30 + Math.cos(x * 0.08) * 20;
    ctx.lineTo(nx, canvas.height - 45 - h);
  }
  ctx.lineTo(canvas.width, canvas.height);
  ctx.closePath();
  ctx.fill();

  // 4. Suelo rocoso detallado
  const groundGrad = ctx.createLinearGradient(0, canvas.height - 40, 0, canvas.height);
  groundGrad.addColorStop(0, '#1c1314');
  groundGrad.addColorStop(0.3, '#331a19');
  groundGrad.addColorStop(1, '#0e0708');
  ctx.fillStyle = groundGrad;
  ctx.fillRect(0, canvas.height - 40, canvas.width, 40);

  // Línea brillante de suelo / lava superficial
  ctx.strokeStyle = '#e65c00';
  ctx.lineWidth = 2.5;
  ctx.beginPath();
  ctx.moveTo(0, canvas.height - 40);
  ctx.lineTo(canvas.width, canvas.height - 40);
  ctx.stroke();

  // Grietas y piedras dinámicas en el suelo
  ctx.fillStyle = '#5a2d1d';
  for (let i = 0; i < 15; i++) {
    const rockX = (i * 55 - (groundOffset * 1.5)) % canvas.width;
    const realX = rockX < 0 ? rockX + canvas.width : rockX;
    ctx.fillRect(realX, canvas.height - 36 + (i % 3) * 5, 8 + (i % 4) * 3, 3);
  }
}

// DIBUJAR T-REX DETALLADO CON ANATOMÍA Y SILUETA REALISTA
function drawDino(d) {
  ctx.save();
  ctx.translate(d.x, d.y);

  // Sombra proyectada en el piso
  ctx.fillStyle = 'rgba(0, 0, 0, 0.4)';
  ctx.beginPath();
  ctx.ellipse(22, 47, 24, 5, 0, 0, Math.PI * 2);
  ctx.fill();

  // Estilo orgánico T-Rex (gradiente de piel y reflejos de lava)
  const dinoGrad = ctx.createLinearGradient(0, 0, 0, d.height);
  dinoGrad.addColorStop(0, '#4a6336'); // Lomo verdoso/musgo
  dinoGrad.addColorStop(0.5, '#2e4222'); // Torso
  dinoGrad.addColorStop(1, '#1b2614'); // Vientre oscuro

  ctx.fillStyle = dinoGrad;
  ctx.strokeStyle = '#688c4b';
  ctx.lineWidth = 1;

  // Cola muscular en curva
  ctx.beginPath();
  ctx.moveTo(8, 20);
  ctx.quadraticCurveTo(-14, 18 + Math.sin(d.runCycle) * 2, -26, 12);
  ctx.quadraticCurveTo(-10, 28, 12, 32);
  ctx.closePath();
  ctx.fill();

  // Torso / Cuerpo
  ctx.beginPath();
  ctx.ellipse(18, 22, 16, 12, -0.15, 0, Math.PI * 2);
  ctx.fill();

  // Cuello y Cabeza robusta de T-Rex
  ctx.beginPath();
  ctx.moveTo(26, 14);
  ctx.lineTo(34, 4);
  ctx.lineTo(48, 6); // Hocico superior
  ctx.lineTo(48, 13); // Boca
  ctx.lineTo(38, 13);
  ctx.lineTo(44, 18); // Mandíbula inferior
  ctx.lineTo(32, 22);
  ctx.closePath();
  ctx.fill();

  // Dientes afilados
  ctx.fillStyle = '#ffffff';
  ctx.fillRect(40, 12, 2, 2);
  ctx.fillRect(44, 12, 2, 2);

  // Ojo de reptil ámbar
  ctx.fillStyle = '#ffaa00';
  ctx.beginPath();
  ctx.arc(38, 8, 2.5, 0, Math.PI * 2);
  ctx.fill();
  ctx.fillStyle = '#000';
  ctx.fillRect(38, 7.5, 1, 2); // Pupila vertical

  // Brazos cortos T-Rex
  ctx.strokeStyle = '#2e4222';
  ctx.lineWidth = 2.5;
  ctx.beginPath();
  ctx.moveTo(30, 23);
  ctx.lineTo(36, 27);
  ctx.lineTo(34, 30);
  ctx.stroke();

  // Animación de Patas Realistas
  const legOffset1 = d.grounded ? Math.sin(d.runCycle) * 12 : 6;
  const legOffset2 = d.grounded ? Math.sin(d.runCycle + Math.PI) * 12 : -4;

  ctx.strokeStyle = '#1e2b16';
  ctx.lineWidth = 4;
  ctx.lineCap = 'round';

  // Pata Trasera
  ctx.beginPath();
  ctx.moveTo(14, 26);
  ctx.lineTo(12 + legOffset2 * 0.4, 37);
  ctx.lineTo(10 + legOffset2, 46);
  ctx.stroke();

  // Pata Delantera
  ctx.strokeStyle = '#2b3d1f';
  ctx.beginPath();
  ctx.moveTo(22, 26);
  ctx.lineTo(20 + legOffset1 * 0.4, 37);
  ctx.lineTo(18 + legOffset1, 46);
  ctx.stroke();

  ctx.restore();
}

// DIBUJAR OBSTÁCULOS: ROCAS VOLCÁNICAS Y TRONCOS
function drawObstacle(obs) {
  ctx.save();
  if (obs.type === 'rock') {
    // Roca volcánica con vetas de magma brillante
    const rockGrad = ctx.createLinearGradient(obs.x, obs.y, obs.x + obs.width, obs.y + obs.height);
    rockGrad.addColorStop(0, '#423232');
    rockGrad.addColorStop(1, '#1a1414');
    ctx.fillStyle = rockGrad;
    
    ctx.beginPath();
    ctx.moveTo(obs.x + 4, obs.y + obs.height);
    ctx.lineTo(obs.x, obs.y + 10);
    ctx.lineTo(obs.x + obs.width * 0.4, obs.y);
    ctx.lineTo(obs.x + obs.width, obs.y + 8);
    ctx.lineTo(obs.x + obs.width - 2, obs.y + obs.height);
    ctx.closePath();
    ctx.fill();

    // Veta de lava
    ctx.strokeStyle = '#ff4d00';
    ctx.lineWidth = 1.5;
    ctx.beginPath();
    ctx.moveTo(obs.x + obs.width * 0.3, obs.y + 3);
    ctx.lineTo(obs.x + obs.width * 0.6, obs.y + obs.height * 0.7);
    ctx.stroke();
  } else {
    // Tronco fósil espinoso
    ctx.fillStyle = '#382313';
    ctx.fillRect(obs.x + 6, obs.y, obs.width - 12, obs.height);
    // Espinas
    ctx.fillStyle = '#61432c';
    ctx.beginPath();
    ctx.moveTo(obs.x + 6, obs.y + 8);
    ctx.lineTo(obs.x, obs.y + 4);
    ctx.lineTo(obs.x + 6, obs.y + 14);
    ctx.fill();
    ctx.beginPath();
    ctx.moveTo(obs.x + obs.width - 6, obs.y + 16);
    ctx.lineTo(obs.x + obs.width, obs.y + 12);
    ctx.lineTo(obs.x + obs.width - 6, obs.y + 22);
    ctx.fill();
  }
  ctx.restore();
}

function update() {
  frameCount++;
  dino.runCycle += 0.22;

  // Actualizar Parallax
  bgSkyOffset += 0.2;
  bgMountainsOffset += 0.6;
  bgHillsOffset += 1.4;
  groundOffset += gameSpeed;

  // Físicas T-Rex
  dino.vy += dino.gravity;
  dino.y += dino.vy;

  if (dino.y >= 174) {
    dino.y = 174;
    dino.vy = 0;
    dino.grounded = true;
    if (frameCount % 6 === 0) {
      createDust(dino.x + 10, dino.y + dino.height);
    }
  }

  // Actualizar partículas
  for (let i = particles.length - 1; i >= 0; i--) {
    const p = particles[i];
    p.x += p.vx;
    p.y += p.vy;
    p.alpha -= 0.03;
    if (p.alpha <= 0) particles.splice(i, 1);
  }

  // Generación de Obstáculos
  spawnTimer++;
  if (spawnTimer > Math.max(45, 95 - Math.floor(score / 70))) {
    if (Math.random() < 0.6) {
      const isRock = Math.random() > 0.4;
      obstacles.push({
        x: canvas.width + 20,
        y: isRock ? 190 : 182,
        width: isRock ? 28 : 22,
        height: isRock ? 32 : 40,
        type: isRock ? 'rock' : 'log'
      });
      spawnTimer = 0;
    }
  }

  // Procesar Obstáculos & Colisiones
  for (let i = obstacles.length - 1; i >= 0; i--) {
    let obs = obstacles[i];
    obs.x -= gameSpeed;

    // Caja de colisión reducida para precisión quirúrgica
    const hitPadding = 6;
    if (
      dino.x + hitPadding < obs.x + obs.width - hitPadding &&
      dino.x + dino.width - hitPadding > obs.x + hitPadding &&
      dino.y + hitPadding < obs.y + obs.height &&
      dino.y + dino.height > obs.y + hitPadding
    ) {
      gameOver = true;
      if (score > highScore) highScore = score;
      hiBadge.innerText = `HI: ${highScore.toString().padStart(5, '0')}`;
    }

    if (obs.x + obs.width < -20) {
      obstacles.splice(i, 1);
      score += 10;
      scoreBadge.innerText = `SCORE: ${score.toString().padStart(5, '0')}`;
      if (score % 100 === 0 && gameSpeed < 14) gameSpeed += 0.5;
    }
  }
}

function draw() {
  ctx.clearRect(0, 0, canvas.width, canvas.height);

  drawRealisticBackground();

  // Dibujar partículas
  particles.forEach(p => {
    ctx.fillStyle = `${p.color} ${p.alpha})`;
    ctx.beginPath();
    ctx.arc(p.x, p.y, p.size, 0, Math.PI * 2);
    ctx.fill();
  });

  // Dibujar Obstáculos
  obstacles.forEach(obs => drawObstacle(obs));

  // Dibujar Dinosaurio
  drawDino(dino);

  // Pantalla de Game Over Neumórfica
  if (gameOver) {
    ctx.fillStyle = "rgba(10, 7, 18, 0.75)";
    ctx.fillRect(0, 0, canvas.width, canvas.height);

    ctx.save();
    ctx.font = "800 24px 'Orbitron', monospace";
    ctx.fillStyle = "#ff3366";
    ctx.shadowColor = 'rgba(255, 51, 102, 0.7)';
    ctx.shadowBlur = 15;
    ctx.textAlign = "center";
    ctx.fillText("¡EXTINCIÓN!", canvas.width / 2, canvas.height / 2 - 10);

    ctx.font = "600 13px 'Inter', sans-serif";
    ctx.fillStyle = "#ffffff";
    ctx.shadowBlur = 0;
    ctx.fillText("Presiona ESPACIO o haz clic para revivir", canvas.width / 2, canvas.height / 2 + 22);
    ctx.restore();
  }
}

function loop() {
  if (!gameOver) {
    update();
    draw();
    requestAnimationFrame(loop);
  } else {
    draw();
  }
}

loop();
</script>
</body>
</html>
"""

components.html(game_html, height=340)
