#!/usr/bin/env python3
# Simple PyQt6 demo widget that shows a "cool" animated effect on click.
# Requirements: PyQt6

from PyQt6.QtWidgets import QApplication, QWidget
from PyQt6.QtCore import Qt, QVariantAnimation
from PyQt6.QtGui import QPainter, QColor, QFont, QBrush, QRadialGradient, QPen


class CoolWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Cool PyQt6 Widget")
        self.resize(360, 240)

        # animation state
        self.hue = 200         # current hue (0-359)
        self.pulse = 1.0       # scale factor for a subtle pulse

        # hue spin animation (one full rotation)
        self.hue_anim = QVariantAnimation(self)
        self.hue_anim.setDuration(1000)
        self.hue_anim.valueChanged.connect(self.on_hue_changed)

        # pulse animation (quick grow -> shrink)
        self.pulse_anim = QVariantAnimation(self)
        self.pulse_anim.setDuration(300)
        self.pulse_anim.valueChanged.connect(self.on_pulse_changed)
        self.pulse_anim.finished.connect(self.on_pulse_finished)

    def on_hue_changed(self, value):
        try:
            self.hue = int(value) % 360
        except Exception:
            self.hue = int(float(value)) % 360
        self.update()

    def on_pulse_changed(self, value):
        try:
            self.pulse = float(value)
        except Exception:
            self.pulse = float(value.toDouble()[0]) if hasattr(value, "toDouble") else 1.0
        self.update()

    def on_pulse_finished(self):
        # if we just grew, shrink back
        # check numeric end value; we configured start/end before starting
        if self.pulse > 1.05:
            self.pulse_anim.setStartValue(1.2)
            self.pulse_anim.setEndValue(1.0)
            self.pulse_anim.setDuration(220)
            self.pulse_anim.start()

    def mousePressEvent(self, event):
        # Start a hue rotation and a quick pulse on click
        self.hue_anim.stop()
        self.hue_anim.setStartValue(self.hue)
        self.hue_anim.setEndValue(self.hue + 360)
        self.hue_anim.setDuration(1000)
        self.hue_anim.start()

        self.pulse_anim.stop()
        self.pulse_anim.setStartValue(1.0)
        self.pulse_anim.setEndValue(1.2)
        self.pulse_anim.setDuration(180)
        self.pulse_anim.start()

        super().mousePressEvent(event)

    def paintEvent(self, event):
        r = self.rect()
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        # dark background
        painter.fillRect(r, QColor(30, 30, 30))

        # radial gradient that uses the current hue
        center_x = r.center().x()
        center_y = int(r.center().y() * 0.9)
        radius = min(r.width(), r.height()) * 0.8
        grad = QRadialGradient(center_x, center_y, radius)
        c1 = QColor.fromHsv(self.hue, 200, 255)
        c2 = QColor.fromHsv((self.hue + 60) % 360, 150, 200)
        grad.setColorAt(0.0, c1)
        grad.setColorAt(1.0, c2)

        # scaled rounded rectangle (pulse)
        w = r.width() * 0.8 * self.pulse
        h = r.height() * 0.6 * self.pulse
        x = (r.width() - w) / 2
        y = (r.height() - h) / 2

        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QBrush(grad))
        painter.drawRoundedRect(int(x), int(y), int(w), int(h), 20, 20)

        # subtle inner highlight
        pen = QPen(QColor(255, 255, 255, 30))
        pen.setWidth(2)
        painter.setPen(pen)
        painter.drawRoundedRect(int(x) + 4, int(y) + 4, int(w) - 8, int(h) - 8, 18, 18)

        # label
        font = QFont("Segoe UI", 16)
        painter.setFont(font)
        painter.setPen(QPen(QColor(255, 255, 255, 230)))
        painter.drawText(r, Qt.AlignmentFlag.AlignCenter, "CoolWidget\n(click me)")


if __name__ == "__main__":
    import sys

    app = QApplication(sys.argv)
    w = CoolWidget()
    w.show()
    sys.exit(app.exec())