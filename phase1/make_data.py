import chess
import random
import torch
from features import board_to_features

VALUES = {chess.PAWN: 1, chess.KNIGHT: 3, chess.BISHOP: 3,
          chess.ROOK: 5, chess.QUEEN: 9, chess.KING: 0}

def material_score(board):
    score = 0
    for piece in board.piece_map().values():
        value = VALUES[piece.piece_type]
        if piece.color == chess.WHITE:
            score += value
        else:
            score -= value
    return score / 10          # keep numbers small


def make_data(n=5000):
    X,y=[],[]
    while len(X)<n:
       board=chess.Board()
       for i in range(5,60):
           if board.is_game_over():
               break
           else:
               board.push(random.choice(list(board.legal_moves)))
           X.append(board_to_features(board))
           y.append(material_score(board))
       return torch.stack(X),torch.tensor(y).unsqueeze(1)


