import customtkinter as ctk
from PIL import Image, ImageTk
import os
import json
from home import HomeScreen

# 전체 UI 및 글자/버튼 크기 15% 확대 설정
ctk.set_appearance_mode("light")
ctk.set_widget_scaling(1.15)

USERS_FILE = "users.json"

def load_users():
    if os.path.exists(USERS_FILE):
        try:
            with open(USERS_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, ValueError):
            return {}
    return {}

def save_users(users):
    with open(USERS_FILE, "w", encoding="utf-8") as f:
        json.dump(users, f, ensure_ascii=False, indent=2)

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("에코아일")
        # 가로x세로 크기를 더 큼직하게 확대 (500x880)
        self.geometry("500x880")
        self.resizable(True, True)  # 마우스로 창 크기 조절 가능하게 변경

        self.users = load_users()
        self.current_screen = None

        self.show_login_screen()

    def clear_screen(self):
        if self.current_screen:
            self.current_screen.destroy()

    def show_login_screen(self):
        self.clear_screen()
        self.current_screen = LoginScreen(self, on_login_success=self.show_home_screen)
        self.current_screen.pack(fill="both", expand=True)

    def show_home_screen(self, username, coin):
        self.clear_screen()
        self.current_screen = HomeScreen(self, username=username, coin=coin, go_login_cb=self.show_login_screen)
        self.current_screen.pack(fill="both", expand=True)

class LoginScreen(ctk.CTkFrame):
    def __init__(self, master, on_login_success):
        super().__init__(master, fg_color="#9ee8ff")
        self.master = master
        self.on_login_success = on_login_success

        self.setup_ui()

    def setup_ui(self):
        # 배경 캔버스
        self.canvas = ctk.CTkCanvas(self, highlightthickness=0, bg="#9ee8ff")
        self.canvas.pack(fill="both", expand=True)

        # 창 크기 변경 시 배경 및 요소 자동 재배치 이벤트 바인딩
        self.bind("<Configure>", self.on_resize)

        # 입력창 및 버튼 프레임
        self.container = ctk.CTkFrame(self, fg_color="transparent")

        # 아이디 입력창
        self.id_entry = ctk.CTkEntry(
            self.container, placeholder_text="아이디를 입력하세요", width=350, height=55,
            corner_radius=28, font=("Jua", 17), fg_color="white", text_color="#333333", border_width=0
        )
        self.id_entry.pack(pady=6)

        # 비밀번호 입력창
        self.pw_entry = ctk.CTkEntry(
            self.container, placeholder_text="비밀번호를 입력하세요", show="*", width=350, height=55,
            corner_radius=28, font=("Jua", 17), fg_color="white", text_color="#333333", border_width=0
        )
        self.pw_entry.pack(pady=6)

        # 에러 메시지 라벨
        self.error_lbl = ctk.CTkLabel(self.container, text="", font=("Jua", 15), text_color="#ff3b30")
        self.error_lbl.pack(pady=3)

        # 시작하기 버튼
        btn_start = ctk.CTkButton(
            self.container, text="시작하기", width=350, height=60, corner_radius=30,
            font=("Jua", 22, "bold"), fg_color="#3ca63d", hover_color="#2f8330", command=self.sign_up
        )
        btn_start.pack(pady=6)

        # 로그인 버튼
        btn_login = ctk.CTkButton(
            self.container, text="로그인", width=350, height=60, corner_radius=30,
            font=("Jua", 22, "bold"), fg_color="white", text_color="#333333", hover_color="#e5e5e5", command=self.login
        )
        btn_login.pack(pady=6)

        # 게스트로 시작 버튼
        btn_guest = ctk.CTkButton(
            self.container, text="게스트로 시작", width=350, height=60, corner_radius=30,
            font=("Jua", 22, "bold"), fg_color="#edf5d9", text_color="#335628", hover_color="#d6e8b5", command=self.go_guest
        )
        btn_guest.pack(pady=6)

    def on_resize(self, event):
        w, h = event.width, event.height
        if w <= 1 or h <= 1:
            return

        self.canvas.delete("all")

        # 배경 이미지 스케일링
        if os.path.exists("eco-bg.png"):
            bg_img = Image.open("eco-bg.png").resize((w, h), Image.Resampling.LANCZOS)
            self.bg_photo = ImageTk.PhotoImage(bg_img)
            self.canvas.create_image(0, 0, image=self.bg_photo, anchor="nw")

        # 입력 폼 중앙 하단 배치
        self.canvas.create_window(w // 2, int(h * 0.62), window=self.container, anchor="center")

        # 하단 푸터 텍스트 배치
        footer_text = "이용약관   |   개인정보처리방침   |   문의하기"
        self.canvas.create_text(w // 2, h - 30, text=footer_text, fill="white", font=("Jua", 14))

    def show_error(self, msg):
        self.error_lbl.configure(text=msg)

    def sign_up(self):
        user_id = self.id_entry.get().strip()
        user_pw = self.pw_entry.get().strip()

        if not user_id:
            self.show_error("아이디를 입력해주세요.")
            return
        if len(user_id) > 14:
            self.show_error("아이디는 14자 이하로 입력해주세요.")
            return
        if not user_pw:
            self.show_error("비밀번호를 입력해주세요.")
            return

        users = self.master.users
        if user_id in users:
            self.show_error("이미 존재하는 아이디입니다.")
            return

        users[user_id] = {"password": user_pw, "coin": 0}
        save_users(users)
        self.on_login_success(user_id, 0)

    def login(self):
        user_id = self.id_entry.get().strip()
        user_pw = self.pw_entry.get().strip()

        users = self.master.users
        if user_id not in users:
            self.show_error("존재하지 않는 아이디입니다.")
            return
        if users[user_id]["password"] != user_pw:
            self.show_error("비밀번호가 다릅니다.")
            return

        self.on_login_success(user_id, users[user_id].get("coin", 0))

    def go_guest(self):
        self.on_login_success("게스트", 0)

if __name__ == "__main__":
    app = App()
    app.mainloop()