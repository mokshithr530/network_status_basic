import socket
import psutil
from flask import*
from ping3 import*

app = Flask(__name__)

def fetchip():
    hostname = socket.gethostname()
    ip = socket.gethostbyname(hostname)
    return ip

def fetchping():
    try:
        response = ping('google.com')
        if response:
            return round(response * 1000, 2)
        return "Timeout"
    except:
        return "Error"

def fetchconnections():
    connections = psutil.net_connections()
    return len(connections)

def fetchpacketloss():
    try:
        loss = 0
        for i in range(5):
            if not ping("google.com"):
                loss += 1
        return f"{(loss/5)*100}%"
    except:
        return "Error"

@app.route('/')
def index():
    return render_template("web.html")

@app.route('/stats')
def stats():
    data = {
        "ip": fetchip(),
        "ping": fetchping(),
        "connections": fetchconnections(),
        "packet_loss": fetchpacketloss()
    }
    return jsonify(data)

if __name__ == '__main__':
    app.run(debug=True)