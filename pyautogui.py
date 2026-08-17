import pyautogui
import time

# Wait 5 seconds so you can click on the chat/input box
print("You have 5 seconds to select the text box...")
time.sleep(5)

message = "re pagla !"

for _ in range(100):
    pyautogui.write(message)
    pyautogui.press("enter")  # Sends the message
    time.sleep(0.1)  # Small delay between messages
