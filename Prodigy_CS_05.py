from pynput import keyboard

def on_press(key):
    try:
        print("Key pressed:", key.char)
    except:
        print("Special key pressed:", key)

def on_release(key):
    if key == keyboard.Key.esc:
        return False  # Stop when ESC is pressed

with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()
