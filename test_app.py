from app import app 
from greeting import create_greeting
import random
def test_home(): 
    r = app.test_client().get('/') 
    assert r.status_code == 500
    assert r.get_data(as_text=True) == 'Hello from my branch!'

def test_create_greeting():
    assert create_greeting('Python') == 'Hello from Python!'
    