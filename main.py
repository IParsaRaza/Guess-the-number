
from flask import Flask, render_template, request, session, redirect, url_for
import random
import os

app = Flask(__name__)
app.secret_key = os.urandom(24)

@app.route('/')
def index():
    if 'game_state' not in session:
        session['game_state'] = {
            'streak': 0,
            'total_points': 0,
            'secret_number': random.randint(1, 100),
            'attempts': 0,
            'message': '',
            'game_over': False
        }
    return render_template('index.html', game_state=session['game_state'])

@app.route('/guess', methods=['POST'])
def guess():
    game_state = session['game_state']
    
    if game_state['game_over']:
        return redirect(url_for('index'))
    
    try:
        guess = int(request.form['guess'])
        game_state['attempts'] += 1
        
        if guess < game_state['secret_number']:
            game_state['message'] = f"Too low! Try again. (Attempt {game_state['attempts']})"
        elif guess > game_state['secret_number']:
            game_state['message'] = f"Too high! Try again. (Attempt {game_state['attempts']})"
        else:
            points = max(100 - (game_state['attempts'] - 1) * 10, 0)
            game_state['total_points'] += points
            game_state['streak'] += 1
            game_state['message'] = f"Congratulations! You guessed {game_state['secret_number']} in {game_state['attempts']} attempts! You earned {points} points."
            game_state['game_over'] = True
            
    except ValueError:
        game_state['message'] = "Please enter a valid number!"
    
    session['game_state'] = game_state
    return redirect(url_for('index'))

@app.route('/new_game')
def new_game():
    game_state = session['game_state']
    game_state['secret_number'] = random.randint(1, 100)
    game_state['attempts'] = 0
    game_state['message'] = 'New game started! Guess a number between 1 and 100.'
    game_state['game_over'] = False
    session['game_state'] = game_state
    return redirect(url_for('index'))

@app.route('/reset')
def reset():
    session.clear()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
