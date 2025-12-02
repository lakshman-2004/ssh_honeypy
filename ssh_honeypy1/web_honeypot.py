# Libraries 
import logging
from logging.handlers import RotatingFileHandler
from flask  import Flask, render_template, request, redirect, url_for
# Logging Format 
logging_format = logging.Formatter('%(asctime)s - %(message)s')

# HTTP Logger 
Funnel_logger = logging.getLogger('HTTP Logger')
Funnel_logger.setLevel(logging.INFO)
Funnel_handler = RotatingFileHandler('http_audits.log', maxBytes=2000, backupCount=5)
Funnel_handler.setFormatter(logging_format)
Funnel_logger.addHandler(Funnel_handler)

# Baseline honeypot 

def web_hoenypot(input_username="admin", input_password="password"):
    
    app = Flask(__name__)

    @app.route('/')

    def index():
        return render_template('wp_admin.html')
    
    @app.route('/wp-admin-login', methods=['POST'])

    def login():
        username = request.form['username']
        password = request.form['password']

        ip_address = request.remote_addr
        Funnel_logger.info(f'client with IP Address {ip_address} entered\n Username: {username}, Password: {password}')

        if username == input_username and password == input_password:
            return 'DEEPBOODAH!'
        else:
            return "Invalid username or password. Try Again."
        
    return app

def run_web_honeypot(port=5000, input_username="admin", input_password="password"):
    run_web_honeypot_app = web_hoenypot(input_username, input_password)
    run_web_honeypot_app.run(debug=True, port=port, host="0.0.0.0")

    return run_web_honeypot_app