#!/usr/bin/env python3
"""Play the browser version of the game on the 'Play' page of a built website.

Usage: test_play_page.py <URL of the play page>

Both tanks must drive when holding the keys of both players.
The red tank must shoot.
"""
import sys
import time

import cv2
import numpy
from playwright.sync_api import sync_playwright

TIMEOUT_SECS = 60
WIDTH = 680
HEIGHT = 400
# The color of each tank: blue, green, red
COLORS = {"red": (0, 0, 255), "blue": (255, 0, 0)}

def find_tanks(shot):
    """Get the x coordinate of the middle of each tank."""
    tanks = {}
    # Ignore the scores at the top
    arena = shot[50:].astype(int)
    for name, color in COLORS.items():
        is_tank = (numpy.abs(arena - color) < 25).all(axis=2)
        columns = numpy.nonzero(is_tank)[1]
        if len(columns) < 20:
            return None
        tanks[name] = int(columns.mean())
    return tanks


def find_bullet(shot):
    """Get the x coordinate of the bullet."""
    is_bullet = (numpy.abs(shot.astype(int) - 196) < 10).all(axis=2)
    columns = numpy.nonzero(is_bullet)[1]
    return int(columns.mean()) if len(columns) > 50 else None


def main():
    url = sys.argv[1]
    errors = []
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        # High enough to not have the header of the website over the game
        page = browser.new_page(viewport={"width": 1600, "height": 2000})
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(url)
        frame = page.locator("iframe")

        def screenshot():
            data = numpy.frombuffer(frame.screenshot(), numpy.uint8)
            image = cv2.imdecode(data, cv2.IMREAD_COLOR)
            return cv2.resize(image, (WIDTH, HEIGHT),
                              interpolation=cv2.INTER_NEAREST)

        def wait_for(what, read, is_good):
            print(f"Waiting for {what}")
            deadline = time.time() + TIMEOUT_SECS
            value = read(screenshot())
            while time.time() < deadline:
                if value is not None and is_good(value):
                    print(f"  {value}")
                    return value
                time.sleep(0.05)
                value = read(screenshot())
            raise AssertionError(f"No {what}, but {value}")

        def hold(keys, what, read, is_good):
            for key in keys:
                page.keyboard.down(key)
            value = wait_for(what, read, is_good)
            for key in keys:
                page.keyboard.up(key)
            return value

        wait_for("both tanks", find_tanks, lambda tanks: True)
        frame.click()
        hold("qu", "the red tank driving to the left", find_tanks,
             lambda tanks: tanks["red"] < 250)
        hold("rp", "the blue tank driving to the right", find_tanks,
             lambda tanks: tanks["blue"] > 430)
        hold("aj", "a bullet of the red tank", find_bullet,
             lambda x: x < 250)
        assert not errors, errors
        browser.close()
    print("OK: the game can be played")


if __name__ == "__main__":
    main()
