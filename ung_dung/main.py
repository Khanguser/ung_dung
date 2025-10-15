from guizero import App, Text, Box, Picture

app = App(title="app điện thoại", width=400, height=800, bg="black")
greeting = Text(app, text="Thứ 6, 10 tháng 10", size=15, color="white")
greeting2 = Text(app, text="20:20", size=50, color="white")

box1 = Box(app, width="fill")
app1_box = Box(box1, align="left", width=90, height=100)
picture1 = Picture(app1_box, image = "images/github.png", width=80, height=80)
greeting1 = Text(app1_box, text="Github", size=15, color="white")

app2_box = Box(box1, align="left", width=90, height=100)
picture2 = Picture(app2_box, image = "images/ChatGPT.png", width=80, height=80)
greeting2 = Text(app2_box, text="ChatGPT", size=15, color="white")

app3_box = Box(box1, align="left", width=90, height=100)
picture3 = Picture(app3_box, image = "images/tiktok.png", width=80, height=80)
greeting3 = Text(app3_box, text="Tiktok", size=15, color="white")

app4_box = Box(box1, align="left", width=90, height=100)
picture4 = Picture(app4_box, image = "images/Gemini.png", width=80, height=80)
greeting4 = Text(app4_box, text="Gemini", size=15, color="white")

box2 = Box(app, width="fill")
app1_box = Box(box2, align="left", width=90, height=100)
picture1 = Picture(app1_box, image = "images/Chrome.png", width=80, height=80)
greeting1 = Text(app1_box, text="Chrome", size=15, color="white")

app2_box = Box(box2, align="left", width=90, height=100)
picture2 = Picture(app2_box, image = "images/Drive.png", width=80, height=80)
greeting2 = Text(app2_box, text="Drive", size=15, color="white")

app3_box = Box(box2, align="left", width=90, height=100)
picture3 = Picture(app3_box, image = "images/Map.png", width=80, height=80)
greeting3 = Text(app3_box, text="Map", size=15, color="white")

app4_box = Box(box2, align="left", width=90, height=100)
picture4 = Picture(app4_box, image = "images/Meet.png", width=80, height=80)
greeting4 = Text(app4_box, text="Meet", size=15, color="white")

box3 = Box(app, width="fill")
app1_box = Box(box3, align="left", width=90, height=100)
picture1 = Picture(app1_box, image = "images/Zalo.png", width=80, height=80)
greeting1 = Text(app1_box, text="Zalo", size=15, color="white")

app2_box = Box(box3, align="left", width=90, height=100)
picture2 = Picture(app2_box, image = "images/Facebook.png", width=80, height=80)
greeting2 = Text(app2_box, text="Facebook", size=15, color="white")

app3_box = Box(box3, align="left", width=90, height=100)
picture3 = Picture(app3_box, image = "images/Messenger.png", width=80, height=80)
greeting3 = Text(app3_box, text="Messenger", size=15, color="white")

app4_box = Box(box3, align="left", width=90, height=100)
picture4 = Picture(app4_box, image = "images/Telegram.png", width=80, height=80)
greeting4 = Text(app4_box, text="Telegram", size=15, color="white")

box4 = Box(app, width="fill")
app1_box = Box(box4, align="left", width=90, height=100)
picture1 = Picture(app1_box, image = "images/Capcut.png", width=80, height=80)
greeting1 = Text(app1_box, text="Capcut", size=15, color="white")

app2_box = Box(box4, align="left", width=90, height=100)
picture2 = Picture(app2_box, image = "images/Locket.png", width=80, height=80)
greeting2 = Text(app2_box, text="Locket", size=15, color="white")

app3_box = Box(box4, align="left", width=90, height=100)
picture3 = Picture(app3_box, image = "images/Shoppe.png", width=80, height=80)
greeting3 = Text(app3_box, text="Shoppe", size=15, color="white")

app4_box = Box(box4, align="left", width=90, height=100)
picture4 = Picture(app4_box, image = "images/Youtube.png", width=80, height=80)
greeting4 = Text(app4_box, text="Youtube", size=15, color="white")

app.display()
