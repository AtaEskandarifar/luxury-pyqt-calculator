import sys
from PyQt5 import QtCore, QtGui, QtWidgets


class LuxuryButton(QtWidgets.QPushButton):
    def __init__(self, text, parent=None, is_op=False, is_eq=False):
        super().__init__(text, parent)
        self.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.setMinimumHeight(72)

        if is_eq:
            self.setProperty("class", "eq")
        elif is_op:
            self.setProperty("class", "op")
        else:
            self.setProperty("class", "num")


class LuxuryCalculator(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.result_shown = False
        self.initUI()

    # ---------------- UI ----------------
    def initUI(self):
        self.setWindowTitle("Royal Precision")
        self.setFixedSize(460, 820)

        central = QtWidgets.QWidget()
        self.setCentralWidget(central)

        self.main_layout = QtWidgets.QVBoxLayout(central)
        self.main_layout.setContentsMargins(24, 24, 24, 24)
        self.main_layout.setSpacing(20)

        # Header
        header_layout = QtWidgets.QHBoxLayout()

        brand_box = QtWidgets.QVBoxLayout()
        brand_box.setSpacing(0)

        logo_label = QtWidgets.QLabel(":: Calculator ::")
        logo_label.setStyleSheet("""
            font: bold 24pt 'Times New Roman';
            color: #D4AF37;
            letter-spacing: 4px;
        """)

        sub_label = QtWidgets.QLabel("Design & Develop By : Ata Eskandarifar \nQT Designer & Python OOP")
        sub_label.setStyleSheet("""
            font: 8pt 'Arial';
            color: #7f7f7f;
            letter-spacing: 2px;
        """)

        brand_box.addWidget(logo_label)
        brand_box.addWidget(sub_label)

        header_layout.addLayout(brand_box)
        header_layout.addStretch()

        self.main_layout.addLayout(header_layout)

        # Display container
        self.display_container = QtWidgets.QFrame()
        self.display_container.setObjectName("displayContainer")

        display_layout = QtWidgets.QVBoxLayout(self.display_container)
        display_layout.setContentsMargins(16, 14, 16, 14)
        display_layout.setSpacing(6)

        self.status_lbl = QtWidgets.QLabel("SYSTEM READY")
        self.status_lbl.setAlignment(QtCore.Qt.AlignRight)
        self.status_lbl.setObjectName("statusLabel")

        self.le_show = QtWidgets.QLineEdit()
        self.le_show.setObjectName("mainDisplay")
        self.le_show.setReadOnly(True)
        self.le_show.setAlignment(QtCore.Qt.AlignRight)
        self.le_show.setPlaceholderText("0")

        display_layout.addWidget(self.status_lbl)
        display_layout.addWidget(self.le_show)

        self.main_layout.addWidget(self.display_container)

        # Grid
        self.grid = QtWidgets.QGridLayout()
        self.grid.setSpacing(18)

        buttons = [
            ('C', 0, 0, 'op'),
            ('⌫', 0, 1, 'op'),
            ('%', 0, 2, 'op'),
            ('÷', 0, 3, 'op'),

            ('7', 1, 0, 'num'),
            ('8', 1, 1, 'num'),
            ('9', 1, 2, 'num'),
            ('×', 1, 3, 'op'),

            ('4', 2, 0, 'num'),
            ('5', 2, 1, 'num'),
            ('6', 2, 2, 'num'),
            ('-', 2, 3, 'op'),

            ('1', 3, 0, 'num'),
            ('2', 3, 1, 'num'),
            ('3', 3, 2, 'num'),
            ('+', 3, 3, 'op'),

            ('0', 4, 0, 'num'),
            ('.', 4, 2, 'num'),
            ('=', 4, 3, 'eq')
        ]

        for text, row, col, style in buttons:
            btn = LuxuryButton(text, is_op=(style == 'op'), is_eq=(style == 'eq'))

            if text == '0':
                self.grid.addWidget(btn, row, col, 1, 2)
            else:
                self.grid.addWidget(btn, row, col)

            # Correct signal connections
            if text == 'C':
                btn.clicked.connect(self.clear_display)
            elif text == '⌫':
                btn.clicked.connect(self.delete_last)
            elif text == '=':
                btn.clicked.connect(self.calculate)
            elif text == '%':
                btn.clicked.connect(self.percent_value)
            elif text in '0123456789':
                btn.clicked.connect(lambda checked=False, ch=text: self.num_press(ch))
            elif text == '.':
                btn.clicked.connect(self.dot_press)
            else:
                btn.clicked.connect(lambda checked=False, ch=text: self.op_press(ch))

        self.main_layout.addLayout(self.grid)

        self.setStyleSheet("""
            QMainWindow {
                background-color: #151515;
            }

            QWidget {
                color: #f2f2f2;
                font-family: 'Segoe UI';
            }

            #displayContainer {
                background: qlineargradient(
                    x1:0, y1:0, x2:0, y2:1,
                    stop:0 #0d0d0d,
                    stop:0.45 #171717,
                    stop:1 #242424
                );
                border: 2px solid #303030;
                border-top: 3px solid #080808;
                border-bottom: 3px solid #3a3a3a;
                border-radius: 20px;
            }

            #statusLabel {
                color: #D4AF37;
                font: bold 9pt 'Consolas';
                letter-spacing: 1px;
                padding-right: 4px;
            }

            #mainDisplay {
                background: transparent;
                border: none;
                color: #ffffff;
                font: 700 34pt 'Segoe UI';
                padding: 8px 2px 4px 2px;
                selection-background-color: #D4AF37;
            }

            QPushButton {
                font: bold 16pt 'Segoe UI';
                border-radius: 14px;
                padding: 10px;
                outline: none;
            }

            QPushButton[class="num"] {
                color: #f0f0f0;
                background: qlineargradient(
                    x1:0, y1:0, x2:0, y2:1,
                    stop:0 #484848,
                    stop:0.35 #383838,
                    stop:0.55 #2d2d2d,
                    stop:1 #1d1d1d
                );
                border: 1px solid #595959;
                border-bottom: 5px solid #0b0b0b;
            }

            QPushButton[class="num"]:hover {
                background: qlineargradient(
                    x1:0, y1:0, x2:0, y2:1,
                    stop:0 #565656,
                    stop:1 #252525
                );
            }

            QPushButton[class="num"]:pressed {
                border-bottom: 1px solid #0b0b0b;
                margin-top: 4px;
                background: #262626;
            }

            QPushButton[class="op"] {
                color: #111111;
                background: qlineargradient(
                    x1:0, y1:0, x2:0, y2:1,
                    stop:0 #E0C469,
                    stop:0.45 #D4AF37,
                    stop:1 #A67C00
                );
                border: 1px solid #f0d98b;
                border-bottom: 5px solid #6e5200;
            }

            QPushButton[class="op"]:hover {
                background: qlineargradient(
                    x1:0, y1:0, x2:0, y2:1,
                    stop:0 #f0d98b,
                    stop:1 #b88908
                );
            }

            QPushButton[class="op"]:pressed {
                border-bottom: 1px solid #6e5200;
                margin-top: 4px;
                background: #b88908;
            }

            QPushButton[class="eq"] {
                color: white;
                background: qlineargradient(
                    x1:0, y1:0, x2:0, y2:1,
                    stop:0 #1e8f5a,
                    stop:0.5 #176d45,
                    stop:1 #0f4f31
                );
                border: 1px solid #39c27d;
                border-bottom: 5px solid #082d1b;
            }

            QPushButton[class="eq"]:hover {
                background: qlineargradient(
                    x1:0, y1:0, x2:0, y2:1,
                    stop:0 #27ae60,
                    stop:1 #115a37
                );
            }

            QPushButton[class="eq"]:pressed {
                border-bottom: 1px solid #082d1b;
                margin-top: 4px;
                background: #145a37;
            }
        """)

    # ---------------- LOGIC ----------------
    def reset_after_result_if_needed(self):
        if self.result_shown:
            self.le_show.clear()
            self.result_shown = False

    def num_press(self, key):
        self.reset_after_result_if_needed()
        self.le_show.setText(self.le_show.text() + key)
        self.status_lbl.setText("INPUTTING...")

    def dot_press(self):
        if self.result_shown:
            self.le_show.clear()
            self.result_shown = False

        text = self.le_show.text()

        # get current number chunk
        current_chunk = ""
        for ch in reversed(text):
            if ch in "+-×÷*/":
                break
            current_chunk = ch + current_chunk

        if "." not in current_chunk:
            if not text or text[-1] in "+-×÷*/":
                self.le_show.setText(text + "0.")
            else:
                self.le_show.setText(text + ".")
            self.status_lbl.setText("DECIMAL ADDED")

    def op_press(self, op):
        current = self.le_show.text()

        if self.result_shown:
            self.result_shown = False

        if not current:
            if op == '-':
                self.le_show.setText('-')
            return

        if current[-1] in "+-×÷*/":
            if op == "-" and current[-1] != "-":
                self.le_show.setText(current + op)
            else:
                self.le_show.setText(current[:-1] + op)

    def percent_value(self):
        text = self.le_show.text().strip()
        if not text:
            return

        try:
            expr = text.replace('×', '*').replace('÷', '/')
            self.validate_expression(expr)
            result = eval(expr, {"__builtins__": None}, {})
            result = result / 100
            self.le_show.setText(self.format_result(result))
            self.status_lbl.setText("PERCENT APPLIED")
            self.result_shown = True
        except Exception:
            self.le_show.clear()
            self.status_lbl.setText("PERCENT ERROR")

    def calculate(self):
        expr = self.le_show.text().strip()
        if not expr:
            return

        try:
            expr = expr.replace('×', '*').replace('÷', '/')
            self.validate_expression(expr)
            result = eval(expr, {"__builtins__": None}, {})
            self.le_show.setText(self.format_result(result))
            self.status_lbl.setText("CALCULATION COMPLETE")
            self.result_shown = True
        except ZeroDivisionError:
            self.le_show.clear()
            self.status_lbl.setText("DIV BY ZERO ERROR")
        except Exception:
            self.le_show.clear()
            self.status_lbl.setText("SYNTAX ERROR")

    def validate_expression(self, expr):
        allowed = "0123456789+-*/.() "
        for ch in expr:
            if ch not in allowed:
                raise ValueError("Invalid character")

    def format_result(self, result):
        if isinstance(result, float) and result.is_integer():
            return str(int(result))
        return str(result)

    def clear_display(self):
        self.le_show.clear()
        self.result_shown = False
        self.status_lbl.setText("MEMORY CLEARED")

    def delete_last(self):
        if self.result_shown:
            self.clear_display()
            return
        self.le_show.setText(self.le_show.text()[:-1])
        self.status_lbl.setText("LAST INPUT DELETED")

    # optional keyboard support
    def keyPressEvent(self, event):
        key = event.key()
        text = event.text()

        if text.isdigit():
            self.num_press(text)
        elif text in "+-*/":
            if text == "/":
                self.op_press("÷")
            elif text == "*":
                self.op_press("×")
            else:
                self.op_press(text)
        elif text == ".":
            self.dot_press()
        elif text == "%":
            self.percent_value()
        elif key in (QtCore.Qt.Key_Return, QtCore.Qt.Key_Enter):
            self.calculate()
        elif key == QtCore.Qt.Key_Backspace:
            self.delete_last()
        elif key == QtCore.Qt.Key_Delete:
            self.clear_display()
        else:
            super().keyPressEvent(event)


if __name__ == "__main__":
    # Set attribute BEFORE QApplication creation
    QtWidgets.QApplication.setAttribute(QtCore.Qt.AA_EnableHighDpiScaling, True)
    QtWidgets.QApplication.setAttribute(QtCore.Qt.AA_UseHighDpiPixmaps, True)

    app = QtWidgets.QApplication(sys.argv)
    win = LuxuryCalculator()
    win.show()
    sys.exit(app.exec_())
