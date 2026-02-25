from flask import Flask, render_template_string, send_from_directory
import os

app = Flask(__name__)

# O HTML agora procura os arquivos na mesma pasta que o app.py
HTML_CONTENT = """
<!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Los Angeles Sunset</title>
    <style>
        body {
            margin: 0;
            overflow: hidden;
            background: url('/image_a4892f.jpg') no-repeat center center fixed;
            background-size: cover;
            height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
        }
        #heart-btn {
            background: #ff3366;
            color: white;
            border: none;
            padding: 20px 40px;
            font-size: 24px;
            font-weight: bold;
            border-radius: 50px;
            cursor: pointer;
            box-shadow: 0 0 30px rgba(255, 51, 102, 0.8);
            z-index: 10;
        }
        .cat-container {
            position: absolute;
            bottom: 20px;
            left: 50px;
            cursor: pointer;
            z-index: 5;
        }
        .cat-container img { width: 200px; border-radius: 10px; }
        canvas { position: absolute; top: 0; left: 0; pointer-events: none; z-index: 8; }
    </style>
</head>
<body>
    <button id="heart-btn">❤️ CLIQUE AQUI!</button>
    <div class="cat-container" id="cat-click">
        <img src="/image_a488f0.jpg" alt="Gatinho">
    </div>

    <audio id="meow-sound">
        <source src="/gato-miando-panico-na-tv-sound-effects-efeito-sonoro.mp3" type="audio/mpeg">
    </audio>

    <canvas id="fireworksCanvas"></canvas>

    <script>
        const btn = document.getElementById('heart-btn');
        const cat = document.getElementById('cat-click');
        const sound = document.getElementById('meow-sound');
        const canvas = document.getElementById('fireworksCanvas');
        const ctx = canvas.getContext('2d');
        canvas.width = window.innerWidth;
        canvas.height = window.innerHeight;

        cat.addEventListener('click', () => {
            sound.currentTime = 0;
            sound.play();
        });

        btn.addEventListener('click', () => {
            let rocketY = canvas.height;
            const rocketX = canvas.width / 2;
            const animation = setInterval(() => {
                ctx.clearRect(0, 0, canvas.width, canvas.height);
                rocketY -= 12;
                ctx.fillStyle = "white";
                ctx.beginPath();
                ctx.arc(rocketX, rocketY, 4, 0, Math.PI * 2);
                ctx.fill();
                if (rocketY < canvas.height * 0.25) {
                    clearInterval(animation);
                    explodeHeart(rocketX, rocketY);
                }
            }, 10);
        });

        function explodeHeart(x, y) {
            ctx.clearRect(0, 0, canvas.width, canvas.height);
            for (let i = 0; i < 60; i++) {
                const angle = (i / 60) * Math.PI * 2;
                const dx = 16 * Math.pow(Math.sin(angle), 3);
                const dy = -(13 * Math.cos(angle) - 5 * Math.cos(2 * angle) - 2 * Math.cos(3 * angle) - Math.cos(4 * angle));
                ctx.fillStyle = "#ff3366";
                ctx.beginPath();
                ctx.arc(x + dx * 10, y + dy * 10, 5, 0, Math.PI * 2);
                ctx.fill();
            }
            setTimeout(() => ctx.clearRect(0, 0, canvas.width, canvas.height), 3000);
        }
    </script>
</body>
</html>
"""

# ESSA PARTE É IMPORTANTE: Ela permite que o Flask ache arquivos soltos
@app.route('/<path:filename>')
def custom_static(filename):
    return send_from_directory(os.getcwd(), filename)

@app.route('/')
def index():
    return render_template_string(HTML_CONTENT)

if __name__ == '__main__':
    app.run(debug=True)
