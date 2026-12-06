import chess

board = chess.Board()

board.legal_moves
print(list(board.legal_moves))

move = chess.Move.from_uci('e2e4')

print(move in board.legal_moves)

board.push(move)
board.push_san('e7e5')
board.push_san('c2c4')
board.push_san('f7f5')

print(board.is_checkmate())
board.is_stalemate()
board.is_insufficient_material()
board.outcome()
board.can_claim_threefold_repetition()
board.halfmove_clock
board.can_claim_fifty_moves()
board.can_claim_draw()
board.is_fivefold_repetition()
board.is_seventyfive_moves()
print(board)