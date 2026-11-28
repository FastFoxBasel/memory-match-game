"""Memory Match game rules and browser UI, running in Python via PyScript."""

import asyncio
import random

from pyscript import document, window
from pyscript.ffi import create_proxy


SYMBOLS = ["🍋", "🚀", "🐙", "🌈", "🎧", "🍉", "🪴", "⭐"]


class MemoryGame:
    """Owns the rules and state, independent of the page rendering."""

    def __init__(self, symbols):
        self.symbols = list(symbols)
        self.reset()

    def reset(self):
        cards = self.symbols * 2
        random.shuffle(cards)
        self.cards = [
            {"id": card_id, "symbol": symbol, "open": False, "matched": False}
            for card_id, symbol in enumerate(cards)
        ]
        self.moves = 0
        self.selected = []
        self.locked = False

    def flip(self, card_id):
        if self.locked:
            return {"type": "ignored"}

        card = next((item for item in self.cards if item["id"] == card_id), None)
        if card is None or card["open"] or card["matched"]:
            return {"type": "ignored"}

        card["open"] = True
        self.selected.append(card)
        if len(self.selected) < 2:
            return {"type": "opened"}

        self.moves += 1
        first, second = self.selected
        self.selected = []
        if first["symbol"] == second["symbol"]:
            first["matched"] = True
            second["matched"] = True
            if all(item["matched"] for item in self.cards):
                return {"type": "won"}
            return {"type": "match"}

        self.locked = True
        return {"type": "mismatch", "ids": [first["id"], second["id"]]}

    def hide(self, card_ids):
        for card_id in card_ids:
            self.cards[card_id]["open"] = False
        self.locked = False

    @property
    def pairs_found(self):
        return sum(card["matched"] for card in self.cards) // 2


class GameView:
    """Connects MemoryGame state to the browser DOM."""

    def __init__(self, game):
        self.game = game
        self.board = document.querySelector("#board")
        self.moves = document.querySelector("#moves")
        self.pairs = document.querySelector("#pairs")
        self.message = document.querySelector("#message")
        # JavaScript event listeners need a retained Pyodide proxy; otherwise
        # Python may collect the callback before the user clicks it.
        self._callbacks = []
        self._listen(document.querySelector("#restart"), "click", self.start)
        self._listen(self.board, "click", self._on_board_click)
        self.start()

    def _listen(self, element, event_name, callback):
        def handle_event(*args):
            try:
                callback(*args)
            except Exception as error:
                # Keep a traceback in the developer console without injecting
                # runtime details into the player-facing page.
                window.console.error(error)
                self.message.textContent = "Something went wrong. Start a new game."

        callback_proxy = create_proxy(handle_event)
        self._callbacks.append(callback_proxy)
        element.addEventListener(event_name, callback_proxy)

    def _on_board_click(self, event):
        card_button = event.target.closest("button.card")
        try:
            card_id = card_button.getAttribute("data-card-id")
        except AttributeError:
            # Clicking the empty area inside the grid is not a card selection.
            return
        if card_id is not None:
            self.choose(int(card_id))

    def start(self, event=None):
        self.game.reset()
        self.message.textContent = "Choose any two cards to begin."
        self.render()

    def render(self):
        self.moves.textContent = str(self.game.moves)
        self.pairs.textContent = f"{self.game.pairs_found} / {len(self.game.symbols)}"
        self.board.replaceChildren()

        for card in self.game.cards:
            button = document.createElement("button")
            classes = ["card"]
            if card["open"]:
                classes.append("is-open")
            if card["matched"]:
                classes.append("is-matched")
            button.className = " ".join(classes)
            button.type = "button"
            button.setAttribute("role", "gridcell")
            button.setAttribute("data-card-id", str(card["id"]))
            shown = card["open"] or card["matched"]
            button.setAttribute(
                "aria-label",
                f"Card {card['symbol']}" if shown else "Hidden card",
            )
            button.textContent = card["symbol"] if shown else "?"
            button.disabled = card["matched"]
            self.board.appendChild(button)

    def choose(self, card_id):
        result = self.game.flip(card_id)
        result_type = result["type"]
        if result_type == "ignored":
            return
        if result_type == "match":
            self.message.textContent = "A match! Keep going."
        elif result_type == "won":
            self.message.textContent = f"You cleared the board in {self.game.moves} moves. Nice memory!"
        elif result_type == "mismatch":
            self.message.textContent = "Not a match. Try to remember those cards."

        self.render()
        if result_type == "mismatch":
            timeout_callback = create_proxy(
                lambda: self.hide_mismatch(result["ids"])
            )
            self._callbacks.append(timeout_callback)
            window.setTimeout(timeout_callback, 850)

    def hide_mismatch(self, card_ids):
        self.game.hide(card_ids)
        self.render()


async def show_api_status():
    status = document.querySelector("#api-status")
    try:
        response = await window.fetch("/api/health")
        data = await response.json()
        status.textContent = data.message or "Game service online"
    except Exception:
        status.textContent = "Game service unavailable"


GameView(MemoryGame(SYMBOLS))
await show_api_status()
