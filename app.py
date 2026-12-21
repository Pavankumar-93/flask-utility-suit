from flask import Flask, render_template_string

app = Flask(__name__)

# HTML + CSS template for the welcome page
WELCOME_PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Welcome</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            margin: 0;
            text-align: center;
        }
        .container {
            background: rgba(255, 255, 255, 0.1);
            padding: 40px 50px;
            border-radius: 12px;
            backdrop-filter: blur(10px);
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.2);
            max-width: 450px;
        }
        h1 {
            margin-top: 0;
            font-size: 2.5rem;
        }
        p {
            font-size: 1.1rem;
            line-height: 1.5;
            margin-bottom: 30px;
        }
        .btn {
            display: inline-block;
            padding: 12px 28px;
            background-color: #ffffff;
            color: #764ba2;
            text-decoration: none;
            font-weight: bold;
            border-radius: 25px;
            transition: transform 0.2s, box-shadow 0.2s;
        }
        .btn:hover {
            transform: translateY(-2px);
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.2);
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>Welcome!</h1>
        <p>Your Python application is up and running. Customize this page to fit your project.</p>
        <a href="/home" class="btn">Get Started</a>
    </div>
</body>
</html>
"""

@app.route("/")
def welcome():
    return render_template_string(WELCOME_PAGE)

@app.route("/home")
def home():
    return "<h1>Main App Page</h1><p>You clicked Get Started!</p>"

if __name__ == "__main__":
    app.run(debug=True)
