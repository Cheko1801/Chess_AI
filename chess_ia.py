import chess

# -----------------------------
# Evaluación del tablero
# -----------------------------
def evaluar(board):
    valores = {
        chess.PAWN: 1,
        chess.KNIGHT: 3,
        chess.BISHOP: 3,
        chess.ROOK: 5,
        chess.QUEEN: 9,
        chess.KING: 0
    }

    puntaje = 0
    for pieza, valor in valores.items():
        puntaje += len(board.pieces(pieza, chess.WHITE)) * valor
        puntaje -= len(board.pieces(pieza, chess.BLACK)) * valor

    return puntaje

# -----------------------------
# Minimax con profundidad fija
# -----------------------------
def minimax(board, profundidad, maximizando):
    if profundidad == 0 or board.is_game_over():
        return evaluar(board)

    if maximizando:
        mejor = -9999
        for mov in board.legal_moves:
            board.push(mov)
            valor = minimax(board, profundidad - 1, False)
            board.pop()
            mejor = max(mejor, valor)
        return mejor
    else:
        peor = 9999
        for mov in board.legal_moves:
            board.push(mov)
            valor = minimax(board, profundidad - 1, True)
            board.pop()
            peor = min(peor, valor)
        return peor

# -----------------------------
# Elegir el mejor movimiento
# -----------------------------
def mejor_movimiento(board, profundidad):
    mejor_valor = -9999
    mejor_mov = None

    for mov in board.legal_moves:
        board.push(mov)
        valor = minimax(board, profundidad - 1, False)
        board.pop()

        if valor > mejor_valor:
            mejor_valor = valor
            mejor_mov = mov

    return mejor_mov

# -----------------------------
# Juego principal
# -----------------------------
board = chess.Board()

print("♟️ IA de Ajedrez – Juegas con BLANCAS")
print("Escribe movimientos tipo: e2e4\n")

while not board.is_game_over():
    print(board, "\n")

    # Turno del jugador
    mov_usuario = input("Tu movimiento: ")
    try:
        board.push_uci(mov_usuario)
    except:
        print("Movimiento inválido\n")
        continue

    if board.is_game_over():
        break

    # Turno de la IA
    print("🤖 IA pensando...")
    ia = mejor_movimiento(board, 2)
    board.push(ia)
    print("IA juega:", ia, "\n")

print("🏁 Fin del juego")
print(board.result())
