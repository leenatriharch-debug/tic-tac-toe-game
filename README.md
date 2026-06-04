# 🎮 Tic Tac Toe AI (Minimax Algorithm)

## 📌 Project Description
This is a simple Tic Tac Toe game AI built using Python.  
It uses the Minimax algorithm to make optimal moves and never loses (if played correctly).

AI plays as "O" and user plays as "X".

---

## 🧠 Features
- AI opponent using Minimax algorithm  
- Detects win, lose, and draw  
- Always plays best possible move  
- Simple 1D board (list of 9 elements)

---

## ⚙️ Functions Used

### check_winner(board)
Checks all winning conditions:
- Returns "X" if X wins  
- Returns "O" if O wins  
- Returns "Draw" if no space left  
- Returns None if game continues  

---

### minimax(board, is_maximizing)
AI decision function:
- Simulates all possible moves  
- Gives score:
  - +1 → AI win (O)  
  - -1 → Player win (X)  
  - 0 → Draw  
- Chooses best move using recursion  

---

### best_move(board)
Finds best position for AI:
- Checks all empty positions  
- Uses minimax to select best move  
- Returns index (0–8)  

---

## 📦 Board Format

---


## 👩‍💻 Author
Lakshmi