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
    return score

def make_data(n=30000):
    X, y = [], []
    while len(X) < n:
        board = chess.Board()
        if len(X) % 500 == 0:
            print("made", len(X), "samples", flush=True)
        for _ in range(random.randint(0, 80)):      # random stopping point
            if board.is_game_over():
                break
            board.push(random.choice(list(board.legal_moves)))

        # randomly remove some pieces (never the kings)
        for square, piece in list(board.piece_map().items()):
            if piece.piece_type != chess.KING and random.random() < 0.15:
                board.remove_piece_at(square)

        X.append(board_to_features(board))
        y.append(material_score(board))
    torch.save((X, y), "data.pt")
    return torch.stack(X), torch.tensor(y, dtype=torch.float32).unsqueeze(1)


if __name__ == "__main__":
    X, y = make_data(100)
    print(X.shape, y.shape)