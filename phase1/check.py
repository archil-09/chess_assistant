import torch
import chess
from features import board_to_features
from make_data import material_score

w = torch.tensor([1, 3, 3, 5, 9, 0, -1, -3, -3, -5, -9, 0], dtype=torch.float32)
w = w.repeat_interleave(64)

b = chess.Board()
print("start:      ", (board_to_features(b) @ w).item(), material_score(b))

b.remove_piece_at(chess.D1)
print("no W queen: ", (board_to_features(b) @ w).item(), material_score(b))


import chess
from features import board_to_features

x = board_to_features(chess.Board())
print(x.reshape(12, 64).sum(dim=1))