import customtkinter as ctk

class HomeScreen(ctk.CTkFrame):
    def __init__(self, master, username="게스트", coin=0, go_login_cb=None):
        super().__init__(master, fg_color="#eef8e8")
        self.master = master
        self.username = username
        self.coin = coin
        self.go_login_cb = go_login_cb

        self.setup_ui()

    def setup_ui(self):
        # 창 크기에 맞춰 꽉 차도록 폭 고정 해제 (fill="both", expand=True)
        container = ctk.CTkScrollableFrame(self, fg_color="#f8fff4", corner_radius=0)
        container.pack(expand=True, fill="both")

        # =======================
        # 상단 헤더 (프로필 & 코인)
        # =======================
        header = ctk.CTkFrame(container, fg_color="#48b04f", corner_radius=25)
        header.pack(fill="x", padx=15, pady=15)

        top_frame = ctk.CTkFrame(header, fg_color="transparent")
        top_frame.pack(fill="x", padx=15, pady=12)

        # 아바타
        avatar = ctk.CTkLabel(top_frame, text="🌱", font=("Jua", 32), fg_color="white", width=55, height=55, corner_radius=28)
        avatar.pack(side="left")

        # 유저 정보
        user_info = ctk.CTkFrame(top_frame, fg_color="transparent")
        user_info.pack(side="left", padx=12)

        lbl_name = ctk.CTkLabel(user_info, text=f"{self.username}님", font=("Jua", 22, "bold"), text_color="white")
        lbl_name.pack(anchor="w")

        lbl_sub = ctk.CTkLabel(user_info, text="오늘도 친환경 소비!", font=("Jua", 13), text_color="#dff6d9")
        lbl_sub.pack(anchor="w")

        # 코인 표시
        coin_lbl = ctk.CTkLabel(top_frame, text=f"🪙 {self.coin}", font=("Jua", 17, "bold"), fg_color="white", text_color="#3a8b37", corner_radius=18, width=100, height=40)
        coin_lbl.pack(side="right")

        # 환영 문구
        lbl_welcome_title = ctk.CTkLabel(header, text="오늘은 무엇을 살까요?", font=("Jua", 24, "bold"), text_color="white")
        lbl_welcome_title.pack(anchor="w", padx=18, pady=(12, 0))

        lbl_welcome_sub = ctk.CTkLabel(header, text="친환경 제품을 찾아보고 지구를 지켜보세요.", font=("Jua", 14), text_color="#eef8e8")
        lbl_welcome_sub.pack(anchor="w", padx=18, pady=(2, 18))

        # =======================
        # 검색창
        # =======================
        search_frame = ctk.CTkFrame(container, fg_color="white", corner_radius=28)
        search_frame.pack(fill="x", padx=15, pady=10)

        search_entry = ctk.CTkEntry(search_frame, placeholder_text="제품명을 입력하세요...", border_width=0, fg_color="transparent", font=("Jua", 16), text_color="#333333")
        search_entry.pack(side="left", fill="x", expand=True, padx=18, pady=10)

        btn_search = ctk.CTkButton(search_frame, text="🔍", width=45, height=45, corner_radius=22, fg_color="#4CAF50", hover_color="#3ca63d")
        btn_search.pack(side="right", padx=6)

        # =======================
        # 오늘의 추천
        # =======================
        ctk.CTkLabel(container, text="🌱 오늘의 추천", font=("Jua", 20, "bold"), text_color="#2f5f30").pack(anchor="w", padx=18, pady=(18, 6))

        card = ctk.CTkFrame(container, fg_color="white", corner_radius=22)
        card.pack(fill="x", padx=15, pady=5)

        prod_img = ctk.CTkLabel(card, text="🪥", font=("Jua", 45), fg_color="#dff6d9", width=90, height=90, corner_radius=18)
        prod_img.pack(side="left", padx=15, pady=15)

        prod_info = ctk.CTkFrame(card, fg_color="transparent")
        prod_info.pack(side="left", fill="both", expand=True, pady=12)

        ctk.CTkLabel(prod_info, text="대나무 칫솔", font=("Jua", 20, "bold"), text_color="#2f5f30").pack(anchor="w")
        ctk.CTkLabel(prod_info, text="⭐ 친환경 점수 : 95", font=("Jua", 14), text_color="#666666").pack(anchor="w", pady=2)
        ctk.CTkLabel(prod_info, text="🌍 CO₂ 1.2kg 절감", font=("Jua", 15, "bold"), text_color="#4CAF50").pack(anchor="w")

        btn_compare = ctk.CTkButton(container, text="비교하기", fg_color="#49b043", hover_color="#3ca63d", corner_radius=15, font=("Jua", 17, "bold"), height=45)
        btn_compare.pack(fill="x", padx=15, pady=(2, 12))

        # =======================
        # 오늘의 미션
        # =======================
        ctk.CTkLabel(container, text="🎯 오늘의 미션", font=("Jua", 20, "bold"), text_color="#2f5f30").pack(anchor="w", padx=18, pady=(18, 6))

        mission_card = ctk.CTkFrame(container, fg_color="#d9f8c8", corner_radius=22)
        mission_card.pack(fill="x", padx=15, pady=5)

        ctk.CTkLabel(mission_card, text="친환경 제품 3개 비교하기", font=("Jua", 18, "bold"), text_color="#2f5f30").pack(anchor="w", padx=18, pady=(15, 2))
        ctk.CTkLabel(mission_card, text="진행률 35%", font=("Jua", 13), text_color="#555555").pack(anchor="w", padx=18)

        progress_bar = ctk.CTkProgressBar(mission_card, progress_color="#55c64d", fg_color="white", height=14)
        progress_bar.set(0.35)
        progress_bar.pack(fill="x", padx=18, pady=(6, 18))

        # =======================
        # 오늘의 기록
        # =======================
        ctk.CTkLabel(container, text="📊 오늘의 기록", font=("Jua", 20, "bold"), text_color="#2f5f30").pack(anchor="w", padx=18, pady=(18, 6))

        stats_frame = ctk.CTkFrame(container, fg_color="transparent")
        stats_frame.pack(fill="x", padx=15, pady=5)

        stat1 = ctk.CTkFrame(stats_frame, fg_color="white", corner_radius=18)
        stat1.pack(side="left", fill="both", expand=True, padx=(0, 6))
        ctk.CTkLabel(stat1, text="절감한 탄소", font=("Jua", 13), text_color="#777777").pack(pady=(12, 0))
        ctk.CTkLabel(stat1, text="4.3kg", font=("Jua", 22, "bold"), text_color="#4CAF50").pack(pady=(0, 12))

        stat2 = ctk.CTkFrame(stats_frame, fg_color="white", corner_radius=18)
        stat2.pack(side="right", fill="both", expand=True, padx=(6, 0))
        ctk.CTkLabel(stat2, text="획득 코인", font=("Jua", 13), text_color="#777777").pack(pady=(12, 0))
        ctk.CTkLabel(stat2, text=str(self.coin), font=("Jua", 22, "bold"), text_color="#4CAF50").pack(pady=(0, 12))

        # 하단 여백 추가
        ctk.CTkFrame(container, fg_color="transparent", height=20).pack()

        # =======================
        # 하단 탭 메뉴
        # =======================
        nav_frame = ctk.CTkFrame(self, fg_color="white", height=75, corner_radius=22)
        nav_frame.pack(fill="x", side="bottom")

        items = [("🏠", "홈"), ("🔍", "검색"), ("🏝️", "내 섬"), ("🛒", "상점"), ("👤", "마이")]
        for icon, text in items:
            btn = ctk.CTkButton(nav_frame, text=f"{icon}\n{text}", font=("Jua", 13), fg_color="transparent", text_color="#666666", hover_color="#eef8e8")
            btn.pack(side="left", expand=True, fill="both")