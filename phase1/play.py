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

def best_move(board):
    best, best_score = None, None
    for move in board.legal_moves:
        board.push(move)

        # score after the opponent's best reply
        if board.is_game_over():
            worst = score(board)
        else:
            replies = []
            for reply in board.legal_moves:
                board.push(reply)
                replies.append(score(board))
                board.pop()
            # after my move it is the opponent's turn
            worst = min(replies) if board.turn == chess.WHITE else max(replies)

        board.pop()

        # now it is my turn again
        if board.turn == chess.WHITE:
            better = best_score is None or worst > best_score
        else:
            better = best_score is None or worst < best_score
        if better:
            best, best_score = move, worst
    return best

board = chess.Board()
while not board.is_game_over():
    if board.turn == chess.WHITE:
        print(board, "\n")
        text = input("Your move (like e2e4): ")
        try:
            move = chess.Move.from_uci(text)
        except ValueError:
            print("Bad format.")
            continue
        if move in board.legal_moves:
            board.push(move)
        else:
            print("Illegal move.")
    else:
        move = best_move(board)
        print("Model plays:", move)
        board.push(move)

print(board)
print("Result:", board.result())