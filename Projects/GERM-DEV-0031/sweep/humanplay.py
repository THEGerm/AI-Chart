"""Turn-by-turn senet for an outside player (a person or an AI agent). GERM-DEV-0031.

One game against the app's computer player, on the sweep engine (senet.py,
unchanged). The outside player only decides when a throw offers a real choice;
forced moves, empty throws and the computer's turns are played automatically.

  python sweep/humanplay.py rules KEY
  python sweep/humanplay.py new DIR --set KEY --seat 0|1 --seed N [--ai hard]
  python sweep/humanplay.py show DIR
  python sweep/humanplay.py move DIR CHOICE [--why "short reason"]

DIR holds state.json (the game) and log.jsonl (one line per throw). For every
decision the log also records what the app's normal and hard players would
have chosen; that is never shown to the outside player.

Standard library only.
"""
from __future__ import annotations

import argparse
import json
import os
import random
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROJECT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import senet  # noqa: E402

NAMES = ('cones', 'spools')
MARK = ('C', 'S')
MAX_THROWS = 3000


def app_set(key: str) -> dict:
    """Rule fields and plain-language rule sentences, read from the app's own file."""
    code = ("const S=require('./senet-rulesets.js');const K=%s;const r=S.RULESETS[%s];"
            "if(!r){process.stdout.write('null');}else{const x={};for(const f of K)if(r[f]!==undefined)x[f]=r[f];"
            "process.stdout.write(JSON.stringify({name:r.name,rs:x,rules:r.evidence.map(e=>e.rule)}));}"
            ) % (json.dumps(list(senet.DEFAULTS)), json.dumps(key))
    out = subprocess.run(['node', '-e', code], cwd=PROJECT, capture_output=True, text=True,
                         check=True, encoding='utf-8').stdout
    d = json.loads(out)
    if d is None:
        sys.exit('unknown rule set: %s' % key)
    return d


def rules_text(key: str) -> str:
    d = app_set(key)
    rs = senet.ruleset(**d['rs'])
    lines = ['Rule set: %s' % d['name'], '']
    lines += ['- ' + r for r in d['rules']]
    lines += ['',
              'How this program applies them:',
              '- Squares are numbered 1 to 30 along the path. The board is shown as three rows;',
              '  the middle row is printed right to left, so the path runs 1..10, down, 11..20',
              '  (right to left), down, 21..30.',
              '- C = cone, S = spool, . = empty. "off" = pieces that have left the board.',
              '  "waiting" = pieces not on the board that still have to enter.',
              '- A throw with no legal move is lost. A throw with one legal move is played for you.',
              '- Throw values and their chances: ' + ', '.join(
                  '%d: %.1f%%' % (v, 100 * p) for v, p in senet.value_dist(rs).items()) + '.']
    if rs['extra']:
        lines.append('- Throws that give another throw: %s.' % ', '.join(str(x) for x in rs['extra']))
    return '\n'.join(lines)


def board_text(st: senet.State) -> str:
    b = st.board

    def cell(s):
        return MARK[b[s]] if b[s] >= 0 else '.'

    def row(squares, label):
        return '%s  %s' % (label, ' '.join('%2s' % cell(s) for s in squares))

    def nums(squares):
        return '          %s' % ' '.join('%2d' % s for s in squares)

    r1, r2, r3 = range(1, 11), range(20, 10, -1), range(21, 31)
    return '\n'.join([nums(r1), row(r1, ' 1 -> 10'), row(r2, '20 <- 11'), nums(r2),
                      row(r3, '21 -> 30'), nums(r3)])


def describe(st: senet.State, mv, rs: dict) -> str:
    frm, to, d = mv
    after, ev = senet.apply_move(st, mv, rs)
    s = '%s -> %s' % ('enter' if frm == 0 else frm, 'off the board' if to == 31 else to)
    if d < 0:
        s += ' (backward)'
    notes = []
    for e in ev:
        if e == 'swap':
            notes.append('swaps places with the enemy piece')
        elif e == 'removed':
            notes.append('removes the enemy piece from the game')
        elif e.startswith('hit:'):
            k = int(e[4:])
            notes.append('strikes the enemy piece, which goes %s' % ('off the board to enter again' if k == 0 else 'to %d' % k))
        elif e.startswith('water:'):
            k = int(e[6:])
            notes.append('water: the piece goes %s' % ('off the board to enter again' if k == 0 else 'back to %d' % k))
        elif e == 'win':
            notes.append('ends the game')
    if after.winner < 0 and senet.extra_throw(0, rs, mv) and to != 31:
        notes.append('landing here gives another throw')
    return s + (' [' + '; '.join(notes) + ']' if notes else '')


def load(d: str) -> dict:
    with open(os.path.join(d, 'state.json'), encoding='utf-8') as f:
        return json.load(f)


def save(d: str, g: dict) -> None:
    tmp = os.path.join(d, 'state.json.tmp')
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(g, f)
    os.replace(tmp, os.path.join(d, 'state.json'))


def log(d: str, rec: dict) -> None:
    with open(os.path.join(d, 'log.jsonl'), 'a', encoding='utf-8') as f:
        f.write(json.dumps(rec) + '\n')


def to_state(g: dict) -> senet.State:
    s = g['st']
    return senet.State(s['board'], s['reserve'], s['off'], s['lost'], s['turn'], s['winner'], s['move_count'])


def from_state(st: senet.State) -> dict:
    return dict(board=st.board, reserve=st.reserve, off=st.off, lost=st.lost, turn=st.turn,
                winner=st.winner, move_count=st.move_count)


def rng_of(g: dict) -> random.Random:
    r = random.Random()
    s = g['rng']
    r.setstate((s[0], tuple(s[1]), s[2]))
    return r


def advance(d: str, g: dict, rs: dict) -> list:
    """Play on until the outside player has a choice, or the game ends. Returns the story so far."""
    st = to_state(g)
    rng = rng_of(g)
    seat = g['seat']
    story = []
    air = random.Random(0)  # the normal and hard players never use it
    while st.winner < 0 and g['throws'] < MAX_THROWS:
        t = senet.throw_value(senet.throw_lot(rs, rng), rs)
        g['throws'] += 1
        who = st.turn
        me = who == seat
        lm = senet.legal_moves(st, who, t, rs)
        tag = 'You' if me else 'Computer'
        if not lm:
            story.append('%s threw %d: no legal move.' % (tag, t))
            log(d, dict(n=g['throws'], player=who, human=me, throw=t, options=0))
            st = senet.end_turn(st, t, rs, None)
            continue
        if me and len(lm) > 1:
            g['pending'] = dict(throw=t, moves=[list(m) for m in lm])
            break
        m = lm[0] if me else senet.choose_move(st, t, rs, g['ai'], air)
        text = describe(st, m, rs)
        st, ev = senet.apply_move(st, m, rs)
        story.append('%s threw %d: %s%s.' % (tag, t, text, ' (only move)' if me else ''))
        log(d, dict(n=g['throws'], player=who, human=me, throw=t, options=len(lm), move=list(m), events=ev))
        st = senet.end_turn(st, t, rs, m)
    g['st'] = from_state(st)
    s = rng.getstate()
    g['rng'] = [s[0], list(s[1]), s[2]]
    return story


def report(g: dict, rs: dict, story: list) -> str:
    st = to_state(g)
    seat = g['seat']
    o = 1 - seat
    out = []
    if story:
        out.append('Since your last decision:')
        out += ['  ' + s for s in story]
        out.append('')
    out.append('Throw %d. You are %s (%s); the computer is %s (%s).' % (
        g['throws'], NAMES[seat].upper(), MARK[seat], NAMES[o], MARK[o]))
    out.append('Off the board: you %d, computer %d of %d.  Waiting to enter: you %d, computer %d.' % (
        st.off[seat], st.off[o], rs['pieces'], st.reserve[seat], st.reserve[o]))
    if st.lost[0] or st.lost[1]:
        out.append('Removed from the game: you %d, computer %d.' % (st.lost[seat], st.lost[o]))
    out.append('')
    out.append(board_text(st))
    out.append('')
    if st.winner >= 0:
        out.append('GAME OVER after %d throws. %s' % (g['throws'], 'YOU WIN.' if st.winner == seat else 'THE COMPUTER WINS.'))
    elif g['throws'] >= MAX_THROWS:
        out.append('GAME STOPPED: %d throws without a winner.' % MAX_THROWS)
    else:
        p = g['pending']
        out.append('You threw %d. Choose one:' % p['throw'])
        for i, m in enumerate(p['moves'], 1):
            out.append('  %d) %s' % (i, describe(st, tuple(m), rs)))
    return '\n'.join(out)


def cmd_new(a) -> None:
    os.makedirs(a.dir, exist_ok=True)
    if os.path.exists(os.path.join(a.dir, 'state.json')):
        sys.exit('a game already exists in %s' % a.dir)
    d = app_set(a.set)
    rs = senet.ruleset(**d['rs'])
    rng = random.Random(a.seed)
    s = rng.getstate()
    g = dict(set=a.set, name=d['name'], rsd=d['rs'], seat=a.seat, ai=a.ai, seed=a.seed, throws=0,
             pending=None, decisions=0, rng=[s[0], list(s[1]), s[2]],
             st=from_state(senet.new_game(rs, 0)))
    log(a.dir, dict(event='new', set=a.set, seat=a.seat, ai=a.ai, seed=a.seed))
    story = ['New game, %s. Cones throw first.' % d['name']] + advance(a.dir, g, rs)
    save(a.dir, g)
    print(report(g, rs, story))


def cmd_show(a) -> None:
    g = load(a.dir)
    print(report(g, senet.ruleset(**g['rsd']), []))


def cmd_move(a) -> None:
    g = load(a.dir)
    rs = senet.ruleset(**g['rsd'])
    p = g.get('pending')
    if not p:
        sys.exit('no decision is pending (the game is over)')
    if not 1 <= a.choice <= len(p['moves']):
        sys.exit('choose a number from 1 to %d' % len(p['moves']))
    st = to_state(g)
    t = p['throw']
    m = tuple(p['moves'][a.choice - 1])
    air = random.Random(0)
    normal = senet.choose_move(st, t, rs, 'normal', air)
    hard = senet.choose_move(st, t, rs, 'hard', air)
    text = describe(st, m, rs)
    st2, ev = senet.apply_move(st, m, rs)
    log(a.dir, dict(n=g['throws'], player=g['seat'], human=True, throw=t, options=len(p['moves']),
                    move=list(m), events=ev, decision=True, choice=a.choice,
                    normal=p['moves'].index(list(normal)) + 1, hard=p['moves'].index(list(hard)) + 1,
                    why=a.why or ''))
    st2 = senet.end_turn(st2, t, rs, m)
    g['st'] = from_state(st2)
    g['pending'] = None
    g['decisions'] += 1
    story = ['You threw %d and played %s.' % (t, text)] + advance(a.dir, g, rs)
    save(a.dir, g)
    if to_state(g).winner >= 0 or g['throws'] >= MAX_THROWS:
        st = to_state(g)
        log(a.dir, dict(event='end', winner=st.winner, human_won=st.winner == g['seat'], throws=g['throws'],
                        decisions=g['decisions'], off=st.off))
    print(report(g, rs, story))


def main() -> None:
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    r = sub.add_parser('rules')
    r.add_argument('set')
    n = sub.add_parser('new')
    n.add_argument('dir')
    n.add_argument('--set', required=True)
    n.add_argument('--seat', type=int, choices=(0, 1), default=0)
    n.add_argument('--seed', type=int, default=1)
    n.add_argument('--ai', choices=('easy', 'normal', 'hard'), default='hard')
    s = sub.add_parser('show')
    s.add_argument('dir')
    m = sub.add_parser('move')
    m.add_argument('dir')
    m.add_argument('choice', type=int)
    m.add_argument('--why', default='')
    a = ap.parse_args()
    if a.cmd == 'rules':
        print(rules_text(a.set))
    else:
        dict(new=cmd_new, show=cmd_show, move=cmd_move)[a.cmd](a)


if __name__ == '__main__':
    main()
