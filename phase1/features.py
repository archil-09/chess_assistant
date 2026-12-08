import chess
import torch

def board_to_features(board):
    x=torch.zeros(768)  #why 768 initially 12 * 64 blocks
    for square , piece in board.piece_map().items():
        piece_number = piece.piece_type-1
        if piece_number == chess.BLACK:
            piece_number +=6

        x[piece_number*64+square] = 1
    return x

if __name__ == "__main__":
    board = chess.Board()
    x = board_to_features(board)
    print(x.shape)       # should print torch.Size([768])
    print(int(x.sum()))