"""
Simple Python Web Application
A basic Flask web app with multiple endpoints
"""

from flask import Flask, jsonify, render_template_string
from datetime import datetime

app = Flask(__name__)

# HTML template for the home page
HOME_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Simple Python App</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            max-width: 800px;
            margin: 50px auto;
            padding: 20px;
            background-color: #f5f5f5;
        }
        .container {
            background-color: white;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }
        h1 {
            color: #333;
        }
        .endpoint {
            background-color: #e8f4f8;
            padding: 10px;
            margin: 10px 0;
            border-left: 4px solid #2196F3;
        }
        a {
            color: #2196F3;
            text-decoration: none;
        }
        a:hover {
            text-decoration: underline;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>Welcome to Simple Python App!</h1>
        <p>This is a basic Flask web application with several endpoints:</p>

        <div class="endpoint">
            <strong>GET /</strong> - This home page
        </div>

        <div class="endpoint">
            <strong>GET <a href="/api/hello">/api/hello</a></strong> - Returns a JSON greeting
        </div>

        <div class="endpoint">
            <strong>GET <a href="/api/time">/api/time</a></strong> - Returns current server time
        </div>

        <div class="endpoint">
            <strong>GET <a href="/api/status">/api/status</a></strong> - Returns application status
        </div>

        <div class="endpoint">
            <strong>GET <a href="/health">/health</a></strong> - Health check endpoint
        </div>
    </div>
</body>
</html>
"""

@app.route('/')
def home():
    """Home page with app information"""
    return render_template_string(HOME_TEMPLATE)

@app.route('/api/hello')
def hello():
    """Simple greeting endpoint"""
    return jsonify({
        'message': 'Hello from Python!',
        'status': 'success',
        'timestamp': datetime.now().isoformat()
    })

@app.route('/api/time')
def get_time():
    """Returns current server time"""
    now = datetime.now()
    return jsonify({
        'current_time': now.isoformat(),
        'unix_timestamp': now.timestamp(),
        'formatted': now.strftime('%Y-%m-%d %H:%M:%S')
    })

@app.route('/api/status')
def status():
    """Application status endpoint"""
    return jsonify({
        'status': 'running',
        'app_name': 'Simple Python App',
        'version': '1.0.0',
        'uptime': 'online'
    })

@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({'status': 'healthy'}), 200

if __name__ == '__main__':
    # Run the app on all interfaces, port 8080
    app.run(host='0.0.0.0', port=8080, debug=True)
