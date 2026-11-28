const SYMBOLS = ['🍋', '🚀', '🐙', '🌈', '🎧', '🍉', '🪴', '⭐'];

// Owns all rules and state so the browser view stays separate from game logic.
class MemoryGame {
  constructor(symbols) {
    this.symbols = [...symbols];
    this.reset();
  }

  reset() {
    this.cards = this.shuffle([...this.symbols, ...this.symbols]).map((symbol, id) => ({ id, symbol, open: false, matched: false }));
    this.moves = 0;
    this.selected = [];
    this.locked = false;
  }

  shuffle(items) {
    for (let i = items.length - 1; i > 0; i -= 1) {
      const j = Math.floor(Math.random() * (i + 1));
      [items[i], items[j]] = [items[j], items[i]];
    }
    return items;
  }

  flip(id) {
    if (this.locked) return { type: 'ignored' };
    const card = this.cards.find((item) => item.id === id);
    if (!card || card.open || card.matched) return { type: 'ignored' };
    card.open = true;
    this.selected.push(card);
    if (this.selected.length < 2) return { type: 'opened' };
    this.moves += 1;
    const [first, second] = this.selected;
    this.selected = [];
    if (first.symbol === second.symbol) {
      first.matched = true;
      second.matched = true;
      return { type: this.cards.every((item) => item.matched) ? 'won' : 'match' };
    }
    this.locked = true;
    return { type: 'mismatch', ids: [first.id, second.id] };
  }

  hide(ids) {
    ids.forEach((id) => { this.cards[id].open = false; });
    this.locked = false;
  }

  get pairsFound() { return this.cards.filter((card) => card.matched).length / 2; }
}

class GameView {
  constructor(game) {
    this.game = game;
    this.board = document.querySelector('#board');
    this.moves = document.querySelector('#moves');
    this.pairs = document.querySelector('#pairs');
    this.message = document.querySelector('#message');
    document.querySelector('#restart').addEventListener('click', () => this.start());
    this.start();
  }

  start() {
    this.game.reset();
    this.message.textContent = 'Choose any two cards to begin.';
    this.render();
  }

  render() {
    this.moves.textContent = this.game.moves;
    this.pairs.textContent = `${this.game.pairsFound} / ${this.game.symbols.length}`;
    this.board.replaceChildren(...this.game.cards.map((card) => {
      const button = document.createElement('button');
      button.className = `card${card.open ? ' is-open' : ''}${card.matched ? ' is-matched' : ''}`;
      button.type = 'button';
      button.setAttribute('role', 'gridcell');
      button.setAttribute('aria-label', card.open || card.matched ? `Card ${card.symbol}` : 'Hidden card');
      button.textContent = card.open || card.matched ? card.symbol : '?';
      button.disabled = card.matched;
      button.addEventListener('click', () => this.choose(card.id));
      return button;
    }));
  }

  choose(id) {
    const result = this.game.flip(id);
    if (result.type === 'ignored') return;
    if (result.type === 'match') this.message.textContent = 'A match! Keep going.';
    if (result.type === 'won') this.message.textContent = `You cleared the board in ${this.game.moves} moves. Nice memory!`;
    if (result.type === 'mismatch') this.message.textContent = 'Not a match. Try to remember those cards.';
    this.render();
    if (result.type === 'mismatch') {
      window.setTimeout(() => { this.game.hide(result.ids); this.render(); }, 850);
    }
  }
}

new GameView(new MemoryGame(SYMBOLS));

fetch('/api/health')
  .then((response) => response.json())
  .then((data) => { document.querySelector('#api-status').textContent = data.message || 'Game service online'; })
  .catch(() => { document.querySelector('#api-status').textContent = 'Game service unavailable'; });
