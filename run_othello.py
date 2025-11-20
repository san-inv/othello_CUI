#!/usr/bin/env python3
"""
オセロゲーム実行スクリプト
"""

from othello import play_game

if __name__ == "__main__":
    try:
        play_game()
    except KeyboardInterrupt:
        print("\n\nゲームを中断しました。")
    except Exception as e:
        print(f"\nエラーが発生しました: {e}")
