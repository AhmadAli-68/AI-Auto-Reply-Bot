from openai import OpenAI

# pip install openai 
# if you saved the key under a different environment variable name, you can do something like:
client = OpenAI(
  api_key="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",
)

command = '''
[3:15 pm, 11/07/2026] ΔĦΜΔĐ ΔŁƗ: Bhains ki tang abhi yaad aya mobile hi nai hai... APK kese open kru?? 😂
[3:16 pm, 11/07/2026] ΔĦΜΔĐ ΔŁƗ: Usny AI se bnwai honi... usko flutter dart to nai ati...
[3:24 pm, 11/07/2026] Ubaid (Nexskill): Bhai osko ab atii saal se job kr rhi nashayi
[5:24 pm, 11/07/2026] ΔĦΜΔĐ ΔŁƗ: 😭😭 han bhai yeh to hai
[6:00 pm, 11/07/2026] Ubaid (Nexskill): Chor bhai osne bana diya kaafi hai
[6:00 pm, 11/07/2026] Ubaid (Nexskill): Mid mai 7 marks thy
[7:46 pm, 11/07/2026] ΔĦΜΔĐ ΔŁƗ: 7 marks k liye itna bda project?? 😂
[7:46 pm, 11/07/2026] ΔĦΜΔĐ ΔŁƗ: 20 30 to hony chahiye thy
[7:53 pm, 11/07/2026] Ubaid (Nexskill): 0:08
[8:51 am, 12/07/2026] ΔĦΜΔĐ ΔŁƗ: Nashai... pehle sai se bta deta, mujhe to aisa hi lga tha k mid me 7 number ka question tha 😂
'''
completion = client.chat.completions.create(
  model="gpt-3.5-turbo",
  messages=[
    {"role": "system", "content": "Hi there 👋🏻 How may I help you... Leave a message."},
    {"role": "user", "content": command}
  ]
)

print(completion.choices[0].message.content)