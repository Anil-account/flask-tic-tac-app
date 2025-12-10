from flask import Flask, render_template, request, jsonify


app = Flask(__name__)


# Game state (simple in-memory store for demo)
# board: list of 9 items: '', 'X', or 'O'
# turn: 'X' or 'O'
# winner: None, 'X', 'O', or 'Draw'
state = {
'board': [''] * 9,
'turn': 'X',
'winner': None
}


WIN_COMBOS = [
(0,1,2), (3,4,5), (6,7,8),
(0,3,6), (1,4,7), (2,5,8),
(0,4,8), (2,4,6)
]




def check_winner(board):
    for a,b,c in WIN_COMBOS:
        if board[a] and board[a] == board[b] == board[c]:
            return board[a]
    if all(cell for cell in board):
        return 'Draw'
    return None


@app.route('/')
def index():
    return render_template('index.html', state=state)


@app.route('/move', methods=['POST'])
def move():
    if state['winner']:
        return jsonify(state)
    data = request.get_json()
    idx = int(data.get('idx'))


    if idx < 0 or idx > 8:
        return jsonify({'error': 'invalid index'}), 400


    if state['board'][idx] != '':
        return jsonify(state)


    state['board'][idx] = state['turn']
    state['winner'] = check_winner(state['board'])
    if not state['winner']:
        state['turn'] = 'O' if state['turn'] == 'X' else 'X'
    return jsonify(state)


@app.route('/reset', methods=['POST'])
def reset():
    state['board'] = [''] * 9
    state['turn'] = 'X'
    state['winner'] = None
    return jsonify(state)


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5002, debug=True)
