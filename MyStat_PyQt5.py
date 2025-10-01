import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QHBoxLayout, QVBoxLayout,
    QLabel, QPushButton, QSizePolicy, QFrame, QListWidget, QListWidgetItem,
    QGridLayout, QSpacerItem, QCalendarWidget, QStackedWidget
)
from PyQt5.QtGui import QFont, QColor, QPalette,QPixmap
from PyQt5.QtCore import Qt
from matplotlib.figure import Figure
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas

# Попытка импортировать данные из ваших парсеров — если нет, поставить заглушки
try:
    from parsing_mystat_mark import marks
except Exception:
    marks = "—"
try:
    from raspesania import second_last
except Exception:
    name_spec = "no"

try:
    from parsing_mystat_задания_к_выполнению import count
except Exception:
    count = 0

try:
    from visits import attendance_percent
except Exception:
    count = 0

try:
    from total_avarege_point import total_averag
except Exception:
    count = 0




class Card(QFrame):
    def __init__(self, title: str, value: str, color="#2b2b2b"):
        super().__init__()
        self.setObjectName("card")
        self.setStyleSheet(f"""
            QFrame#card {{
                background: {color};
                border-radius: 10px;
                color: white;
            }}
            QLabel {{ color: white; }}
        """)
        self.setMinimumHeight(80)
        layout = QVBoxLayout()
        layout.setContentsMargins(12, 8, 12, 8)
        t = QLabel(title)
        t.setStyleSheet("color: #bfc7d6;")
        t.setFont(QFont("Arial", 10))
        v = QLabel(str(value))
        v.setFont(QFont("Arial", 20, QFont.Bold))
        layout.addWidget(t)
        layout.addWidget(v)
        layout.addStretch()
        self.setLayout(layout)


class SmallStat(QFrame):
    def __init__(self, title: str, value: str):
        super().__init__()
        self.setStyleSheet("""
            QFrame { background: transparent; }
            QLabel { color: white; }
        """)
        layout = QVBoxLayout()
        layout.setContentsMargins(6, 4, 6, 4)
        t = QLabel(title)
        t.setStyleSheet("color: #bfc7d6;")
        t.setFont(QFont("Arial", 9))
        v = QLabel(str(value))
        v.setFont(QFont("Arial", 14, QFont.Bold))
        layout.addWidget(t)
        layout.addWidget(v)
        self.setLayout(layout)


class MplCanvas(FigureCanvas):
    def __init__(self, parent=None, width=4.5, height=2.5, dpi=100):
        fig = Figure(figsize=(width, height), dpi=dpi, tight_layout=True)
        self.axes = fig.add_subplot(111)
        super().__init__(fig)
        if parent is not None:
            self.setParent(parent)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("MyStat — Demo (PyQt5)")
        self.resize(1200, 780)
        self._set_dark_palette()

        # Центральный виджет и основной layout
        central = QWidget()
        central_layout = QHBoxLayout()
        central_layout.setContentsMargins(0, 0, 0, 0)
        central.setLayout(central_layout)
        self.setCentralWidget(central)

        # Сайдбар
        sidebar = self._create_sidebar()
        central_layout.addWidget(sidebar, 1)

        # Правое основное пространство: вертикальный layout с top bar и контентом
        main_container = QWidget()
        main_vlayout = QVBoxLayout()
        main_vlayout.setContentsMargins(12, 12, 12, 12)
        main_container.setLayout(main_vlayout)
        central_layout.addWidget(main_container, 5)

        # Стек страниц (создаём ДО добавления страниц)
        self.stack = QStackedWidget()
        # Создаём страницы
        self.main_dashboard = self._create_main_dashboard()
        self.hw_page = self._create_hw_page()
        self.materials_page = self._create_materials_page()
        self.payment_page = self._create_payment_page()

        # Добавляем страницы в стек
        self.stack.addWidget(self.main_dashboard)
        self.stack.addWidget(self.hw_page)
        self.stack.addWidget(self.materials_page)
        self.stack.addWidget(self.payment_page)

        # Верхняя панель
        top_bar = self._create_topbar()
        main_vlayout.addWidget(top_bar)

        # Добавляем стек под топбар
        main_vlayout.addWidget(self.stack)

    def _create_sidebar(self):
        side = QFrame()
        side.setFixedWidth(84)
        side.setStyleSheet("QFrame { background: #11131a; }")
        v = QVBoxLayout(side)
        v.setContentsMargins(8, 8, 8, 8)

    def _create_sidebar(self):
        side = QFrame()
        side.setFixedWidth(84)
        side.setStyleSheet("QFrame { background: #11131a; }")
        v = QVBoxLayout(side)
        v.setContentsMargins(8, 8, 8, 8)

        buttons = [
            ("≡", self.toggle_menu),
            ("🏠", lambda: self.stack.setCurrentWidget(self.main_dashboard)),
            ("📝", lambda: self.stack.setCurrentWidget(self.hw_page)),
            ("📖", lambda: self.stack.setCurrentWidget(self.materials_page)),
            ("💳", lambda: self.stack.setCurrentWidget(self.payment_page)),
        ]

        for icon_text, callback in buttons:
            b = QPushButton(icon_text)
            b.setFixedSize(60, 52)
            b.setStyleSheet("""
                QPushButton {
                    border: none;
                    color: #bfc7d6;
                    background: transparent;
                    font-size: 20px;
                }
                QPushButton:hover {
                    background: #1f2a3a;
                    color: white;
                    border-radius: 8px;
                }
            """)
            b.clicked.connect(callback)
            v.addWidget(b)

        v.addStretch()
        return side
    def _set_dark_palette(self):
        p = QPalette()
        p.setColor(QPalette.Window, QColor("#0f1114"))
        p.setColor(QPalette.WindowText, Qt.white)
        p.setColor(QPalette.Base, QColor("#0f1114"))
        p.setColor(QPalette.AlternateBase, QColor("#11131a"))
        p.setColor(QPalette.Text, Qt.white)
        p.setColor(QPalette.Button, QColor("#11131a"))
        p.setColor(QPalette.ButtonText, Qt.white)
        self.setPalette(p)

    def _plot_demo(self, ax):
        import numpy as np

        x = np.arange(1, 13)
        y = np.array([8, 9, 10, 11, 10, 12, 11, 12, 12, 11, 12, 12])
        
        ax.plot(x, y, marker="o", linewidth=2, color="#4fb0ff")
        ax.fill_between(x, y - 0.5, y + 0.5, color="#4fb0ff", alpha=0.12)
        ax.set_ylim(1, 12)
        ax.set_ylabel("Баллы")
        ax.grid(alpha=0.18)
        ax.set_xticks(x)
        ax.set_xticklabels([str(i) for i in x])
        
        for spine in ax.spines.values():
            spine.set_visible(False)



    def toggle_menu(self):
        print("Меню пока не реализовано")

    def _create_topbar(self):
        top = QFrame()
        top.setFixedHeight(64)
        top.setStyleSheet("QFrame { background: transparent; }")
        h = QHBoxLayout(top)
        h.setContentsMargins(6, 6, 6, 6)
        title = QLabel("MyStat")
        title.setFont(QFont("Arial", 14, QFont.Bold))
        title.setStyleSheet("color: #eaf2ff;")
        h.addWidget(title)
        h.addStretch()
        
        profile = QLabel()
        profile.setStyleSheet("color: #bfc7d6;")
        profile.setText('<img src="user.png" width="50" height="50"> User')
        h.addWidget(profile)

        return top
    

    def _create_main_dashboard(self):
        page = QWidget()
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(12)
        page.setLayout(main_layout)

        # Контентная область (grid)
        content_widget = QWidget()
        content_grid = QGridLayout()
        content_grid.setSpacing(14)
        content_grid.setContentsMargins(0, 0, 0, 0)
        content_widget.setLayout(content_grid)

        # Карточки
        content_grid.addWidget(Card("Задания к выполнению", str(count)), 0, 0)
        content_grid.addWidget(Card("Задания просрочено", "20/23", color="#3a2b2b"), 0, 1)
        content_grid.addWidget(Card("Средний балл", str(total_averag), color="#27303d"), 0, 2)
        content_grid.addWidget(Card("Посещаемость", f"{attendance_percent:.2f}%", color="#263d2b"), 0, 3)

        

        # График
        graph_card = QFrame()
        graph_card.setStyleSheet("QFrame { background: #1f2430; border-radius: 10px; color: white; }")
        graph_layout = QVBoxLayout(graph_card)
        graph_layout.setContentsMargins(12, 12, 12, 12)
        graph_title = QLabel("Оценки за семестр")
        graph_title.setStyleSheet("color: #dbe6ff;")
        graph_title.setFont(QFont("Arial", 12, QFont.Bold))
        graph_layout.addWidget(graph_title)

        sc = MplCanvas(self, width=8, height=3)
        self._plot_demo(sc.axes)
        graph_layout.addWidget(sc)
        content_grid.addWidget(graph_card, 1, 0, 1, 3)

        # Правая колонка
        right_col_widget = QWidget()
        right_col = QVBoxLayout()
        right_col.setContentsMargins(0, 0, 0, 0)
        right_col.setSpacing(12)
        right_col_widget.setLayout(right_col)

        leaders_card = QFrame()
        leaders_card.setStyleSheet("QFrame { background: #1f2430; border-radius: 10px; color: white; }")
        l_layout = QVBoxLayout(leaders_card)
        l_layout.setContentsMargins(12, 12, 12, 12)
        l_title = QLabel("Таблица лидеров")
        l_title.setFont(QFont("Arial", 11, QFont.Bold))
        l_title.setStyleSheet("color: #dbe6ff;")
        l_layout.addWidget(l_title)
        leaders = QListWidget()
        leaders.setStyleSheet("""
            QListWidget { background: transparent; color: white; border: none; }
            QListWidget::item { padding: 8px; }
        """)
        demo_names = [
            "Утембаева Аксулу-1825",
            "Форостян Матвей-1636",
            "Лысенко Кирилл-1563",
            "Калпакова Лунара-1453",
            "Айжаыков Елдос – 1370",
            "Абдурахман Искендер - 1362"
        ]
        for n in demo_names:
            leaders.addItem(QListWidgetItem(n))
        l_layout.addWidget(leaders)
        
        right_col.addWidget(leaders_card)

        schedule_card = QFrame()
        schedule_card.setStyleSheet("QFrame { background: #1f2430; border-radius: 10px; color: white; }")
        s_layout = QVBoxLayout(schedule_card)
        s_layout.setContentsMargins(12, 12, 12, 12)
        s_title = QLabel("Расписание на сегодня")
        s_title.setFont(QFont("Arial", 11, QFont.Bold))
        s_title.setStyleSheet("color: #dbe6ff;")
        s_layout.addWidget(s_title)
        s_label = QLabel(f"{second_last['subject_name'],second_last['teacher_name']}\n18:30 - 21:50 | ауд. 508")
        s_label.setStyleSheet("color: #cbd6e6;")
        s_layout.addWidget(s_label)
        right_col.addWidget(schedule_card)

        # Календарь
        calendar = QCalendarWidget()
        calendar.setGridVisible(True)
        calendar.setStyleSheet("""
            QCalendarWidget QWidget {
                background-color: #1f2430;
                color: white;
            }
            QCalendarWidget QAbstractItemView:enabled {
                background-color: #1f2430;
                color: red;
            }
        """)
        right_col.addWidget(calendar)

               
        mini_box = QHBoxLayout()

       
        stat1 = SmallStat("Классная работа", marks)
        stat2 = SmallStat("Самостоятельная", "7.9")
        stat3 = SmallStat("Тесты", "12")

        
        card_style = """
            background-color: #292929;       /* Голубой фон */
            border-radius: 10px;             /* Скруглённые углы */
            padding: 10px;
        """
        stat1.setStyleSheet(card_style)
        stat2.setStyleSheet(card_style)
        stat3.setStyleSheet(card_style)
    
        mini_box.addWidget(stat1)
        mini_box.addWidget(stat2)
        mini_box.addWidget(stat3)
        mini_widget = QWidget()
        mini_widget.setLayout(mini_box)

      
        content_grid.addWidget(mini_widget, 2, 0, 1, 3)

       
        content_grid.addWidget(right_col_widget, 1, 3, 2, 1)
        main_layout.addWidget(content_widget)
        # Немного нижнего пространства
        main_layout.addItem(QSpacerItem(20, 20, QSizePolicy.Minimum, QSizePolicy.Expanding))
        return page
    
    def _create_hw_page(self):
        page = QWidget()
        layout = QVBoxLayout()
        layout.setContentsMargins(12, 12, 12, 12)
        title = QLabel("Домашние задания")
        title.setFont(QFont("Arial", 14, QFont.Bold))
        title.setStyleSheet("color: white;")
        layout.addWidget(title)

        try:
            from home_work import get_homeworks
            homeworks = get_homeworks()
        except Exception as e:
            print("Ошибка при загрузке домашних заданий:", e)
            homeworks = []

        list_widget = QListWidget()
        list_widget.setStyleSheet("background: transparent; border: none;")

        if not homeworks:
            list_widget.addItem(QListWidgetItem("❌ Ошибка загрузки данных или домашек нет"))
        else:
            for i, hw in enumerate(homeworks, start=1):
                item = QListWidgetItem()
                card = HomeworkCard(i, hw)
                item.setSizeHint(card.sizeHint())
                list_widget.addItem(item)
                list_widget.setItemWidget(item, card)

        layout.addWidget(list_widget)
        page.setLayout(layout)
        return page
    
    def _create_materials_page(self):
        page = QWidget()
        layout = QVBoxLayout()
        layout.setContentsMargins(12, 12, 12, 12)
        title = QLabel("Учебные материалы")
        title.setFont(QFont("Arial", 14, QFont.Bold))
        title.setStyleSheet("color: white;")
        layout.addWidget(title)
        try:
            from parsing_mystat_materials import get_materials
            materials = get_materials()
        except Exception:
            materials = ["Ошибка загрузки материалов или парсер не найден"]
        list_widget = QListWidget()
        list_widget.setStyleSheet("color: white; background: #1f2430;")
        for m in materials:
            list_widget.addItem(QListWidgetItem(str(m)))
        layout.addWidget(list_widget)
        page.setLayout(layout)
        return page

    def _create_payment_page(self):
        page = QWidget()
        layout = QVBoxLayout()
        layout.setContentsMargins(12, 12, 12, 12)
        title = QLabel("Оплата")
        title.setFont(QFont("Arial", 14, QFont.Bold))
        title.setStyleSheet("color: white;")
        layout.addWidget(title)
        try:
            from parsing_mystat_payment import get_payments
            payments = get_payments()  # ожидается список кортежей (date, amount)
        except Exception:
            payments = [("Не удалось загрузить данные", "—")]
        list_widget = QListWidget()
        list_widget.setStyleSheet("color: white; background: #1f2430;")
        for date, amount in payments:
            list_widget.addItem(QListWidgetItem(f"{date} — {amount}"))
        layout.addWidget(list_widget)
        page.setLayout(layout)
        return page


class HomeworkCard(QWidget):
    def __init__(self, index, homework):
        super().__init__()
        layout = QVBoxLayout()
        layout.setContentsMargins(12, 12, 12, 12)
        layout.setSpacing(4)
        self.setStyleSheet("""
            background-color: #1f2430;
            border: 1px solid #3a3f4b;
            border-radius: 10px;
        """)

        creation = homework.get("creation_time", "???")
        deadline = homework.get("completion_time", "???")
        subject = homework.get("name_spec", "???")
        teacher = homework.get("fio_teach", "???")
        file_link = homework.get("file_path", "")
        student_hw = homework.get("homework_stud", {})
        stud_file = student_hw.get("file_path")

        status_icon = "✅ Студент сдал домашку." if stud_file else "❌ Студент НЕ сдал домашку."

        title = QLabel(f"📘 Домашка #{index}")
        title.setFont(QFont("Arial", 11, QFont.Bold))
        title.setStyleSheet("color: #eaf2ff;")
        layout.addWidget(title)

        info = QLabel(
            f"📅 Дата создания: {creation}\n"
            f"📆 Срок сдачи: {deadline}\n"
            f"📚 Предмет: {subject}\n"
            f"👨‍🏫 Преподаватель: {teacher}"
        )
        info.setStyleSheet("color: white;")
        info.setFont(QFont("Arial", 10))
        info.setWordWrap(True)
        layout.addWidget(info)

        if file_link:
            file_label = QLabel(f'<a href="{file_link}">📎 Скачать файл домашки</a>')
            file_label.setStyleSheet("color: #4fb0ff;")
            file_label.setTextInteractionFlags(Qt.TextBrowserInteraction)
            file_label.setOpenExternalLinks(True)
        else:
            file_label = QLabel("📎 Файл: отсутствует")
            file_label.setStyleSheet("color: #888888;")
        file_label.setFont(QFont("Arial", 10))
        layout.addWidget(file_label)

        status = QLabel(status_icon)
        status.setStyleSheet("color: white;")
        status.setFont(QFont("Arial", 10))
        layout.addWidget(status)

        self.setLayout(layout)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = MainWindow()
    w.show()
    sys.exit(app.exec_())
  
