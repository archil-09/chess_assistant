import chess
import random

board = chess.Board()



while not board.is_game_over():
    if board.turn == chess.WHITE:
        moves = list(board.legal_moves)
        move = random.choice(moves)
        board.push(move)
    else:
        moves = list(board.legal_moves)
        move = random.choice(moves)
        board.push(move)

print(board.result())
print(board)