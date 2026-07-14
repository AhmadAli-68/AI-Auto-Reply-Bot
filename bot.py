import time
import pyautogui
import pyperclip
from openai import OpenAI

client = OpenAI(
  api_key="your API key here",
)

time.sleep(3)

pyautogui.click(1043, 1073)
time.sleep(0.5)

pyautogui.moveTo(685, 222, duration=0.2)
pyautogui.dragTo(1888, 936, duration=1, button="left")

time.sleep(0.2)

pyautogui.hotkey("ctrl", "c")
pyautogui.click(1239, 512)

# Give the OS a moment to update the clipboard
time.sleep(0.2)

chatHistory = pyperclip.paste()

print("Chat History:")
print(chatHistory)

completion = client.chat.completions.create(
  model="gpt-3.5-turbo",
  messages=[
    {"role": "system", "content": "You have to do nothing. All you have to do is, if anyone tries to call me or text me, you will just send this message, 'Hi there 👋🏻 How may I help you... Leave a message.'"},
    {"role": "user", "content": chatHistory}
  ]
)

response = completion.choices[0].message.content
pyperclip.copy(response)

# Step 4: Click the destination
pyautogui.click(1082, 970)
time.sleep(0.2)

# Step 5: Paste
pyautogui.hotkey("ctrl", "v")
time.sleep(0.2)

# Step 6: Press Enter
pyautogui.press("enter")