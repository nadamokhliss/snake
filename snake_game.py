import sys
import random
from PyQt5.QtWidgets import QApplication, QMainWindow, QWidget, QMessageBox
from PyQt5.QtGui import QPainter, QColor, QFont
from PyQt5.QtCore import Qt, QTimer, QPoint

class SnakeGame(QMainWindow):
    def __init__(self):
        super().__init__()
        self.initUI()
        self.initGame()

    def initUI(self):
        self.setWindowTitle('Snake Game')
        self.setGeometry(100, 100, 600, 400)
        self.setStyleSheet("background-color: black;")
        self.show()

    def initGame(self):
        self.snake = [QPoint(5, 5), QPoint(4, 5), QPoint(3, 5)]
        self.direction = Qt.Key_Right
        self.food = self.spawnFood()
        self.score = 0
        self.gameOver = False
        
        self.timer = QTimer()
        self.timer.timeout.connect(self.gameLoop)
        self.timer.start(100) # Speed of the game

    def spawnFood(self):
        # Grid size is 20x20 pixels
        x = random.randint(0, 29)
        y = random.randint(0, 19)
        return QPoint(x, y)

    def keyPressEvent(self, event):
        if self.gameOver:
            self.initGame()
            self.update()
            return

        key = event.key()
        
        if key == Qt.Key_Left and self.direction != Qt.Key_Right:
            self.direction = Qt.Key_Left
        elif key == Qt.Key_Right and self.direction != Qt.Key_Left:
            self.direction = Qt.Key_Right
        elif key == Qt.Key_Up and self.direction != Qt.Key_Down:
            self.direction = Qt.Key_Up
        elif key == Qt.Key_Down and self.direction != Qt.Key_Up:
            self.direction = Qt.Key_Down

    def gameLoop(self):
        if self.gameOver:
            return

        # Move snake
        head = self.snake[0]
        new_head = QPoint(head.x(), head.y())

        if self.direction == Qt.Key_Left:
            new_head.setX(head.x() - 1)
        elif self.direction == Qt.Key_Right:
            new_head.setX(head.x() + 1)
        elif self.direction == Qt.Key_Up:
            new_head.setY(head.y() - 1)
        elif self.direction == Qt.Key_Down:
            new_head.setY(head.y() + 1)

        # Check collisions
        if self.checkCollision(new_head):
            self.gameOver = True
            self.timer.stop()
            self.showGameOver()
            return

        self.snake.insert(0, new_head)

        # Check food
        if new_head == self.food:
            self.score += 1
            self.food = self.spawnFood()
        else:
            self.snake.pop()

        self.update()

    def checkCollision(self, head):
        # Wall collision
        if head.x() < 0 or head.x() >= 30 or head.y() < 0 or head.y() >= 20:
            return True
        
        # Self collision
        if head in self.snake[1:]:
            return True
            
        return False

    def paintEvent(self, event):
        painter = QPainter(self)
        
        # Draw Food
        painter.setBrush(QColor(0, 255, 0)) # Green food
        painter.drawRect(self.food.x() * 20, self.food.y() * 20, 20, 20)

        # Draw Snake
        painter.setBrush(QColor(255, 0, 0)) # Red snake
        for segment in self.snake:
            painter.drawRect(segment.x() * 20, segment.y() * 20, 20, 20)

        # Draw Score
        painter.setPen(QColor(255, 255, 255))
        painter.setFont(QFont('Arial', 12))
        painter.drawText(10, 20, f"Score: {self.score}")
            
        if self.gameOver:
            self.drawGameOver(painter)

    def drawGameOver(self, painter):
        painter.setPen(QColor(255, 255, 255))
        painter.setFont(QFont('Arial', 20))
        text = "Game Over Try Again"
        # Center the text
        rect = painter.fontMetrics().boundingRect(text)
        x = (self.width() - rect.width()) // 2
        y = (self.height() - rect.height()) // 2
        painter.drawText(x, y, text)

    def showGameOver(self):
        # Optional: Add a popup or just rely on the text drawn on screen
        # For this request, drawing text on screen is cleaner, but let's ensure it's visible.
        self.update()
        
        # Allow restart on click or key press? 
        # Let's add a simple restart mechanism in keyPressEvent if game is over
        pass

    def mousePressEvent(self, event):
        if self.gameOver:
            self.initGame()
            self.update()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    game = SnakeGame()
    sys.exit(app.exec_())
