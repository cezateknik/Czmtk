from pathlib import Path
from shutil import copyfile

from PyQt5.QtWidgets import QFileDialog, QMessageBox
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QPushButton, QTextBrowser, QHBoxLayout
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont, QTextCursor


class LicenseDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Lisans")
        self.resize(540, 280)
        self.setWindowFlags(self.windowFlags() & ~Qt.WindowContextHelpButtonHint)
        self.setupUI()

    def setupUI(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(14)

        title = QLabel("Lisans ve Kullanım Koşulları")
        title.setAlignment(Qt.AlignCenter)
        title_font = QFont()
        title_font.setPointSize(16)
        title_font.setBold(True)
        title.setFont(title_font)
        layout.addWidget(title)

        root = Path(__file__).resolve().parents[1]
        text = QLabel("""
            <p>© 2025 İshak KOCATEPE</p>
            <p>CezaMat'ik, <b>GNU Genel Kamu Lisansı sürüm 3 (GPLv3)</b> kapsamında
            lisanslanmıştır.</p>
            <p>Python ve PyQt5 / Qt ile geliştirilen bu uygulama ücretsiz olarak,
            herhangi bir garanti verilmeksizin sunulmaktadır.</p>
        """)
        text.setWordWrap(True)
        layout.addWidget(text)

        links = QHBoxLayout()
        github = QLabel('Kaynak kodu: <a href="https://github.com/cezateknik/Czmtk">GitHub</a>')
        github.setOpenExternalLinks(True)
        links.addWidget(github)
        source = root / "CezaMatik-source.zip"
        if source.is_file():
            save = QLabel('<a href="save">Kaynak Kodu Kaydet (ZIP)</a>')
            save.linkActivated.connect(lambda: self.saveSource(source))
            links.addWidget(save)
        links.addStretch()
        layout.addLayout(links)

        button_row = QHBoxLayout()
        license_button = QPushButton("Lisans Metni")
        license_button.clicked.connect(lambda: self.showDocument("GNU GPL v3", root / "LICENSE"))
        button_row.addWidget(license_button)
        notices = QPushButton("Üçüncü Taraf Bildirimleri")
        notices.clicked.connect(lambda: self.showDocument(
            notices.text(), root / "THIRD_PARTY.md", root / "NOTICES.txt"
        ))
        button_row.addWidget(notices)
        button_row.addStretch()
        close_button = QPushButton("Kapat")
        close_button.setFixedWidth(100)
        close_button.clicked.connect(self.accept)
        button_row.addWidget(close_button)
        layout.addLayout(button_row)

    def showDocument(self, title, path, notices=None):
        try:
            content = path.read_text(encoding="utf-8-sig")
            extra = notices.read_text(encoding="utf-8-sig") if notices and notices.is_file() else ""
        except OSError as error:
            QMessageBox.warning(self, "Dosya açılamadı", str(error))
            return
        dialog = QDialog(self)
        dialog.setWindowTitle(title)
        dialog.resize(720, 500)
        dialog.setWindowFlag(Qt.WindowContextHelpButtonHint, False)
        layout = QVBoxLayout(dialog)
        browser = QTextBrowser()
        browser.setOpenExternalLinks(True)
        layout.addWidget(browser)
        if path.suffix == ".md" and hasattr(browser, "setMarkdown"):
            browser.setMarkdown(content)
        else:
            browser.setPlainText(content)
        if extra:
            browser.moveCursor(QTextCursor.End)
            browser.insertPlainText("\n\n" + extra)
            browser.moveCursor(QTextCursor.Start)
        close = QPushButton("Kapat")
        close.clicked.connect(dialog.accept)
        layout.addWidget(close, 0, Qt.AlignRight)
        dialog.exec_()

    def saveSource(self, source):
        target, _ = QFileDialog.getSaveFileName(self, "Kaynak Kodu Kaydet", source.name, "ZIP (*.zip)")
        if target:
            try:
                copyfile(source, target)
            except OSError as error:
                QMessageBox.warning(self, "Kaynak kod kaydedilemedi", str(error))
