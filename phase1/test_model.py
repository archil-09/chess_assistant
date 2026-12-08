import chess
import torch
from neural_network import ChessNet
from features import board_to_features

model = ChessNet()
model.load_state_dict(torch.load("chess_model.pt"))
model.eval()

def score(board):
    with torch.no_grad():
        return model(board_to_features(board)).item()

board = chess.Board()
print("Start position:", score(board))        # should be close to 0

board.remove_piece_at(chess.D1)               # remove White's queen
print("White without queen:", score(board))   # should be about -0.9

board = chess.Board()
board.remove_piece_at(chess.D8)               # remove Black's queen
print("Black without queen:", score(board))   # should be about +0.9