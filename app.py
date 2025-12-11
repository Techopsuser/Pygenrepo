from flask import Flask, render_template_string
 
app = Flask(__name__)
 
@app.route("/")
def home():
    html = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>VMSS Flask App</title>
 
        <style>
            @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');
 
            body {
                margin: 0;
                padding: 0;
                font-family: "Inter", sans-serif;
                height: 100vh;
                background: linear-gradient(135deg, #0D0F21, #1A237E);
                display: flex;
                justify-content: center;
                align-items: center;
                color: white;
                overflow: hidden;
            }
 
            .card {
                text-align: center;
                padding: 50px 70px;
                background: rgba(255, 255, 255, 0.05);
                border-radius: 18px;
                backdrop-filter: blur(12px);
                box-shadow: 0 8px 25px rgba(0, 0, 0, 0.4);
                animation: fadeIn 1.5s ease;
                border: 1px solid rgba(255,255,255,0.08);
            }
 
            h1 {
                font-size: 48px;
                font-weight: 700;
                margin-bottom: 12px;
                background: linear-gradient(to right, #8E2DE2, #4A00E0);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
            }
 
            p {
                font-size: 18px;
                opacity: 0.85;
                margin-bottom: 25px;
            }
 
            .btn {
                padding: 14px 35px;
                font-size: 17px;
                font-weight: 600;
                border-radius: 30px;
                border: none;
                cursor: pointer;
                background: linear-gradient(90deg, #4A00E0, #8E2DE2);
                color: white;
                transition: 0.3s ease;
                box-shadow: 0 5px 20px rgba(142,45,226,0.4);
            }
 
            .btn:hover {
                transform: scale(1.05);
                box-shadow: 0 5px 25px rgba(142,45,226,0.6);
            }
 
            /* Soft motion background shapes */
            .blob {
                position: absolute;
                border-radius: 50%;
                filter: blur(80px);
                opacity: 0.35;
                animation: move 12s infinite alternate ease-in-out;
            }
 
            .b1 { width: 350px; height: 350px; background: #4A00E0; top: -10%; left: -5%; }
            .b2 { width: 300px; height: 300px; background: #8E2DE2; bottom: -15%; right: -5%; }
 
            @keyframes move {
                0% { transform: translate(0, 0); }
                100% { transform: translate(40px, -40px); }
            }
 
            @keyframes fadeIn {
                from { opacity: 0; transform: translateY(20px); }
                to { opacity: 1; transform: translateY(0); }
            }
</style>
</head>
 
    <body>
 
        <!-- Background glowing shapes -->
<div class="blob b1"></div>
<div class="blob b2"></div>
 
        <div class="card">
<h1>VMSS Flask App</h1>
<p>Your application is successfully deployed and running.</p>
<button class="btn">Get Started</button>
</div>
 
    </body>
</html>
    """
    return render_template_string(html)
 
 
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)