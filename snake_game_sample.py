import pyxel
import pygame
import time
import random

# # Pygameの初期化
# pygame.mixer.init()

# # 音楽ファイルのロード
# pygame.mixer.music.load("")  # ここに音楽ファイルのパスを指定

# # 音楽の再生
# pygame.mixer.music.play(-1)  # -1はループ再生

# 画面サイズ
W = 160
H = 120
CELL = 8  # 1マスの大きさ（8x8）

# グリッドのマス数
GRID_W = W // CELL  # 20
GRID_H = H // CELL  # 15

# スネークの初期状態（マス単位で管理）
snake = [(10, 7)]  # (x, y) のタプルのリスト
dx = 1  # 移動方向（x）
dy = 0  # 移動方向（y）

# エサ
food = (5, 5)
food_time = time.time()

# ゲーム状態
game_over = False
game_clear = False

# スコア
score = 0

# 移動のスピード調整用
last_move_time = time.time()

start_time = time.time()

def place_food():
    """スネークの体と重ならないランダムな位置にエサを置く"""
    global food, food_time

    while True:
        x = random.randrange(GRID_W)
        y = random.randrange(GRID_H)
        if (x, y) not in snake:
            food = (x, y)
            food_time = time.time()
            break

def reset_game():
    """ゲームを初期状態にリセットする"""
    global snake, dx, dy, food, game_over, game_clear, score, start_time
    snake = [(10, 7)]
    dx, dy = 1, 0
    place_food()
    game_over = False
    game_clear = False
    score = 0
    start_time = time.time()

def is_snake_stuck():
    """スネークが動けなくなったかどうかをチェックする"""
    head_x, head_y = snake[0]
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # 左、右、上、下
    for dx, dy in directions:
        new_x = head_x + dx
        new_y = head_y + dy
        if 0 <= new_x < GRID_W and 0 <= new_y < GRID_H and (new_x, new_y) not in snake:
            return False  # 動ける方向がある
    return True  # 動ける方向がない

def update():
    global dx, dy, last_move_time, game_over, game_clear, score, food_time

    if game_over or game_clear:
        # リセットボタンが押されたらゲームをリセット
        if pyxel.btnp(pyxel.KEY_A):
            reset_game()
        return

    # 方向転換（逆走は不可にしている）
    if pyxel.btnp(pyxel.KEY_LEFT) and dx != 1:
        dx, dy = -1, 0
    if pyxel.btnp(pyxel.KEY_RIGHT) and dx != -1:
        dx, dy = 1, 0
    if pyxel.btnp(pyxel.KEY_UP) and dy != 1:
        dx, dy = 0, -1
    if pyxel.btnp(pyxel.KEY_DOWN) and dy != -1:
        dx, dy = 0, 1

    now = time.time()

    # 0.2秒毎に1マス進む
    if now - last_move_time < 0.07:
        return
    
    last_move_time = now

    # 新しい頭の位置
    head_x, head_y = snake[0]
    new_x = head_x + dx
    new_y = head_y + dy

    # 壁にぶつかったらゲームオーバー
    if new_x < 0 or new_x >= GRID_W or new_y < 0 or new_y >= GRID_H:
        return

    # 頭を先頭に追加
    snake.insert(0, (new_x, new_y))

    # エサを食べたかどうか
    if (new_x, new_y) == food:
        # 体を伸ばす
        place_food()
        score += 1
        if score >= 30:
            game_clear = True
            return
    else:
        # 何も食べていないので、しっぽを削除して長さを保つ
        snake.pop()
    # エサが10秒以上経過したら新しいエサを生成
    if now - food_time >= 3:
        place_food()
    # 制限時間のチェック
    if now - start_time > 120:
        game_over = True



def draw():
    pyxel.cls(11)

    # エサの描画
    fx, fy = food
    pyxel.rect(fx * CELL, fy * CELL, CELL, CELL, 8)

    # スネークの描画
    for i, (x, y) in enumerate(snake):
        color = 6 if i % 2 == 0 else 7  # 頭だけ色を変える
        pyxel.rect(x * CELL, y * CELL, CELL, CELL, color)
    # スコアの表示
    pyxel.text(5, 5, f"Score: {score}", pyxel.COLOR_BLACK)
    # 残り時間の表示
    remaining_time = max(0, 120 - int(time.time() - start_time))
    pyxel.text(5, 15, f"Time: {remaining_time}", pyxel.COLOR_WHITE)
    # ゲームオーバーの表示
    if game_over:
        pyxel.text(W // 2 - 20, H // 2, "GAME OVER", pyxel.COLOR_RED)
        pyxel.text(W // 2 - 30, H // 2 + 10, "Press 'A' to Reset", pyxel.COLOR_WHITE)
    if game_clear:
        pyxel.text(W // 2 - 20, H // 2, "GAME CLEAR!", pyxel.COLOR_GREEN)
        pyxel.text(W // 2 - 30, H // 2 + 10, "Press 'A' to Reset", pyxel.COLOR_WHITE)



# ゲーム開始
pyxel.init(W, H, title="Snake Sample")
pyxel.run(update, draw)
