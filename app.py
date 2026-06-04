import streamlit as st
import random

st.title("🎮 Tic Tac Toe AI")

st.write("""
🤖 Welcome!

You = X
AI = O
""")

if "board" not in st.session_state:
    st.session_state.board = [""] * 9

def check_winner(board):
    wins = [
        [0,1,2],[3,4,5],[6,7,8],
        [0,3,6],[1,4,7],[2,5,8],
        [0,4,8],[2,4,6]
    ]

    for win in wins:
        a,b,c = win

        if board[a] == board[b] == board[c] and board[a] != "":
            return board[a]

    return None


def ai_move():
    empty = []

    for i in range(9):
        if st.session_state.board[i] == "":
            empty.append(i)

    if empty:
        move = random.choice(empty)
        st.session_state.board[move] = "O"


def play(index):

    if st.session_state.board[index] == "":

        st.session_state.board[index] = "X"

        if not check_winner(st.session_state.board):
            ai_move()


for row in range(3):

    cols = st.columns(3)

    for col in range(3):

        idx = row * 3 + col

        text = st.session_state.board[idx]

        if text == "":
            text = " "

        cols[col].button(
            text,
            key=idx,
            on_click=play,
            args=(idx,)
        )

winner = check_winner(st.session_state.board)

if winner:
    st.success(f"{winner} Wins!")

if st.button("Restart"):
    st.session_state.board = [""] * 9
    st.rerun()