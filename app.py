from flask import Flask 
import os 
from greeting import create_greeting
app = Flask(__name__) 
@app.route('/') 
def home(): 
    return create_greeting('my branch') 
if __name__ == '__main__': 
    app.run(host='0.0.0.0', port=int(os.getenv('PORT', 5000)))