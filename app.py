<!DOCTYPE html>
<html lang="zh-TW">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>三跑道跑酷小遊戲</title>
  <style>
    body {
      margin: 0;
      display: flex;
      flex-direction: column;
      justify-content: center;
      align-items: center;
      height: 100vh;
      background-color: #0d1117;
      color: #ffffff;
      font-family: Arial, sans-serif;
    }
    h2 { margin-bottom: 10px; }
    p { margin-top: 0; color: #8b949e; font-size: 14px; }
    canvas {
      border: 2px solid #30363d;
      border-radius: 10px;
      background-color: #161b22;
      box-shadow: 0 8px 24px rgba(0,0,0,0.5);
    }
  </style>
</head>
<body>
  <h2>🏃‍♂️ 三跑道跑酷小遊戲</h2>
  <p>操作方式：← → 或 A/D 切換跑道 ｜ ↑ / W / 空白鍵 跳躍 ｜ R 重新開始</p>
  <canvas id="gameCanvas" width="420" height="620"></canvas>

  <script>
    const canvas = document.getElementById("gameCanvas");
    const ctx = canvas.getContext("2d");

    const LANES =;
    let laneIndex = 1;
    let player = {
      x: LANES[1] - 22,
      y: 500,
      width: 44,
      height: 44,
      isJumping: false,
      jumpTimer: 0
    };

    let obstacles = [];
    let coins = [];
    let score = 0;
    let coinCount = 0;
    let baseSpeed = 5;
    let spawnTimer = 0;
    let gameOver = false;

    window.addEventListener("keydown", function(e) {
      if (["ArrowUp", "ArrowDown", "ArrowLeft", "ArrowRight", "Space"].includes(e.code)) {
        e.preventDefault();
      }
      if (!gameOver) {
        if ((e.key === "ArrowLeft" || e.key === "a" || e.key === "A") && laneIndex > 0) {
          laneIndex--;
        } else if ((e.key === "ArrowRight" || e.key === "d" || e.key === "D") && laneIndex < 2) {
          laneIndex++;
        } else if ((e.key === "ArrowUp" || e.key === "w" || e.key === "W" || e.code === "Space") && !player.isJumping) {
          player.isJumping = true;
          player.jumpTimer = 35;
        }
      } else {
        if (e.key === "r" || e.key === "R") {
          resetGame();
        }
      }
    });

    function resetGame() {
      laneIndex = 1;
      player.x = LANES[1] - 22;
      player.isJumping = false;
      obstacles = [];
      coins = [];
      score = 0;
      coinCount = 0;
      spawnTimer = 0;
      gameOver = false;
    }

    function checkCollision(rect1, rect2) {
      return (
        rect1.x < rect2.x + rect2.width &&
        rect1.x + rect1.width > rect2.x &&
        rect1.y < rect2.y + rect2.height &&
        rect1.y + rect1.height > rect2.y
      );
    }

    function update() {
      if (gameOver) return;

      let targetX = LANES[laneIndex] - player.width / 2;
      player.x += (targetX - player.x) * 0.25;

      if (player.isJumping) {
        player.jumpTimer--;
        if (player.jumpTimer <= 0) {
          player.isJumping = false;
        }
      }

      score++;
      let currentSpeed = baseSpeed + Math.floor(score / 500);

      spawnTimer++;
      if (spawnTimer >= 45) {
        spawnTimer = 0;
        let randLane = Math.floor(Math.random() * 3);
        if (Math.random() < 0.7) {
          obstacles.push({
            x: LANES[randLane] - 28,
            y: -40,
            width: 56,
            height: 36,
            speed: currentSpeed
          });
        } else {
          coins.push({
            x: LANES[randLane] - 12,
            y: -40,
            width: 24,
            height: 24,
            speed: currentSpeed
          });
        }
      }

      for (let i = obstacles.length - 1; i >= 0; i--) {
        let obs = obstacles[i];
        obs.y += obs.speed;
        if (obs.y > canvas.height) {
          obstacles.splice(i, 1);
        } else if (checkCollision(player, obs) && !player.isJumping) {
          gameOver = true;
        }
      }

      for (let i = coins.length - 1; i >= 0; i--) {
        let c = coins[i];
        c.y += c.speed;
        if (c.y > canvas.height) {
          coins.splice(i, 1);
        } else if (checkCollision(player, c)) {
          coinCount++;
          score += 50;
          coins.splice(i, 1);
        }
      }
    }

    function draw() {
      ctx.clearRect(0, 0, canvas.width, canvas.height);

      ctx.strokeStyle = "#30363d";
      ctx.lineWidth = 2;
      LANES.forEach(lx => {
        ctx.beginPath();
        ctx.moveTo(lx, 0);
        ctx.lineTo(lx, canvas.height);
        ctx.stroke();
      });

      ctx.fillStyle = "#FFD700";
      coins.forEach(c => {
        ctx.beginPath();
        ctx.arc(c.x + 12, c.y + 12, 12, 0, Math.PI * 2);
        ctx.fill();
      });

      ctx.fillStyle = "#f85149";
      obstacles.forEach(obs => {
        ctx.fillRect(obs.x, obs.y, obs.width, obs.height);
      });

      let offset = player.isJumping ? 10 : 0;
      ctx.fillStyle = player.isJumping ? "#3fb950" : "#58a6ff";
      ctx.fillRect(
        player.x - offset / 2,
        player.y - offset / 2,
        player.width + offset,
        player.height + offset
      );

      ctx.fillStyle = "#FFFFFF";
      ctx.font = "bold 20px Arial";
      ctx.fillText("Score: " + score, 15, 30);
      ctx.fillStyle = "#FFD700";
      ctx.fillText("Coins: " + coinCount, 15, 58);

      if (gameOver) {
        ctx.fillStyle = "rgba(0, 0, 0, 0.75)";
        ctx.fillRect(0, 0, canvas.width, canvas.height);
        ctx.fillStyle = "#f85149";
        ctx.font = "bold 36px Arial";
        ctx.textAlign = "center";
        ctx.fillText("GAME OVER", canvas.width / 2, canvas.height / 2 - 20);
        ctx.fillStyle = "#FFFFFF";
        ctx.font = "18px Arial";
        ctx.fillText("Press 'R' to Restart", canvas.width / 2, canvas.height / 2 + 20);
        ctx.textAlign = "left";
      }
    }

    function gameLoop() {
      update();
      draw();
      requestAnimationFrame(gameLoop);
    }

    gameLoop();
  </script>
</body>
</html>
