from flask import Flask, render_template_string

app = Flask(__name__)

HTML_PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Progress Bar UI</title>
  <style>
    body {
      font-family: Arial, sans-serif;
      background: linear-gradient(135deg, #1e3c72, #2a5298);
      color: #fff;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      height: 100vh;
      margin: 0;
    }

    h1 {
      font-size: 2.5rem;
      margin-bottom: 20px;
      text-shadow: 0px 0px 10px rgba(0,0,0,0.5);
    }

    .progress-container {
      width: 80%;
      max-width: 600px;
      background-color: rgba(255, 255, 255, 0.2);
      border-radius: 30px;
      overflow: hidden;
      box-shadow: 0px 4px 20px rgba(0,0,0,0.3);
    }

    .progress-bar {
      height: 40px;
      width: 0;
      background: linear-gradient(90deg, #00c6ff, #0072ff);
      text-align: center;
      line-height: 40px;
      color: #fff;
      font-weight: bold;
      font-size: 18px;
      transition: width 0.2s ease-in-out;
    }

    .btn {
      margin-top: 30px;
      padding: 12px 25px;
      font-size: 16px;
      font-weight: bold;
      border: none;
      border-radius: 25px;
      background: linear-gradient(90deg, #ff512f, #dd2476);
      color: white;
      cursor: pointer;
      box-shadow: 0px 4px 15px rgba(0,0,0,0.4);
      transition: 0.3s;
    }

    .btn:hover {
      transform: scale(1.05);
      background: linear-gradient(90deg, #ff9966, #ff5e62);
    }

    footer {
      position: absolute;
      bottom: 15px;
      font-size: 14px;
      opacity: 0.8;
    }
  </style>
</head>
<body>

  <h1>🚀 Stylish Progress Bar</h1>

  <div class="progress-container">
    <div class="progress-bar" id="progress">0%</div>
  </div>

  <button class="btn" onclick="startProgress()">Start</button>

  <footer>Made with ❤️ in Python + Flask</footer>

  <script>
    function startProgress() {
      let elem = document.getElementById("progress");
      let width = 0;
      let id = setInterval(frame, 50);
      function frame() {
        if (width >= 100) {
          clearInterval(id);
          elem.innerText = "✅ Done!";
        } else {
          width++;
          elem.style.width = width + "%";
          elem.innerText = width + "%";
        }
      }
    }
  </script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML_PAGE)

if __name__ == "__main__":
    app.run(debug=True)
