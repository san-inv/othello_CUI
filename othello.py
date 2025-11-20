#!/usr/bin/env python3
"""
オセロゲーム - CUI版
人間 vs AI（MiniMax法を使用）
"""

import sys
from typing import List, Tuple, Optional


class OthelloGame:
    """オセロゲームのメインクラス"""

    # ボードの定数
    BOARD_SIZE = 8
    EMPTY = 0
    BLACK = 1
    WHITE = 2

    def __init__(self):
        """ゲームの初期化"""
        self.board = [[self.EMPTY for _ in range(self.BOARD_SIZE)]
                      for _ in range(self.BOARD_SIZE)]
        self._setup_initial_board()
        self.current_player = self.BLACK
        self.move_history = []

    def _setup_initial_board(self):
        """初期配置を設定"""
        center = self.BOARD_SIZE // 2
        self.board[center - 1][center - 1] = self.WHITE
        self.board[center - 1][center] = self.BLACK
        self.board[center][center - 1] = self.BLACK
        self.board[center][center] = self.WHITE

    def _get_piece_char(self, piece: int) -> str:
        """ピースを表示用文字に変換"""
        if piece == self.BLACK:
            return "●"
        elif piece == self.WHITE:
            return "○"
        else:
            return "・"

    def display_board(self):
        """ボードを表示"""
        print("\n  ", end="")
        for i in range(self.BOARD_SIZE):
            print(f" {i}", end="")
        print()

        for row in range(self.BOARD_SIZE):
            print(f"{row} ", end="")
            for col in range(self.BOARD_SIZE):
                piece = self.board[row][col]
                print(f" {self._get_piece_char(piece)}", end="")
            print()
        print()

    def get_score(self) -> Tuple[int, int]:
        """黒と白のスコアを取得"""
        black_count = sum(row.count(self.BLACK) for row in self.board)
        white_count = sum(row.count(self.WHITE) for row in self.board)
        return black_count, white_count

    def display_score(self):
        """スコアを表示"""
        black_score, white_score = self.get_score()
        print(f"黒（●）: {black_score}  白（○）: {white_score}")

    def get_valid_moves(self, player: int) -> List[Tuple[int, int]]:
        """プレイヤーが置ける位置を全て取得"""
        valid_moves = []

        for row in range(self.BOARD_SIZE):
            for col in range(self.BOARD_SIZE):
                if self.board[row][col] == self.EMPTY:
                    if self._can_place(row, col, player):
                        valid_moves.append((row, col))

        return valid_moves

    def _can_place(self, row: int, col: int, player: int) -> bool:
        """指定位置にピースを置けるかチェック"""
        opponent = self.WHITE if player == self.BLACK else self.BLACK

        # 8方向をチェック
        directions = [
            (-1, -1), (-1, 0), (-1, 1),
            (0, -1),           (0, 1),
            (1, -1),  (1, 0),  (1, 1)
        ]

        for dr, dc in directions:
            if self._has_opponent_line(row, col, dr, dc, player, opponent):
                return True

        return False

    def _has_opponent_line(self, row: int, col: int, dr: int, dc: int,
                          player: int, opponent: int) -> bool:
        """指定方向に相手の石が並び、その先に自分の石があるかチェック"""
        r, c = row + dr, col + dc
        has_opponent = False

        while 0 <= r < self.BOARD_SIZE and 0 <= c < self.BOARD_SIZE:
            if self.board[r][c] == opponent:
                has_opponent = True
            elif self.board[r][c] == player:
                return has_opponent
            else:
                return False
            r += dr
            c += dc

        return False

    def place_piece(self, row: int, col: int, player: int) -> bool:
        """ピースを配置し、ひっくり返す"""
        if not self._can_place(row, col, player):
            return False

        self.board[row][col] = player
        opponent = self.WHITE if player == self.BLACK else self.BLACK

        # 8方向をチェック
        directions = [
            (-1, -1), (-1, 0), (-1, 1),
            (0, -1),           (0, 1),
            (1, -1),  (1, 0),  (1, 1)
        ]

        for dr, dc in directions:
            self._flip_pieces(row, col, dr, dc, player, opponent)

        self.move_history.append((row, col, player))
        return True

    def _flip_pieces(self, row: int, col: int, dr: int, dc: int,
                    player: int, opponent: int):
        """相手の石をひっくり返す"""
        r, c = row + dr, col + dc
        to_flip = []

        while 0 <= r < self.BOARD_SIZE and 0 <= c < self.BOARD_SIZE:
            if self.board[r][c] == opponent:
                to_flip.append((r, c))
            elif self.board[r][c] == player:
                for fr, fc in to_flip:
                    self.board[fr][fc] = player
                return
            else:
                return
            r += dr
            c += dc

    def has_valid_moves(self, player: int) -> bool:
        """プレイヤーが置ける場所があるかチェック"""
        return len(self.get_valid_moves(player)) > 0

    def is_game_over(self) -> bool:
        """ゲームが終了したかチェック"""
        black_moves = self.has_valid_moves(self.BLACK)
        white_moves = self.has_valid_moves(self.WHITE)
        return not (black_moves or white_moves)

    def switch_player(self):
        """プレイヤーを切り替え"""
        self.current_player = self.WHITE if self.current_player == self.BLACK else self.BLACK

    def get_game_result(self) -> str:
        """ゲーム結果を取得"""
        black_score, white_score = self.get_score()

        if black_score > white_score:
            return f"黒（●）の勝利！ {black_score} vs {white_score}"
        elif white_score > black_score:
            return f"白（○）の勝利！ {white_score} vs {black_score}"
        else:
            return f"同点！ {black_score} vs {white_score}"


class AIPlayer:
    """AI（ミニマックス法を使用）"""

    def __init__(self, depth: int = 4):
        """
        Args:
            depth: 探索深さ
        """
        self.depth = depth
        self.evaluations = 0

    def get_best_move(self, game: OthelloGame, player: int) -> Optional[Tuple[int, int]]:
        """最善の手を取得"""
        valid_moves = game.get_valid_moves(player)

        if not valid_moves:
            return None

        self.evaluations = 0
        best_move = None
        best_score = float('-inf')

        for move in valid_moves:
            # ゲーム状態をコピーして試す
            game_copy = self._copy_game(game)
            game_copy.place_piece(move[0], move[1], player)

            score = self._minimax(game_copy, self.depth - 1, False, player)

            if score > best_score:
                best_score = score
                best_move = move

        return best_move

    def _minimax(self, game: OthelloGame, depth: int, is_maximizing: bool,
                player: int) -> float:
        """ミニマックス法"""
        self.evaluations += 1

        # 終了条件
        if depth == 0 or game.is_game_over():
            return self._evaluate_board(game, player)

        opponent = game.WHITE if player == game.BLACK else game.BLACK
        current = player if is_maximizing else opponent

        valid_moves = game.get_valid_moves(current)

        # 手がない場合は相手のターン
        if not valid_moves:
            next_player = opponent if is_maximizing else player
            if game.has_valid_moves(next_player):
                return self._minimax(game, depth, not is_maximizing, player)
            else:
                return self._evaluate_board(game, player)

        if is_maximizing:
            max_score = float('-inf')
            for move in valid_moves:
                game_copy = self._copy_game(game)
                game_copy.place_piece(move[0], move[1], current)
                score = self._minimax(game_copy, depth - 1, False, player)
                max_score = max(max_score, score)
            return max_score
        else:
            min_score = float('inf')
            for move in valid_moves:
                game_copy = self._copy_game(game)
                game_copy.place_piece(move[0], move[1], current)
                score = self._minimax(game_copy, depth - 1, True, player)
                min_score = min(min_score, score)
            return min_score

    def _evaluate_board(self, game: OthelloGame, player: int) -> float:
        """盤面を評価する"""
        black_score, white_score = game.get_score()

        if player == game.BLACK:
            return black_score - white_score
        else:
            return white_score - black_score

    def _copy_game(self, game: OthelloGame) -> OthelloGame:
        """ゲーム状態をコピー"""
        new_game = OthelloGame()
        new_game.board = [row[:] for row in game.board]
        new_game.current_player = game.current_player
        return new_game


def play_game():
    """ゲームのメインループ"""
    print("=" * 50)
    print("  オセロゲーム - Python版")
    print("=" * 50)
    print("\n黒（●）: あなた")
    print("白（○）: AI\n")

    game = OthelloGame()
    ai = AIPlayer(depth=4)

    while True:
        game.display_board()
        game.display_score()

        # ゲーム終了チェック
        if game.is_game_over():
            print("\n" + "=" * 50)
            print(game.get_game_result())
            print("=" * 50)
            break

        # 現在のプレイヤー
        player_name = "あなた（黒）" if game.current_player == game.BLACK else "AI（白）"
        print(f"ターン: {player_name}")

        valid_moves = game.get_valid_moves(game.current_player)

        # 有効な手がない場合
        if not valid_moves:
            print("置ける場所がありません。パスします。\n")
            game.switch_player()
            continue

        # 黒（プレイヤー）のターン
        if game.current_player == game.BLACK:
            while True:
                print(f"置ける位置: {valid_moves}")
                try:
                    move_input = input("行と列を入力してください (例: 2 3): ").strip()
                    if not move_input:
                        continue
                    row, col = map(int, move_input.split())

                    if not (0 <= row < game.BOARD_SIZE and 0 <= col < game.BOARD_SIZE):
                        print("範囲外です。0-7の値を入力してください。\n")
                        continue

                    if game.place_piece(row, col, game.BLACK):
                        print()
                        break
                    else:
                        print("そこには置けません。\n")
                except (ValueError, IndexError):
                    print("入力が正しくありません。\n")
        else:
            # 白（AI）のターン
            print("AIが考えています...\n")
            move = ai.get_best_move(game, game.WHITE)
            if move:
                game.place_piece(move[0], move[1], game.WHITE)
                print(f"AIは ({move[0]}, {move[1]}) に置きました。\n")

        game.switch_player()


if __name__ == "__main__":
    play_game()
