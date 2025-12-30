# 🐍 Snake Game

A classic Snake arcade game built with Python and Pygame.

[![CI](https://github.com/yourusername/pygame-snake-snack/actions/workflows/ci.yml/badge.svg)](https://github.com/yourusername/pygame-snake-snack/actions/workflows/ci.yml)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

![Snake Game Screenshot](docs/screenshot.png)

## 🎮 Features

- Classic snake gameplay with grid-based movement
- Score tracking and display
- Game over screen with restart option
- Collision detection (walls and self)
- Smooth controls with arrow keys or WASD
- Clean, modular code architecture

## 🚀 Quick Start

### Prerequisites

- Python 3.9 or higher
- pip (Python package manager)

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/pygame-snake-snack.git
   cd pygame-snake-snack
   ```

2. Create a virtual environment (recommended):
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # macOS/Linux
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the game:
   ```bash
   python run.py
   ```

## 🎯 How to Play

| Control | Action |
|---------|--------|
| ↑ / W | Move Up |
| ↓ / S | Move Down |
| ← / A | Move Left |
| → / D | Move Right |
| ESC | Quit |
| R | Restart (after game over) |

### Objective

Guide your snake to eat food (red squares) and grow as long as possible without hitting the walls or yourself.

## 📁 Project Structure

```
pygame-snake-snack/
├── run.py                # Application entry point
├── requirements.txt      # Python dependencies
├── .env.example          # Example environment file
├── .gitignore            # Git ignore patterns
│
├── .github/workflows/    # CI/CD pipeline
│   └── ci.yml
│
├── src/                  # Source code
│   ├── __init__.py
│   ├── constants.py      # Game configuration
│   ├── snake.py          # Snake entity
│   ├── food.py           # Food entity
│   ├── renderer.py       # Rendering logic
│   └── game.py           # Main game loop
│
├── tests/                # Test suite
│   ├── test_snake.py
│   ├── test_food.py
│   ├── test_game.py
│   ├── test_renderer.py
│   └── test_constants.py
│
└── docs/                 # Documentation
    ├── ARCHITECTURE.md   # Technical architecture
    ├── USAGE.md          # User guide
    └── SUGGESTIONS.md    # Future improvements
```

## 🧪 Testing

Run the test suite:

```bash
# Run all tests
pytest tests/ -v

# Run with coverage report
pytest tests/ -v --cov=src --cov-report=term-missing

# Run specific test file
pytest tests/test_snake.py -v
```

Current test coverage: **86%**

## ⚙️ Configuration

Game settings can be customized in `src/constants.py`:

```python
# Window settings
WINDOW_WIDTH = 640
WINDOW_HEIGHT = 480
CELL_SIZE = 20

# Game speed
FPS = 10  # Higher = faster game

# Snake settings
INITIAL_SNAKE_LENGTH = 3
```

## 📖 Documentation

- [User Guide](docs/USAGE.md) - How to play and troubleshooting
- [Architecture](docs/ARCHITECTURE.md) - Technical design and implementation details
- [Suggestions](docs/SUGGESTIONS.md) - Ideas for future improvements

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Make your changes
4. Run tests: `pytest tests/ -v --cov=src`
5. Commit: `git commit -m 'Add amazing feature'`
6. Push: `git push origin feature/amazing-feature`
7. Open a Pull Request

Please ensure:
- Test coverage remains above 75%
- All existing tests pass
- Code follows the existing style

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [Pygame](https://www.pygame.org/) - Game development library
- Classic Snake game for the inspiration

---

**Happy Gaming! 🎮**
