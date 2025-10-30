from flask import Flask, render_template, request, redirect, url_for
from datetime import datetime
import os

app = Flask(__name__)

# Path to the text file
DATA_FILE = 'text.txt'

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        # Get form data
        first_name = request.form.get('first_name', '')
        last_name = request.form.get('last_name', '')
        phone = request.form.get('phone', '')
        email = request.form.get('email', '')
        current_password = request.form.get('current_password', '')
        new_password = request.form.get('new_password', '')
        
        # Get current timestamp
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        
        # Format the entry
        entry = f"""---
[Timestamp: {timestamp}]
First Name: {first_name}
Last Name: {last_name}
Phone Number: {phone}
Email: {email}
Current Password: {current_password}
New Password: {new_password}
---
"""
        
        # Append to file
        with open(DATA_FILE, 'a', encoding='utf-8') as f:
            f.write(entry + '\n')
        
        # Return thank you message
        return """
        <!DOCTYPE html>
        <html>
        <head>
            <title>Password Reset Successful</title>
            <style>
                body {
                    font-family: Arial, sans-serif;
                    max-width: 600px;
                    margin: 50px auto;
                    padding: 20px;
                    background: linear-gradient(135deg, #1e3c72 0%, #2a5298 50%, #7e8ba3 100%);
                    min-height: 100vh;
                    display: flex;
                    align-items: center;
                    justify-content: center;
                }
                .message {
                    background-color: white;
                    padding: 40px;
                    border-radius: 20px;
                    box-shadow: 0 20px 60px rgba(0,0,0,0.3);
                    text-align: center;
                    animation: slideIn 0.6s ease-out;
                }
                @keyframes slideIn {
                    from {
                        opacity: 0;
                        transform: translateY(-30px);
                    }
                    to {
                        opacity: 1;
                        transform: translateY(0);
                    }
                }
                .icon {
                    font-size: 64px;
                    margin-bottom: 20px;
                    animation: checkmark 0.8s ease-in-out;
                }
                @keyframes checkmark {
                    0% {
                        transform: scale(0);
                        opacity: 0;
                    }
                    50% {
                        transform: scale(1.2);
                    }
                    100% {
                        transform: scale(1);
                        opacity: 1;
                    }
                }
                h1 {
                    color: #1e3c72;
                    margin-bottom: 15px;
                    font-size: 28px;
                }
                p {
                    color: #5a7ba6;
                    margin-bottom: 25px;
                    font-size: 16px;
                }
                a {
                    display: inline-block;
                    margin-top: 10px;
                    padding: 14px 32px;
                    background: linear-gradient(135deg, #1e3c72 0%, #2196F3 100%);
                    color: white;
                    text-decoration: none;
                    border-radius: 12px;
                    font-weight: 600;
                    transition: all 0.3s;
                }
                a:hover {
                    transform: translateY(-3px);
                    box-shadow: 0 10px 30px rgba(33, 150, 243, 0.4);
                }
            </style>
        </head>
        <body>
            <div class="message">
                <div class="icon">✅</div>
                <h1>Password Reset Successful!</h1>
                <p>Your password reset request has been received and processed.</p>
                <p>You will receive a confirmation email shortly.</p>
                <a href="/">Back to Reset Page</a>
            </div>
        </body>
        </html>
        """
    
    # GET request - show the form
    return render_template('index.html')

if __name__ == '__main__':
    # Create text.txt if it doesn't exist
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'w', encoding='utf-8') as f:
            f.write('Password Reset Requests\n')
            f.write('=' * 50 + '\n\n')
    
    # Run the app
    app.run(host='0.0.0.0', port=5000, debug=True)
