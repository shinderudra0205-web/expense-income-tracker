import sys
import datetime
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QLabel, QLineEdit, QPushButton, QComboBox, 
                             QStackedWidget, QScrollArea, QGraphicsDropShadowEffect, 
                             QFileDialog, QMessageBox, QFrame)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor, QFont

# --- STABLE & OPTIMIZED THEMES ---
THEME_DARK = """
    QMainWindow { background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #0F2027, stop:0.5 #203A43, stop:1 #2C5364); }
    QLabel { color: #FFFFFF; border: none; background: transparent; }
    QLineEdit, QComboBox { 
        background-color: rgba(0, 0, 0, 0.35); 
        color: white; 
        border-top: 2px solid rgba(0, 0, 0, 0.5); 
        border-bottom: 1px solid rgba(255, 255, 255, 0.2);
        border-left: 1px solid rgba(0, 0, 0, 0.3);
        border-right: 1px solid rgba(255, 255, 255, 0.05);
        border-radius: 15px; padding: 12px; font-size: 15px; min-height: 25px;
    }
    QComboBox::drop-down {
        subcontrol-origin: padding;
        subcontrol-position: center right;
        width: 35px;
        border: none;
        background: transparent;
    }
    QComboBox::down-arrow {
        image: none;
    }
    QComboBox QAbstractItemView { background-color: #1a323c; color: white; selection-background-color: #00D2FF; border-radius: 10px; }
    QScrollArea { border: none; background: transparent; }
    QScrollArea > QWidget > QWidget { background: transparent; }
"""

THEME_LIGHT = """
    QMainWindow { background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #8EC5FC, stop:1 #E0C3FC); }
    QLabel { color: #1E1E2C; border: none; background: transparent; }
    QLineEdit, QComboBox { 
        background-color: rgba(255, 255, 255, 0.6); 
        color: #1E1E2C; 
        border-top: 2px solid rgba(0, 0, 0, 0.15); 
        border-bottom: 1px solid rgba(255, 255, 255, 0.9);
        border-left: 1px solid rgba(0, 0, 0, 0.08);
        border-radius: 15px; padding: 12px; font-size: 15px; min-height: 25px;
    }
    QComboBox::drop-down {
        subcontrol-origin: padding;
        subcontrol-position: center right;
        width: 35px;
        border: none;
        background: transparent;
    }
    QComboBox::down-arrow {
        image: none;
    }
    QComboBox QAbstractItemView { background-color: #FFFFFF; color: black; selection-background-color: #00D2FF; border-radius: 10px; }
    QScrollArea { border: none; background: transparent; }
    QScrollArea > QWidget > QWidget { background: transparent; }
"""

class GlassCard(QFrame):
    def __init__(self, is_dark=True):
        super().__init__()
        self.setObjectName("glassCard") 
        self.shadow = QGraphicsDropShadowEffect(self)
        self.shadow.setBlurRadius(25)
        self.shadow.setXOffset(0)
        self.shadow.setYOffset(10)
        self.setGraphicsEffect(self.shadow)
        self.apply_theme(is_dark)

    def apply_theme(self, is_dark):
        bg_color = "rgba(20, 45, 55, 0.55)" if is_dark else "rgba(255, 255, 255, 0.65)"
        border = "rgba(255, 255, 255, 0.2)" if is_dark else "rgba(255, 255, 255, 0.8)"
        self.setStyleSheet(f"""
            QFrame#glassCard {{
                background-color: {bg_color};
                border-radius: 25px;
                border: 1px solid {border};
            }}
        """)
        self.shadow.setColor(QColor(0, 0, 0, 80 if is_dark else 30))

class Raised3DCard(QFrame):
    def __init__(self, is_dark=True):
        super().__init__()
        self.setObjectName("raisedCard") 
        self.shadow = QGraphicsDropShadowEffect(self)
        self.shadow.setBlurRadius(15)
        self.shadow.setXOffset(0)
        self.shadow.setYOffset(5)
        self.setGraphicsEffect(self.shadow)
        self.apply_theme(is_dark)

    def apply_theme(self, is_dark):
        grad = "qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 rgba(35, 70, 85, 0.8), stop:1 rgba(20, 40, 50, 0.8))" if is_dark else "qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 rgba(255, 255, 255, 1), stop:1 rgba(235, 243, 250, 1))"
        top_border = "rgba(255,255,255,0.25)" if is_dark else "rgba(255,255,255,1)"
        bottom_border = "rgba(0,0,0,0.4)" if is_dark else "rgba(0,0,0,0.1)"
        self.setStyleSheet(f"""
            QFrame#raisedCard {{
                background: {grad};
                border-radius: 15px;
                border-top: 1px solid {top_border};
                border-bottom: 2px solid {bottom_border};
            }}
        """)
        self.shadow.setColor(QColor(0, 0, 0, 60 if is_dark else 20))

def create_3d_button(text, color_top, color_bottom, text_color="white", radius=20, padding=10):
    btn = QPushButton(text)
    btn.setCursor(Qt.CursorShape.PointingHandCursor)
    btn.setStyleSheet(f"""
        QPushButton {{
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 {color_top}, stop:1 {color_bottom});
            color: {text_color};
            border-radius: {radius}px;
            font-size: 16px;
            font-weight: bold;
            padding: {padding}px;
            border-top: 1px solid rgba(255, 255, 255, 0.4);
            border-bottom: 3px solid rgba(0, 0, 0, 0.4);
        }}
        QPushButton:hover {{
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 {color_bottom}, stop:1 {color_top});
        }}
        QPushButton:pressed {{
            border-top: 3px solid rgba(0, 0, 0, 0.4);
            border-bottom: 1px solid rgba(255, 255, 255, 0.2);
            background: {color_bottom};
        }}
    """)
    
    shadow = QGraphicsDropShadowEffect(btn)
    shadow.setBlurRadius(12)
    shadow.setXOffset(0)
    shadow.setYOffset(6)
    shadow.setColor(QColor(0, 0, 0, 70))
    btn.setGraphicsEffect(shadow)
    
    return btn


class ExpenseTrackerApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Expense & Income Tracker (3D Glass)")
        self.is_dark_mode = True
        self.currency = "₹"
        self.transactions = []

        self.stacked_widget = QStackedWidget()
        self.setCentralWidget(self.stacked_widget)
        
        self.apply_theme()

        self.pages = {}
        for PageClass in [WelcomePage, LoginPage, CurrencyPage, RecordsPage, AddTransactionPage, DashboardPage, SettingsPage]:
            page = PageClass(self)
            self.stacked_widget.addWidget(page)
            self.pages[PageClass.__name__] = page

        self.show_page("WelcomePage")

    def apply_theme(self):
        self.setStyleSheet(THEME_DARK if self.is_dark_mode else THEME_LIGHT)
        for idx in range(self.stacked_widget.count()):
            page = self.stacked_widget.widget(idx)
            if hasattr(page, 'update_cards'):
                page.update_cards()

    def show_page(self, page_name, mode=None):
        if page_name == "RecordsPage":
            self.pages[page_name].refresh_data()
        elif page_name == "DashboardPage":
            self.pages[page_name].refresh_data(mode)
        
        current_page = self.pages[page_name]
        self.stacked_widget.setCurrentWidget(current_page)


# --- PAGE 0: Welcome / Splash Page ---
class WelcomePage(QWidget):
    def __init__(self, main_app):
        super().__init__()
        self.main_app = main_app
        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.card = GlassCard(main_app.is_dark_mode)
        self.card.setFixedWidth(450)
        self.card.setFixedHeight(360)
        card_layout = QVBoxLayout(self.card)
        card_layout.setContentsMargins(40, 40, 40, 40)
        
        title = QLabel("Welcome to\nExpense Tracker")
        title.setFont(QFont("Arial", 26, QFont.Weight.Bold))
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        desc = QLabel("Your ultimate companion for managing income and expenses effortlessly.")
        desc.setFont(QFont("Arial", 13))
        desc.setAlignment(Qt.AlignmentFlag.AlignCenter)
        desc.setWordWrap(True)
        desc.setStyleSheet("color: rgba(255,255,255,0.8);" if main_app.is_dark_mode else "color: #555;")
        
        card_layout.addWidget(title)
        card_layout.addSpacing(15)
        card_layout.addWidget(desc)
        card_layout.addStretch()

        btn = create_3d_button("Get Started ➔", "#00D2FF", "#0083B0")
        btn.clicked.connect(lambda: main_app.show_page("LoginPage"))
        card_layout.addWidget(btn)

        layout.addWidget(self.card)

    def update_cards(self):
        self.card.apply_theme(self.main_app.is_dark_mode)


# --- PAGE 1: Login & Signup Page ---
class LoginPage(QWidget):
    def __init__(self, main_app):
        super().__init__()
        self.main_app = main_app
        self.is_signup_mode = False

        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.card = GlassCard(main_app.is_dark_mode)
        self.card.setFixedWidth(450)
        self.card.setFixedHeight(480)
        self.card_layout = QVBoxLayout(self.card)
        self.card_layout.setContentsMargins(35, 25, 35, 25)
        
        self.rebuild_ui()
        layout.addWidget(self.card)

    def rebuild_ui(self):
        while self.card_layout.count():
            item = self.card_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

        title_text = "Sign Up" if self.is_signup_mode else "Login"
        self.title = QLabel(title_text)
        self.title.setFont(QFont("Arial", 22, QFont.Weight.Bold))
        self.title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.card_layout.addWidget(self.title)
        self.card_layout.addSpacing(10)

        self.user_input = QLineEdit(placeholderText="Username")
        self.pass_input = QLineEdit(placeholderText="Password")
        self.pass_input.setEchoMode(QLineEdit.EchoMode.Password)
        
        self.card_layout.addWidget(self.user_input)
        self.card_layout.addWidget(self.pass_input)
        self.card_layout.addSpacing(10)

        btn_text = "Create Account" if self.is_signup_mode else "Login"
        self.action_btn = create_3d_button(btn_text, "#00D2FF", "#0083B0")
        self.action_btn.clicked.connect(lambda: self.main_app.show_page("CurrencyPage"))
        self.card_layout.addWidget(self.action_btn)
        
        self.card_layout.addSpacing(10)
        
        social_lbl = QLabel("Or connect with")
        social_lbl.setFont(QFont("Arial", 11))
        social_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        social_lbl.setStyleSheet("color: rgba(255,255,255,0.6);" if self.main_app.is_dark_mode else "color: #777;")
        self.card_layout.addWidget(social_lbl)
        self.card_layout.addSpacing(5)

        social_lay = QHBoxLayout()
        social_lay.setAlignment(Qt.AlignmentFlag.AlignCenter)
        social_lay.setSpacing(15)
        
        def create_social_icon_btn(symbol, color_top, color_bottom):
            btn = QPushButton(symbol)
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            btn.setFixedSize(55, 40)
            btn.setFont(QFont("Arial", 16, QFont.Weight.Bold))
            btn.setStyleSheet(f"""
                QPushButton {{
                    background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 {color_top}, stop:1 {color_bottom});
                    color: white;
                    border-radius: 10px;
                    border-top: 1px solid rgba(255, 255, 255, 0.4);
                    border-bottom: 3px solid rgba(0, 0, 0, 0.4);
                }}
                QPushButton:hover {{
                    background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 {color_bottom}, stop:1 {color_top});
                }}
                QPushButton:pressed {{
                    border-top: 3px solid rgba(0, 0, 0, 0.4);
                    border-bottom: 1px solid rgba(255, 255, 255, 0.2);
                    background: {color_bottom};
                }}
            """)
            shadow = QGraphicsDropShadowEffect(btn)
            shadow.setBlurRadius(10)
            shadow.setXOffset(0)
            shadow.setYOffset(4)
            shadow.setColor(QColor(0, 0, 0, 60))
            btn.setGraphicsEffect(shadow)
            return btn

        google_btn = create_social_icon_btn("G", "#EA4335", "#C5221F")
        fb_btn = create_social_icon_btn("f", "#1877F2", "#165FE5")
        twitter_btn = create_social_icon_btn("X", "#1DA1F2", "#0C85D0")
        
        google_btn.clicked.connect(lambda: self.main_app.show_page("CurrencyPage"))
        fb_btn.clicked.connect(lambda: self.main_app.show_page("CurrencyPage"))
        twitter_btn.clicked.connect(lambda: self.main_app.show_page("CurrencyPage"))

        social_lay.addWidget(google_btn)
        social_lay.addWidget(fb_btn)
        social_lay.addWidget(twitter_btn)
        self.card_layout.addLayout(social_lay)

        self.card_layout.addSpacing(10)

        toggle_text = "Already have an account? Login" if self.is_signup_mode else "Don't have an account? Sign Up"
        self.toggle_btn = QPushButton(toggle_text)
        self.toggle_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.toggle_btn.setStyleSheet("""
            QPushButton { background: transparent; color: #00D2FF; border: none; font-size: 13px; font-weight: bold; }
            QPushButton:hover { color: #33DFFF; text-decoration: underline; }
        """)
        self.toggle_btn.clicked.connect(self.toggle_mode)
        self.card_layout.addWidget(self.toggle_btn, alignment=Qt.AlignmentFlag.AlignCenter)

    def toggle_mode(self):
        self.is_signup_mode = not self.is_signup_mode
        self.rebuild_ui()
        
    def update_cards(self):
        self.card.apply_theme(self.main_app.is_dark_mode)
        self.rebuild_ui()


# --- PAGE 2: Currency ---
class CurrencyPage(QWidget):
    def __init__(self, main_app):
        super().__init__()
        self.main_app = main_app
        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.card = GlassCard(main_app.is_dark_mode)
        self.card.setFixedWidth(450)
        self.card.setFixedHeight(300)
        card_layout = QVBoxLayout(self.card)
        card_layout.setContentsMargins(40, 40, 40, 40)

        title = QLabel("Choose Currency")
        title.setFont(QFont("Arial", 24, QFont.Weight.Bold))
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        card_layout.addWidget(title)
        card_layout.addStretch()
        self.combo = QComboBox()
        self.combo.addItems(["₹ INR  ▼", "$ USD  ▼", "€ EUR  ▼", "£ GBP  ▼"])
        card_layout.addWidget(self.combo)
        card_layout.addSpacing(15)

        btn = create_3d_button("Continue", "#00D2FF", "#0083B0")
        btn.clicked.connect(self.save)
        card_layout.addWidget(btn)
        card_layout.addStretch()
        layout.addWidget(self.card)

    def save(self):
        self.main_app.currency = self.combo.currentText()[0]
        self.main_app.show_page("RecordsPage")
        
    def update_cards(self):
        self.card.apply_theme(self.main_app.is_dark_mode)


# --- PAGE 3: Records / Home ---
class RecordsPage(QWidget):
    def __init__(self, main_app):
        super().__init__()
        self.main_app = main_app
        self.current_date = datetime.datetime.now()
        
        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(30, 20, 30, 30)

        top_layout = QHBoxLayout()
        top_layout.setAlignment(Qt.AlignmentFlag.AlignVCenter)

        menu_btn = create_3d_button("☰", "rgba(255,255,255,0.2)", "rgba(255,255,255,0.05)", radius=10, padding=0)
        menu_btn.setFixedSize(45, 45)
        menu_btn.clicked.connect(lambda: main_app.show_page("SettingsPage"))
        top_layout.addWidget(menu_btn)

        self.month_lbl = QLabel()
        self.month_lbl.setFixedHeight(45)
        self.month_lbl.setFont(QFont("Arial", 20, QFont.Weight.Bold))
        self.month_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        prev_btn = create_3d_button("〈", "rgba(255,255,255,0.2)", "rgba(255,255,255,0.05)", padding=0)
        prev_btn.setFixedSize(45, 45)
        prev_btn.clicked.connect(lambda: self.change_month(-1))
        
        next_btn = create_3d_button("〉", "rgba(255,255,255,0.2)", "rgba(255,255,255,0.05)", padding=0)
        next_btn.setFixedSize(45, 45)
        next_btn.clicked.connect(lambda: self.change_month(1))

        top_layout.addStretch()
        top_layout.addWidget(prev_btn)
        top_layout.addWidget(self.month_lbl)
        top_layout.addWidget(next_btn)
        top_layout.addStretch()

        self.search = QLineEdit(placeholderText="Search...")
        self.search.setFixedWidth(250)
        self.search.textChanged.connect(self.refresh_data)
        top_layout.addWidget(self.search)
        self.layout.addLayout(top_layout)

        self.summary_card = GlassCard(main_app.is_dark_mode)
        sum_layout = QHBoxLayout(self.summary_card)
        sum_layout.setContentsMargins(20, 15, 20, 15)
        
        self.lbl_exp = self.make_sum_lbl("Expense", "#FF829D") 
        self.lbl_inc = self.make_sum_lbl("Income", "#33DFFF")   
        self.lbl_tot = self.make_sum_lbl("Total", "white") 
        
        sum_layout.addLayout(self.lbl_exp[0])
        sum_layout.addLayout(self.lbl_inc[0])
        sum_layout.addLayout(self.lbl_tot[0])
        self.layout.addWidget(self.summary_card)

        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.scroll_widget = QWidget()
        self.scroll_layout = QVBoxLayout(self.scroll_widget)
        self.scroll_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.scroll.setWidget(self.scroll_widget)
        self.layout.addWidget(self.scroll)

        self.add_btn = create_3d_button("+", "#FFDE59", "#F4C430", "black", 30)
        self.add_btn.setParent(self)
        self.add_btn.setFixedSize(60, 60)
        self.add_btn.clicked.connect(lambda: main_app.show_page("AddTransactionPage"))

    def make_sum_lbl(self, title, color):
        lay = QVBoxLayout()
        lay.setAlignment(Qt.AlignmentFlag.AlignCenter)
        t = QLabel(title)
        t.setFont(QFont("Arial", 14, QFont.Weight.Bold))
        t.setStyleSheet("color: rgba(255,255,255,0.7);" if self.main_app.is_dark_mode else "color: #555;")
        v = QLabel("0.00")
        v.setFont(QFont("Arial", 26, QFont.Weight.Bold))
        v.setStyleSheet(f"color: {color};")
        lay.addWidget(t, alignment=Qt.AlignmentFlag.AlignCenter)
        lay.addWidget(v, alignment=Qt.AlignmentFlag.AlignCenter)
        return lay, v

    def change_month(self, diff):
        m, y = self.current_date.month + diff, self.current_date.year
        if m == 0: m, y = 12, y - 1
        elif m == 13: m, y = 1, y + 1
        self.current_date = self.current_date.replace(year=y, month=m, day=1)
        self.refresh_data()

    def refresh_data(self):
        self.month_lbl.setText(self.current_date.strftime("%B %Y"))
        target = f"{self.current_date.year}-{self.current_date.month:02d}"
        q = self.search.text().lower()
        
        filtered = [t for t in self.main_app.transactions if t['full_date'].startswith(target) and (q in t['category'].lower() or q in str(t['amount']))]
        
        t_inc = sum(t['amount'] for t in filtered if t['type'] == 'income')
        t_exp = sum(t['amount'] for t in filtered if t['type'] == 'expense')
        
        c = self.main_app.currency
        self.lbl_exp[1].setText(f"{c}{t_exp:,.2f}")
        self.lbl_inc[1].setText(f"{c}{t_inc:,.2f}")
        
        tot_color = "white" if self.main_app.is_dark_mode else "#1E1E2C"
        self.lbl_tot[1].setStyleSheet(f"color: {tot_color};")
        self.lbl_tot[1].setText(f"{c}{t_inc-t_exp:,.2f}")

        for i in reversed(range(self.scroll_layout.count())): 
            self.scroll_layout.itemAt(i).widget().setParent(None)

        for t in reversed(filtered):
            card = Raised3DCard(self.main_app.is_dark_mode)
            h = QHBoxLayout(card)
            
            d_lbl = QLabel(t['display_date'])
            cat_lbl = QLabel(t['category'])
            cat_lbl.setFont(QFont("Arial", 18, QFont.Weight.Bold))
            
            left = QVBoxLayout()
            left.addWidget(d_lbl)
            left.addWidget(cat_lbl)
            
            amt_lbl = QLabel(f"{'+' if t['type']=='income' else '-'}{c}{t['amount']:,.2f}")
            amt_lbl.setFont(QFont("Arial", 20, QFont.Weight.Bold))
            amt_lbl.setStyleSheet(f"color: {'#33DFFF' if t['type']=='income' else '#FF829D'};")
            
            h.addLayout(left)
            h.addStretch()
            h.addWidget(amt_lbl)
            self.scroll_layout.addWidget(card)

    def resizeEvent(self, event):
        self.add_btn.move(self.width() - 90, self.height() - 90)
        super().resizeEvent(event)
        
    def update_cards(self):
        self.summary_card.apply_theme(self.main_app.is_dark_mode)
        self.refresh_data()


# --- PAGE 4: Add Transaction ---
class AddTransactionPage(QWidget):
    def __init__(self, main_app):
        super().__init__()
        self.main_app = main_app
        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(30, 20, 30, 30) 
        
        head = QHBoxLayout()
        back = create_3d_button("← Back", "rgba(255,255,255,0.2)", "rgba(255,255,255,0.05)", padding=0)
        back.setFixedHeight(45)
        back.setFixedWidth(80)
        back.clicked.connect(lambda: main_app.show_page("RecordsPage"))
        
        title = QLabel("Add Transactions")
        title.setFixedHeight(45)
        title.setFont(QFont("Arial", 24, QFont.Weight.Bold))
        
        btn_inc = create_3d_button("Income Dash ➔", "#33DFFF", "#00D2FF", "black")
        btn_inc.setFixedHeight(45)
        btn_inc.clicked.connect(lambda: main_app.show_page("DashboardPage", "income"))
        
        btn_exp = create_3d_button("Expense Dash ➔", "#FF829D", "#FF6384", "white")
        btn_exp.setFixedHeight(45)
        btn_exp.clicked.connect(lambda: main_app.show_page("DashboardPage", "expense"))
        
        head.addWidget(back, alignment=Qt.AlignmentFlag.AlignVCenter)
        head.addWidget(title, alignment=Qt.AlignmentFlag.AlignVCenter)
        head.addStretch()
        head.addWidget(btn_inc, alignment=Qt.AlignmentFlag.AlignVCenter)
        head.addWidget(btn_exp, alignment=Qt.AlignmentFlag.AlignVCenter)
        self.layout.addLayout(head)
        self.layout.addSpacing(10)

        forms = QHBoxLayout()
        
        self.exp_card = GlassCard(main_app.is_dark_mode)
        self.exp_card.setMaximumHeight(380) 
        e_lay = QVBoxLayout(self.exp_card)
        e_lay.setContentsMargins(40, 40, 40, 40)
        e_lbl = QLabel("Add Expense")
        e_lbl.setFont(QFont("Arial", 22, QFont.Weight.Bold))
        e_lbl.setStyleSheet("color: #FF829D;")
        e_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        e_lay.addWidget(e_lbl)
        e_lay.addStretch()
        
        self.e_cat = QComboBox()
        self.e_cat.addItems(["Food  ▼", "Transport  ▼", "Shopping  ▼", "Bills  ▼", "Others  ▼"])
        self.e_amt = QLineEdit(placeholderText="Amount (e.g. 650)")
        
        e_lay.addWidget(self.e_cat)
        e_lay.addSpacing(10)
        e_lay.addWidget(self.e_amt)
        e_lay.addSpacing(20)
        
        e_btn = create_3d_button("Add Expense", "#FF829D", "#FF6384")
        e_btn.clicked.connect(lambda: self.save("expense"))
        e_lay.addWidget(e_btn)
        
        self.inc_card = GlassCard(main_app.is_dark_mode)
        self.inc_card.setMaximumHeight(380) 
        i_lay = QVBoxLayout(self.inc_card)
        i_lay.setContentsMargins(40, 40, 40, 40)
        i_lbl = QLabel("Add Income")
        i_lbl.setFont(QFont("Arial", 22, QFont.Weight.Bold))
        i_lbl.setStyleSheet("color: #33DFFF;")
        i_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        i_lay.addWidget(i_lbl)
        i_lay.addStretch()
        
        self.i_cat = QComboBox()
        self.i_cat.addItems(["Salary  ▼", "Freelance  ▼", "Investments  ▼", "Gifts  ▼", "Others  ▼"])
        self.i_amt = QLineEdit(placeholderText="Amount (e.g. 5000)")
        
        i_lay.addWidget(self.i_cat)
        i_lay.addSpacing(10)
        i_lay.addWidget(self.i_amt)
        i_lay.addSpacing(20)
        
        i_btn = create_3d_button("Add Income", "#33DFFF", "#00D2FF", "black")
        i_btn.clicked.connect(lambda: self.save("income"))
        i_lay.addWidget(i_btn)

        forms.addWidget(self.exp_card)
        forms.addWidget(self.inc_card)
        self.layout.addLayout(forms)
        
        self.layout.addStretch()

    def save(self, mode):
        amt_field = self.e_amt if mode == "expense" else self.i_amt
        cat_field = self.e_cat if mode == "expense" else self.i_cat
        try:
            amt = float(amt_field.text())
            now = datetime.datetime.now()
            raw_cat = cat_field.currentText().replace("  ▼", "").strip()
            self.main_app.transactions.append({
                "type": mode, "category": raw_cat, "amount": amt,
                "full_date": now.strftime("%Y-%m-%d"), "display_date": now.strftime("%b %d, %A")
            })
            amt_field.clear()
            QMessageBox.information(self, "Success", f"{mode.capitalize()} added successfully!")
        except:
            QMessageBox.warning(self, "Error", "Please enter a valid number.")

    def update_cards(self):
        self.exp_card.apply_theme(self.main_app.is_dark_mode)
        self.inc_card.apply_theme(self.main_app.is_dark_mode)


# --- PAGE 5: Dashboard ---
class DashboardPage(QWidget):
    def __init__(self, main_app):
        super().__init__()
        self.main_app = main_app
        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(30, 20, 30, 30)

        head = QHBoxLayout()
        back = create_3d_button("← Back", "rgba(255,255,255,0.2)", "rgba(255,255,255,0.05)", padding=0)
        back.setFixedHeight(45)
        back.setFixedWidth(80)
        back.clicked.connect(lambda: main_app.show_page("AddTransactionPage"))
        
        self.title = QLabel("Dashboard")
        self.title.setFixedHeight(45)
        self.title.setFont(QFont("Arial", 24, QFont.Weight.Bold))
        
        head.addWidget(back, alignment=Qt.AlignmentFlag.AlignVCenter)
        head.addWidget(self.title, alignment=Qt.AlignmentFlag.AlignVCenter)
        head.addStretch()
        self.layout.addLayout(head)
        self.layout.addSpacing(10)

        self.cards_lay = QHBoxLayout()
        self.layout.addLayout(self.cards_lay)
        
        self.chart_card = GlassCard(main_app.is_dark_mode)
        self.chart_card.setMaximumHeight(450)
        self.chart_lay = QVBoxLayout(self.chart_card)
        self.layout.addWidget(self.chart_card)
        
        self.layout.addStretch()

    def refresh_data(self, mode):
        self.title.setText(f"{mode.capitalize()} Dashboard")
        
        for i in reversed(range(self.cards_lay.count())): 
            self.cards_lay.itemAt(i).widget().setParent(None)
        for i in reversed(range(self.chart_lay.count())): 
            self.chart_lay.itemAt(i).widget().setParent(None)

        filtered = [t for t in self.main_app.transactions if t['type'] == mode]
        tot = sum(t['amount'] for t in filtered)
        c = self.main_app.currency

        c1 = Raised3DCard(self.main_app.is_dark_mode)
        c1.setFixedHeight(140)
        l1 = QVBoxLayout(c1)
        l1.setAlignment(Qt.AlignmentFlag.AlignCenter)
        lbl1 = QLabel(f"Total {mode.capitalize()}")
        lbl1.setFont(QFont("Arial", 16))
        v1 = QLabel(f"{c} {tot:,.2f}")
        v1.setFont(QFont("Arial", 32, QFont.Weight.Bold))
        v1.setStyleSheet(f"color: {'#33DFFF' if mode=='income' else '#FF6384'};")
        l1.addWidget(lbl1, alignment=Qt.AlignmentFlag.AlignCenter)
        l1.addWidget(v1, alignment=Qt.AlignmentFlag.AlignCenter)
        self.cards_lay.addWidget(c1)

        c2 = Raised3DCard(self.main_app.is_dark_mode)
        c2.setFixedHeight(140)
        l2 = QVBoxLayout(c2)
        l2.setAlignment(Qt.AlignmentFlag.AlignCenter)
        lbl2 = QLabel("Transactions")
        lbl2.setFont(QFont("Arial", 16))
        v2 = QLabel(f"{len(filtered)}")
        v2.setFont(QFont("Arial", 32, QFont.Weight.Bold))
        l2.addWidget(lbl2, alignment=Qt.AlignmentFlag.AlignCenter)
        l2.addWidget(v2, alignment=Qt.AlignmentFlag.AlignCenter)
        self.cards_lay.addWidget(c2)

        if not filtered:
            empty_lbl = QLabel("No data to display.")
            empty_lbl.setFont(QFont("Arial", 16))
            empty_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
            self.chart_lay.addWidget(empty_lbl)
            return

        cat_totals = {}
        for t in filtered: cat_totals[t['category']] = cat_totals.get(t['category'], 0) + t['amount']
        
        fig, ax = plt.subplots(figsize=(5,3))
        fig.patch.set_alpha(0.0) 
        ax.patch.set_alpha(0.0)
        
        cmap = {'Food': '#FF6384', 'Transport': '#F6AD55', 'Shopping': '#D69E2E', 'Bills': '#FF4B4B'} if mode=="expense" else {'Salary': '#33DFFF', 'Freelance': '#45B7D1', 'Investments': '#96CEB4'}
        colors = [cmap.get(k, '#999999') for k in cat_totals.keys()]

        ax.pie(cat_totals.values(), colors=colors, startangle=90, wedgeprops=dict(width=0.3))
        txt_color = 'white' if self.main_app.is_dark_mode else '#1E1E2C'
        plt.text(0, 0, f"{c}{tot:,.0f}", ha='center', va='center', color=txt_color, fontsize=12, fontweight='bold')
        
        canvas = FigureCanvas(fig)
        canvas.setStyleSheet("background: transparent;")
        
        h = QHBoxLayout()
        h.addWidget(canvas)
        
        leg = QVBoxLayout()
        leg.setAlignment(Qt.AlignmentFlag.AlignCenter)
        for i, (k, v) in enumerate(cat_totals.items()):
            row = QLabel(f"● {k}   {c}{v:,.2f}")
            row.setFont(QFont("Arial", 16, QFont.Weight.Bold))
            row.setStyleSheet(f"color: {colors[i]};")
            leg.addWidget(row)
        h.addLayout(leg)
        self.chart_lay.addLayout(h)

    def update_cards(self):
        self.chart_card.apply_theme(self.main_app.is_dark_mode)


# --- PAGE 6: Settings ---
class SettingsPage(QWidget):
    def __init__(self, main_app):
        super().__init__()
        self.main_app = main_app
        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(30, 20, 30, 30)

        head = QHBoxLayout()
        back = create_3d_button("← Back", "rgba(255,255,255,0.2)", "rgba(255,255,255,0.05)", padding=0)
        back.setFixedHeight(45)
        back.setFixedWidth(80)
        back.clicked.connect(lambda: main_app.show_page("RecordsPage"))
        
        title = QLabel("Settings")
        title.setFixedHeight(45)
        title.setFont(QFont("Arial", 24, QFont.Weight.Bold))
        
        head.addWidget(back, alignment=Qt.AlignmentFlag.AlignVCenter)
        head.addWidget(title, alignment=Qt.AlignmentFlag.AlignVCenter)
        head.addStretch()
        self.layout.addLayout(head)
        self.layout.addSpacing(10)

        self.card = GlassCard(main_app.is_dark_mode)
        self.card.setMaximumHeight(380)
        c_lay = QVBoxLayout(self.card)
        c_lay.setContentsMargins(40,40,40,40)

        app_lbl = QLabel("Appearance")
        app_lbl.setFont(QFont("Arial", 18, QFont.Weight.Bold))
        c_lay.addWidget(app_lbl)
        
        self.theme_combo = QComboBox()
        self.theme_combo.addItems(["Dark  ▼", "Light  ▼"])
        self.theme_combo.currentTextChanged.connect(self.change_theme_event)
        c_lay.addWidget(self.theme_combo)
        c_lay.addSpacing(25)

        data_lbl = QLabel("Data Management")
        data_lbl.setFont(QFont("Arial", 18, QFont.Weight.Bold))
        c_lay.addWidget(data_lbl)
        
        exp_btn = create_3d_button("Export Data", "#33DFFF", "#00D2FF", "black")
        exp_btn.clicked.connect(self.export)
        del_btn = create_3d_button("Reset Data", "#FF829D", "#FF4B4B", "white")
        del_btn.clicked.connect(self.reset)
        c_lay.addWidget(exp_btn)
        c_lay.addWidget(del_btn)
        
        self.layout.addWidget(self.card)
        self.layout.addStretch()

    def change_theme_event(self, text):
        clean_text = text.replace("  ▼", "").strip()
        self.main_app.is_dark_mode = (clean_text == "Dark")
        self.main_app.apply_theme()

    def export(self):
        if not self.main_app.transactions:
            QMessageBox.warning(self, "Error", "No data to export.")
            return
            
        file_filter = "Text Files (*.txt);;All Files (*)"
        path, _ = QFileDialog.getSaveFileName(self, "Save Data", "", file_filter)
        if path:
            try:
                curr = self.main_app.currency
                t_inc = sum(t['amount'] for t in self.main_app.transactions if t['type'] == 'income')
                t_exp = sum(t['amount'] for t in self.main_app.transactions if t['type'] == 'expense')
                with open(path, "w", encoding="utf-8") as file:
                    file.write("=== MY MONEY TRACKER ===\n")
                    file.write(f"Total Income:  {curr} {t_inc:,.2f}\nTotal Expense: {curr} {t_exp:,.2f}\nNet Balance:   {curr} {(t_inc - t_exp):,.2f}\n")
                    file.write("-" * 50 + "\n")
                    for t in self.main_app.transactions:
                        sign = "+" if t['type'] == 'income' else "-"
                        file.write(f"{t['full_date']} | {t['category']} | {sign}{curr}{t['amount']}\n")
                QMessageBox.information(self, "Success", "Data exported successfully.")
            except Exception as e:
                QMessageBox.warning(self, "Error", f"Could not save file: {e}")

    def reset(self):
        ans = QMessageBox.question(self, "Confirm", "Erase all data?", QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        if ans == QMessageBox.StandardButton.Yes:
            self.main_app.transactions = []
            QMessageBox.information(self, "Success", "Data erased.")
            
    def update_cards(self):
        self.card.apply_theme(self.main_app.is_dark_mode)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ExpenseTrackerApp()
    window.showMaximized()
    sys.exit(app.exec())