#!/usr/bin/python3
import sys
import os
import subprocess
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QFormLayout, QHBoxLayout, QVBoxLayout,
    QPushButton, QLineEdit, QFileDialog, QCheckBox, QSpinBox,
    QGroupBox, QTextEdit, QMessageBox
)
from PyQt6.QtCore import Qt

class SignApkQt(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Android SignApk 签名工具")
        self.setMinimumSize(750, 600)

        # 中央组件
        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)

        # ========== 密钥区域 ==========
        key_group = QGroupBox("密钥文件")
        key_layout = QFormLayout(key_group)

        self.pem_path = QLineEdit()
        self.pk8_path = QLineEdit()
        btn_pem = QPushButton("选择")
        btn_pk8 = QPushButton("选择")
        btn_pem.clicked.connect(self.choose_pem)
        btn_pk8.clicked.connect(self.choose_pk8)

        row_pem = QHBoxLayout()
        row_pem.addWidget(self.pem_path)
        row_pem.addWidget(btn_pem)
        key_layout.addRow("x509.pem 证书:", row_pem)

        row_pk8 = QHBoxLayout()
        row_pk8.addWidget(self.pk8_path)
        row_pk8.addWidget(btn_pk8)
        key_layout.addRow("pk8 私钥:", row_pk8)
        layout.addWidget(key_group)

        # ========== 文件区域 ==========
        file_group = QGroupBox("APK / 刷机包")
        file_layout = QFormLayout(file_group)

        self.input_path = QLineEdit()
        self.output_path = QLineEdit()
        btn_in = QPushButton("选择")
        btn_out = QPushButton("保存")
        btn_in.clicked.connect(self.choose_input)
        btn_out.clicked.connect(self.choose_output)

        row_in = QHBoxLayout()
        row_in.addWidget(self.input_path)
        row_in.addWidget(btn_in)
        file_layout.addRow("输入文件:", row_in)

        row_out = QHBoxLayout()
        row_out.addWidget(self.output_path)
        row_out.addWidget(btn_out)
        file_layout.addRow("输出文件:", row_out)
        layout.addWidget(file_group)

        # ========== 参数区域 ==========
        opt_group = QGroupBox("签名参数")
        opt_layout = QFormLayout(opt_group)

        self.opt_w = QCheckBox("-w 全文件签名（必须）")
        self.opt_w.setChecked(True)

        self.opt_disable_v2 = QCheckBox("--disable-v2 禁用V2签名")
        self.opt_disable_v2.setChecked(True)

        self.opt_enable_v4 = QCheckBox("--enable-v4 启用V4签名")
        self.min_sdk = QSpinBox()
        self.min_sdk.setValue(29)
        self.min_sdk.setRange(1, 100)

        opt_layout.addRow(self.opt_w)
        opt_layout.addRow(self.opt_disable_v2)
        opt_layout.addRow(self.opt_enable_v4)
        opt_layout.addRow("最低 SDK 版本:", self.min_sdk)
        layout.addWidget(opt_group)

        # ========== 执行按钮 ==========
        self.btn_start = QPushButton("开始签名")
        self.btn_start.setStyleSheet("font-size:14px; padding:8px;")
        self.btn_start.clicked.connect(self.do_sign)
        layout.addWidget(self.btn_start)

        # ========== 日志 ==========
        self.log = QTextEdit()
        self.log.setReadOnly(True)
        layout.addWidget(self.log)

    def log_print(self, msg):
        self.log.append(msg)
        QApplication.processEvents()

    def choose_pem(self):
        path, _ = QFileDialog.getOpenFileName(filter="证书 (*.pem);;所有文件 (*)")
        if path: self.pem_path.setText(path)

    def choose_pk8(self):
        path, _ = QFileDialog.getOpenFileName(filter="私钥 (*.pk8);;所有文件 (*)")
        if path: self.pk8_path.setText(path)

    def choose_input(self):
        path, _ = QFileDialog.getOpenFileName(filter="APK/ZIP (*.apk *.zip);;所有文件 (*)")
        if path: self.input_path.setText(path)

    def choose_output(self):
        path, _ = QFileDialog.getSaveFileName(filter="APK/ZIP (*.apk *.zip);;所有文件 (*)")
        if path: self.output_path.setText(path)

    def do_sign(self):
        pem = self.pem_path.text().strip()
        pk8 = self.pk8_path.text().strip()
        inp = self.input_path.text().strip()
        out = self.output_path.text().strip()
        sdk = str(self.min_sdk.value())

        if not all([pem, pk8, inp, out]):
            QMessageBox.warning(self, "错误", "请填写完整路径！")
            return

        cmd = ["signapk"]
        if self.opt_w.isChecked(): cmd.append("-w")
        cmd.extend(["--min-sdk-version", sdk])
        if self.opt_disable_v2.isChecked(): cmd.append("--disable-v2")
        if self.opt_enable_v4.isChecked(): cmd.append("--enable-v4")
        cmd.extend([pem, pk8, inp, out])

        self.log_print("▶ 执行命令：" + " ".join(cmd))
        self.log_print("正在签名...")

        try:
            result = subprocess.run(
                cmd, capture_output=True, text=True, encoding="utf-8"
            )
            if result.stdout: self.log_print("输出：\n" + result.stdout)
            if result.stderr: self.log_print("错误：\n" + result.stderr)

            if result.returncode == 0:
                self.log_print("✅ 签名成功！")
            else:
                self.log_print(f"❌ 签名失败，错误码：{result.returncode}")
        except Exception as e:
            self.log_print(f"异常：{str(e)}")

if __name__ == "__main__":
    import sys
    from PyQt6.QtGui import QIcon
    app = QApplication(sys.argv)

    # 固定图标 + 单窗口问题
    app.setApplicationName("SignApkQt")
    app.setDesktopFileName("signapk-gui")
    app.setWindowIcon(QIcon.fromTheme("signapk"))

    window = SignApkQt()
    window.setWindowIcon(QIcon.fromTheme("signapk"))
    window.show()
    sys.exit(app.exec())
