"""
Breakout Game — Code in Place CIP6 Final Project
Author: [Your Name]

A classic Breakout game using the graphics library.
The player controls a paddle to bounce a ball and destroy all bricks.

How to play:
  - Move your mouse to control the paddle
  - Click to launch the ball
  - Destroy all bricks to advance to the next level
  - You have 3 lives — don't let the ball fall past the paddle!

Concepts used:
  - Functions and decomposition
  - Loops (for, while)
  - Lists (storing bricks)
  - Conditionals
  - Graphics canvas and animation
  - Mouse events
"""

from graphics import Canvas
import time
import random

# ── Canvas & layout constants ──────────────────────────────────────────────
CANVAS_WIDTH  = 480
CANVAS_HEIGHT = 400

# Bricks
BRICK_ROWS    = 5
BRICK_COLS    = 10
BRICK_W       = 40
BRICK_H       = 14
BRICK_GAP     = 3
BRICK_TOP     = 40      # y-offset for the first row of bricks

# Paddle
PADDLE_W      = 72
PADDLE_H      = 10
PADDLE_Y      = CANVAS_HEIGHT - 30

# Ball
BALL_RADIUS   = 7
BALL_SPEED    = 4.5     # pixels per frame

# Gameplay
NUM_LIVES     = 3
FPS_DELAY     = 1 / 60  # ~60 fps

# Brick colours by row
ROW_COLORS = ['red', 'orange', 'yellow', 'green', 'blue']


# ── Helper: build the brick grid ───────────────────────────────────────────
def make_bricks(canvas):
    """Create all bricks and return them as a list of canvas objects."""
    bricks = []
    # Total width of all bricks + gaps
    total_w = BRICK_COLS * BRICK_W + (BRICK_COLS - 1) * BRICK_GAP
    offset_x = (CANVAS_WIDTH - total_w) // 2

    for row in range(BRICK_ROWS):
        color = ROW_COLORS[row % len(ROW_COLORS)]
        for col in range(BRICK_COLS):
            x = offset_x + col * (BRICK_W + BRICK_GAP)
            y = BRICK_TOP + row * (BRICK_H + BRICK_GAP)
            brick = canvas.create_rectangle(x, y, x + BRICK_W, y + BRICK_H,
                                            color)
            bricks.append(brick)
    return bricks


# ── Collision helper ────────────────────────────────────────────────────────
def collides_with(canvas, ball, obj):
    """Return True if the ball (circle) overlaps with obj (rectangle)."""
    bx = canvas.get_left_x(ball) + BALL_RADIUS
    by = canvas.get_top_y(ball)  + BALL_RADIUS

    ox1 = canvas.get_left_x(obj)
    oy1 = canvas.get_top_y(obj)
    ox2 = ox1 + canvas.get_width(obj)
    oy2 = oy1 + canvas.get_height(obj)

    # Closest point on the rectangle to the ball centre
    nearest_x = max(ox1, min(bx, ox2))
    nearest_y = max(oy1, min(by, oy2))

    dist_sq = (bx - nearest_x) ** 2 + (by - nearest_y) ** 2
    return dist_sq <= BALL_RADIUS ** 2


# ── Score / HUD labels ──────────────────────────────────────────────────────
def make_hud(canvas):
    score_label = canvas.create_label(8, 10, 'Score: 0',   color='black')
    lives_label = canvas.create_label(CANVAS_WIDTH // 2 - 30, 10,
                                      'Lives: 3', color='black')
    level_label = canvas.create_label(CANVAS_WIDTH - 80, 10,
                                      'Level: 1', color='black')
    return score_label, lives_label, level_label


# ── Main game loop ──────────────────────────────────────────────────────────
def play_game():
    canvas = Canvas(CANVAS_WIDTH, CANVAS_HEIGHT)
    canvas.set_canvas_title('Breakout — Code in Place Final Project')

    score  = 0
    lives  = NUM_LIVES
    level  = 1

    # HUD
    score_lbl, lives_lbl, level_lbl = make_hud(canvas)

    # Paddle
    paddle_x = CANVAS_WIDTH // 2 - PADDLE_W // 2
    paddle = canvas.create_rectangle(
        paddle_x, PADDLE_Y,
        paddle_x + PADDLE_W, PADDLE_Y + PADDLE_H,
        'dark blue'
    )

    # Ball — starts centred above paddle
    ball_x = CANVAS_WIDTH // 2 - BALL_RADIUS
    ball_y = PADDLE_Y - BALL_RADIUS * 2 - 4
    ball = canvas.create_oval(
        ball_x, ball_y,
        ball_x + BALL_RADIUS * 2, ball_y + BALL_RADIUS * 2,
        'dark red'
    )

    # Bricks
    bricks = make_bricks(canvas)

    # Launch message
    msg = canvas.create_label(CANVAS_WIDTH // 2 - 70, CANVAS_HEIGHT // 2,
                              'Click to launch!', color='gray')

    # Wait for first click
    canvas.wait_for_click()
    canvas.delete(msg)

    # Initial ball direction — slight random angle upward
    angle_offset = random.uniform(-0.6, 0.6)
    vx = BALL_SPEED * angle_offset
    vy = -BALL_SPEED  # always start going up

    # ── Game loop ──────────────────────────────────────────────────────────
    while True:
        # Move paddle to follow mouse (clamp to canvas)
        mx = canvas.get_mouse_x()
        new_px = mx - PADDLE_W // 2
        new_px = max(0, min(CANVAS_WIDTH - PADDLE_W, new_px))
        canvas.moveto(paddle, new_px, PADDLE_Y)

        # Move ball
        canvas.move(ball, vx, vy)

        bx = canvas.get_left_x(ball) + BALL_RADIUS
        by = canvas.get_top_y(ball)  + BALL_RADIUS

        # Wall collisions
        if bx - BALL_RADIUS <= 0:
            canvas.moveto(ball, 0, canvas.get_top_y(ball))
            vx = abs(vx)
        if bx + BALL_RADIUS >= CANVAS_WIDTH:
            canvas.moveto(ball, CANVAS_WIDTH - BALL_RADIUS * 2,
                          canvas.get_top_y(ball))
            vx = -abs(vx)
        if by - BALL_RADIUS <= 0:
            vy = abs(vy)

        # Ball fell off bottom → lose a life
        if by + BALL_RADIUS >= CANVAS_HEIGHT:
            lives -= 1
            canvas.set_label_text(lives_lbl, f'Lives: {lives}')

            if lives == 0:
                canvas.create_label(
                    CANVAS_WIDTH // 2 - 80, CANVAS_HEIGHT // 2,
                    f'Game Over!  Score: {score}', color='red'
                )
                break

            # Reset ball above paddle
            px = canvas.get_left_x(paddle)
            canvas.moveto(ball, px + PADDLE_W // 2 - BALL_RADIUS,
                          PADDLE_Y - BALL_RADIUS * 2 - 4)
            msg = canvas.create_label(
                CANVAS_WIDTH // 2 - 60, CANVAS_HEIGHT // 2,
                'Click to continue', color='gray'
            )
            canvas.wait_for_click()
            canvas.delete(msg)
            vx = BALL_SPEED * random.uniform(-0.6, 0.6)
            vy = -BALL_SPEED

        # Paddle collision
        if collides_with(canvas, ball, paddle) and vy > 0:
            # Angle the bounce based on where on the paddle the ball hits
            px   = canvas.get_left_x(paddle)
            hit  = (bx - (px + PADDLE_W / 2)) / (PADDLE_W / 2)
            spd  = (vx ** 2 + vy ** 2) ** 0.5
            vx   = spd * hit * 1.2
            vy   = -(spd ** 2 - vx ** 2) ** 0.5  # keep same speed

        # Brick collisions
        hit_brick = False
        for brick in bricks[:]:          # iterate a copy so we can remove
            if brick is None:
                continue
            if collides_with(canvas, ball, brick):
                canvas.delete(brick)
                bricks.remove(brick)
                vy = -vy
                score += 10 * level
                canvas.set_label_text(score_lbl, f'Score: {score}')
                hit_brick = True
                break                    # one brick per frame is enough

        # All bricks cleared → next level!
        if len(bricks) == 0:
            level += 1
            canvas.set_label_text(level_lbl, f'Level: {level}')
            bricks = make_bricks(canvas)
            BALL_SPEED_CUR = BALL_SPEED + level * 0.4
            msg = canvas.create_label(
                CANVAS_WIDTH // 2 - 70, CANVAS_HEIGHT // 2,
                f'Level {level}!  Click!', color='dark green'
            )
            canvas.wait_for_click()
            canvas.delete(msg)
            vx = BALL_SPEED_CUR * random.uniform(-0.5, 0.5)
            vy = -BALL_SPEED_CUR

        time.sleep(FPS_DELAY)

    # Keep window open after game ends
    canvas.wait_for_click()


# ── Entry point ─────────────────────────────────────────────────────────────
if __name__ == '__main__':
    play_game()
