import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="T-Rex Runner", page_icon="🦖", layout="centered")

st.title("🦖 Dino Runner en Streamlit")
st.caption("Presiona **ESPACIO** o **Toca la pantalla** para saltar.")

# Componente autónomo en HTML5 / JavaScript (60 FPS)
dino_game_html = """
<!DOCTYPE html>
<html>
<head>
  <style>
    body {
      margin: 0;
      padding: 0;
      display: flex;
      justify-content: center;
      align-items: center;
      background-color: transparent;
      font-family: monospace;
      user-select: none;
    }
    canvas {
      border-bottom: 2px solid #535353;
      background: #f7f7f7;
      border-radius: 4px;
      cursor: pointer;
    }
  </style>
</head>
<body>
  <canvas id="gameCanvas" width="600" height="200"></canvas>

  <script>
    const canvas = document.getElementById("gameCanvas");
    const ctx = canvas.getContext("2d");

    let score = 0;
    let highScore = 0;
    let gameOver = false;
    let gameSpeed = 5;

    const dino = {
      x: 50,
      y: 150,
      width: 20,
      height: 30,
      vy: 0,
      gravity: 0.6,
      jumpForce: -10,
      grounded: true
    };

    let obstacles = [];
    let spawnTimer = 0;

    function resetGame() {
      score = 0;
      gameSpeed = 5;
      gameOver = false;
      dino.y = 150;
      dino.vy = 0;
      dino.grounded = true;
      obstacles = [];
      spawnTimer = 0;
      loop();
    }

    function jump() {
      if (gameOver) {
        resetGame();
      } else if (dino.grounded) {
        dino.vy = dino.jumpForce;
        dino.grounded = false;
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

    function update() {
      // Física Dino
      dino.vy += dino.gravity;
      dino.y += dino.vy;

      if (dino.y >= 150) {
        dino.y = 150;
        dino.vy = 0;
        dino.grounded = true;
      }

      // Obstáculos
      spawnTimer++;
      if (spawnTimer > Math.max(50, 100 - Math.floor(score / 50))) {
        if (Math.random() < 0.6) {
          obstacles.push({
            x: canvas.width,
            y: 155,
            width: 15,
            height: 25
          });
          spawnTimer = 0;
        }
      }

      for (let i = obstacles.length - 1; i >= 0; i--) {
        let obs = obstacles[i];
        obs.x -= gameSpeed;

        // Detección de Colisión (AABB)
        if (
          dino.x < obs.x + obs.width &&
          dino.x + dino.width > obs.x &&
          dino.y < obs.y + obs.height &&
          dino.y + dino.height > obs.y
        ) {
          gameOver = true;
          if (score > highScore) highScore = score;
        }

        if (obs.x + obs.width < 0) {
          obstacles.splice(i, 1);
          score += 10;
          if (score % 100 === 0) gameSpeed += 0.5;
        }
      }
    }

    function draw() {
      ctx.clearRect(0, 0, canvas.width, canvas.height);

      // Dibujar Dino (vectorial simple)
      ctx.fillStyle = "#535353";
      ctx.fillRect(dino.x, dino.y, dino.width, dino.height);
      ctx.fillRect(dino.x + 12, dino.y + 4, 12, 10); // Cabeza

      // Dibujar Obstáculos (Cactus)
      ctx.fillStyle = "#2e7d32";
      obstacles.forEach(obs => {
        ctx.fillRect(obs.x, obs.y, obs.width, obs.height);
      });

      // Marcador
      ctx.fillStyle = "#333";
      ctx.font = "14px monospace";
      ctx.fillText(`SCORE: ${score.toString().padStart(5, '0')}  HI: ${highScore.toString().padStart(5, '0')}`, 400, 25);

      if (gameOver) {
        ctx.fillStyle = "#d32f2f";
        ctx.font = "20px monospace";
        ctx.textAlign = "center";
        ctx.fillText("G A M E   O V E R", canvas.width / 2, canvas.height / 2);
        ctx.font = "12px monospace";
        ctx.fillStyle = "#666";
        ctx.fillText("Presiona ESPACIO o haz clic para reiniciar", canvas.width / 2, canvas.height / 2 + 25);
        ctx.textAlign = "start";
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

components.html(dino_game_html, height=240)
