'''from flashcard import Flashcard

question1 = Flashcard( "What's your name", "I'm Pau")
question2 = Flashcard( "What's your favorite color?", "It's blue")
question3 = Flashcard( "What's your favorite animal", "Shark")'''

# usando el for y el input prom=blema crear tres flashcarsd con un for solo podifican y a;adir las cflashcardxs a una lista y solo ir como q a;adiendo mas mediante un append
    
'''from flashcard import Flashcard

card = Flashcard("What is the capital of France?", "Paris")

print("---- Original Card ----")
print(card)

print("\n---- Attempt Direct Access to Private Variable ----")
try:
    print(card.__answer)  # Should fail (private)
except AttributeError as e:
    print("Error:", e)

print("\n---- Attempt Invalid Update (empty answer) ----")
card.set_answer("")  # Should print Access Denied

print("\n---- Valid Update ----")
card.set_answer("PARIS")
print(card)'''


import streamlit as st
from deck import Deck

if "flashcard_deck" not in st.session_state:
    st.session_state.flashcard_deck = Deck("flashcards.csv")
    st.session_state.is_flipped = False

deck = st.session_state.flashcard_deck
st.title("Flashcard Forge")
card = deck.get_current_card()


if st.session_state.is_flipped:
    st.info(f"**Answer:** {card.answer}")
else:
    st.warning(f"**Question:** {card.question}")

col1, col2, col3 = st.columns(3)

if col1.button("Shuffle"):
    deck.shuffle()
    st.rerun()

if col2.button("Flip"):
    st.session_state.is_flipped = not st.session_state.is_flipped
    st.rerun()

if col3.button("Next"):
    deck.next_card()
    st.session_state.is_flipped = False
    st.rerun()

total = len(deck.cards)
if total > 0:
    st.caption(f"Card {deck.current_index + 1} of {total}")
