# main.py
import pygame as pg
import random
import constants as const
#pygame初始化
pg.init()

# --- 字型 ---
def get_font(size):
    for f in ['microsoftjhenghei', 'simhei', 'stheitirelight']:
        if f in pg.font.get_fonts():
            return pg.font.SysFont(f, size)
    return pg.font.SysFont(None, size)

# 字體沒用到(順便給你而已)
FONT_UI = get_font(32)
col, row = const.NUM_COLS, const.NUM_ROWS
inter = const.INTER
width, height = col * inter, row * inter
# 產生視窗
screen = pg.display.set_mode((width, height))
# 設定遊戲標題
pg.display.set_caption("貪食蛇")

snake = []
direction = const.RIGHT
apples = set()

def ij_to_xy_ul(i, j):
    return (j * inter, i * inter)

def reset():
    refill_apples()
    
    global snake, direction
    snake = [(0, 2), (0, 1), (0, 0)]
    direction = const.RIGHT

def refill_apples(count=10):
    while len(apples) < count:
        i = random.randint(0, row - 1)
        j = random.randint(0, col - 1)
        
        if (i, j) not in snake:
            apples.add((i, j))

def check_death():
    i, j = snake[0]
    
    if i < 0 or i >= row or j < 0 or j >= col:
        return True

    if (i, j) in snake[1:]:
        return True
    
    return False

# 只管蛇的邏輯(狀態): 你絕對不會看到我在update裡做任何畫面的更新
def update():
    i, j = snake[0]
    if direction == const.RIGHT:
        ni, nj = i, j + 1
    elif direction == const.LEFT:
        ni, nj = i, j - 1
    elif direction == const.DOWN:
        ni, nj = i + 1, j
    elif direction == const.UP:
        ni, nj = i - 1, j
    
    snake.insert(0, (ni, nj))
    if (ni, nj) not in apples:
        snake.pop()
    else:
        apples.discard((ni, nj))
        refill_apples()

# 只管畫面: 你絕對不會看到我在draw裡做任何邏輯的更新
# 更新畫面: 直接把所有東西重畫, 圖層(一層疊一層)
def draw():
    # 準備第一個圖層
    bg = pg.Surface(screen.get_size())
    # 把畫布填滿某個顏色
    bg.fill(const.COLOR_BG)

    # 畫頭
    i, j = snake[0]
    x, y = ij_to_xy_ul(i, j)
    pg.draw.rect(bg,
                 const.COLOR_SNAKE_HEAD,
                 (x, y, inter, inter),
                 0)

    # 畫身體
    for i, j in snake[1:]:
        x, y = ij_to_xy_ul(i, j)
        pg.draw.rect(bg,
                     const.COLOR_SNAKE_BODY,
                     (x, y, inter, inter),
                     0)
        
    # 畫蘋果
    # apples.add((1, 3))
    # apples.add((2, 1))
    for i, j in apples:
        x, y = ij_to_xy_ul(i, j)
        pg.draw.rect(bg,
                     const.COLOR_APPLE,
                     (x, y, inter, inter),
                     0)

    # 畫直線
    for i in range(col+1):
        pg.draw.line(bg,
                     const.COLOR_LINE,
                     (inter*i, 0),
                     (inter*i, height),
                     1)

    for i in range(row+1):
        pg.draw.line(bg,
                     const.COLOR_LINE,
                     (0, inter*i),
                     (width, inter*i),
                     1)

    # 你要把圖層放到上一層
    screen.blit(bg, (0, 0))
    # 對畫面進行更新(才會真的秀出來)
    pg.display.update()

reset()
draw()
# 1. 建立時鐘物件
clock = pg.time.Clock()
FPS = 10  # 設定每秒最高更新 10 次
# 建立一個永不結束的迴圈(遊戲才不會結束)
running = True
while running:
    # 收取你的遊戲任何事件(滑鼠點擊/鍵盤按鈕...)
    for event in pg.event.get():
        # 偵測鍵盤按下某個按鍵以後放掉的動作
        if event.type == pg.KEYDOWN:
            # 如果需要判斷具體是哪一個：
            if event.key == pg.K_UP:
                if not direction == const.DOWN:
                    direction = const.UP
            elif event.key == pg.K_DOWN:
                if not direction == const.UP:
                    direction = const.DOWN
            elif event.key == pg.K_LEFT:
                if not direction == const.RIGHT:
                    direction = const.LEFT
            elif event.key == pg.K_RIGHT:
                if not direction == const.LEFT:
                    direction = const.RIGHT
        # 如果收到的事件是按視窗的x
        if event.type == pg.QUIT:
            # 迴圈就會變成while False
            running = False
    update()
    draw()
    if check_death():
        reset()
    # 會幫你算這迴圈在這裡停幾秒再進下一次
    FPS = max(10, 2 * len(snake))
    clock.tick(FPS)

pg.quit()