"""Stage 3: three trials the 2026-12 findings call for. GERM-DEV-0031.

  python3 stage3.py sticks [--games 2000] [--workers N]
  python3 stage3.py six    [--games 2000] [--workers N]
  python3 stage3.py bench  --okeefe DIR [--pairs 1000] [--workers N]

sticks  Every rule set in the app, replayed with the chance that one stick
        lands light (flat) face up set to each value in STICK_P. Stage 2
        assumed 0.50. Nogueira, Rodrigues and Trabucho's static model of a
        half cylinder gives about 0.63; 0.37 is the same stick with the
        faces counted the other way round. The computer players are told the
        true odds. At 0.50 the run must reproduce results/stage2.json.
six     The four rule sets that start with the pieces alternating, at 5, 6
        and 7 a side. Six a side is the count on the alternating board in
        Khety's tomb at Beni Hasan (Champollion's 1828 drawing).
bench   The app's computer players measured against an outside exact
        solution of Kendall's rules with 5 a side (github.com/devinokeefe/senet,
        MIT licence, commit OKEEFE_COMMIT). DIR holds two files from that
        repository: models/senet_net.bin and models/strength_positions.json.
        They are read as data and are not part of this repository.

The engine files the sweep locks (senet.py, sim.py, space.py) are not
edited. The stick odds and the outside rule encoding are set by replacing
module attributes inside each worker process.

Standard library only.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import random
import statistics
import struct
import time
from multiprocessing import Pool

import registry
import senet
import sim
import stage2

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, 'results')

STICK_P = (0.37, 0.50, 0.55, 0.60, 0.63, 0.69)
SIX_SETS = ('kendall', 'jequier', 'germain_ok_contest', 'germain_ok_master')
SIX_PIECES = (5, 6, 7)

OKEEFE_COMMIT = 'a201e8dcb30be75f781cf188a6e14f23646312d7'
OKEEFE_SHA256 = {
    'senet_net.bin': '60d89d81bce0835f02f0f1fed7ba057fae9a26b6cbe862259e8b62d95b9d0a5e',
    'strength_positions.json': '7d8c0a53ef95fcfb2206ea8a20c685cfd79f413ddec329d4ceedb9cc1d9f32a6',
}

_ORIG_LIGHT_PROB = senet.LIGHT_PROB
_ORIG_THROW_LOT = senet.throw_lot


# ---------- stick odds ----------

def set_stick_p(p: float) -> None:
    """Chance that one stick shows its light face. Four draws per throw, as in
    senet.throw_lot, so at 0.5 the throw stream is the one stage 2 used."""
    senet.LIGHT_PROB = tuple(math.comb(4, n) * p ** n * (1 - p) ** (4 - n) for n in range(5))

    def throw_lot(rs, rng):
        if rs['lot'] == 'd4':
            return 1 + int(rng.random() * 4)
        return sum(1 for _ in range(4) if rng.random() < p)

    senet.throw_lot = throw_lot


def _job(job):
    label, seed_key, short, rsd, n, seed, p = job
    set_stick_p(p)
    _, r = stage2.run_set((seed_key, short, rsd, n, seed))
    return label, r


def _meta(a, **kw):
    return dict(project='GERM-DEV-0031', stage=3, finished_utc=registry.now_utc(), seed=a.seed,
                max_throws=sim.MAX_THROWS, code_hash=registry.code_hash(), **kw)


def _write(name, out):
    path = os.path.join(RESULTS, name)
    with open(path, 'w') as fh:
        json.dump(out, fh, indent=2)
        fh.write('\n')
    print('wrote', os.path.relpath(path, HERE))


def cmd_sticks(a):
    sets = stage2.app_rulesets()
    jobs = [(f'{k}|{p:.2f}', k, v['short'], v['rs'], a.games, a.seed, p) for p in STICK_P for k, v in sets.items()]
    with Pool(a.workers) as pool:
        res = dict(pool.map(_job, jobs, chunksize=1))
    out = _meta(a, trial='sticks', games=a.games, stick_p=list(STICK_P), results={
        f'{p:.2f}': {k: res[f'{k}|{p:.2f}'] for k in sets} for p in STICK_P})
    out['throw_odds'] = {f'{p:.2f}': [math.comb(4, n) * p ** n * (1 - p) ** (4 - n) for n in range(5)] for p in STICK_P}
    # Stage 2 was run at 0.50 with the same seeds, so the 0.50 column must equal it.
    with open(stage2.OUT) as fh:
        s2 = json.load(fh)
    numbers = lambda r: {f: v for f, v in r.items() if f != 'short'}
    same = s2['games'] == a.games and s2['seed'] == a.seed and all(
        numbers(out['results']['0.50'][k]) == numbers(s2['results'][k]) for k in s2['results'])
    out['reproduces_stage2'] = bool(same)
    _write('stage3-sticks.json', out)
    print('0.50 column equals stage2.json:', same)


def cmd_six(a):
    sets = stage2.app_rulesets()
    jobs = []
    for k in SIX_SETS:
        for n in SIX_PIECES:
            rsd = dict(sets[k]['rs'], pieces=n, start='alternate')
            jobs.append((f'{k}|{n}', k, sets[k]['short'], rsd, a.games, a.seed, 0.5))
    with Pool(a.workers) as pool:
        res = dict(pool.map(_job, jobs, chunksize=1))
    out = _meta(a, trial='six', games=a.games, pieces=list(SIX_PIECES), results={
        k: {str(n): res[f'{k}|{n}'] for n in SIX_PIECES} for k in SIX_SETS})
    _write('stage3-six.json', out)


# ---------- benchmark against the outside solution ----------

# Its rules (RULES.md, "Modern Kendall", 5 a side) in this engine's fields.
# Three points differ from the app's Kendall set and are handled below:
# a piece on 28, 29 or 30 only bears off, on exactly 3, 2 or 1; a throw with
# no legal move ends the turn even on a 1, 4 or 5; white always throws first.
K5 = dict(pieces=5, start='alternate', lot='sticks', zero=5, extra=(1, 4, 5), capture='swap',
          protectPairs=True, blockRun=3, mustStop26=True, water='to15', offFrom=26, exactOff=True,
          anyOffFrom30=False, backward=True, noBackFrom=28, win='allOff')


def k5_legal_moves(st, p, t, rs):
    m = [mv for mv in senet.forward_moves(st, p, t, rs) if not (mv[0] >= 28 and mv[1] != 31)]
    if not m:
        m = senet.backward_moves(st, p, t, rs)
    return m


def k5_end_turn(st, t, rs, mv):
    if st.winner >= 0:
        return st
    if mv is None or t not in rs['extra']:
        st.turn = 1 - st.turn
    return st


def set_k5():
    senet.LIGHT_PROB = _ORIG_LIGHT_PROB
    senet.throw_lot = _ORIG_THROW_LOT
    senet.legal_moves = k5_legal_moves
    senet.end_turn = k5_end_turn
    return senet.ruleset(**K5)


class Net:
    """The outside project's network (format SNN1, docs/FORMATS.md): a
    72-512-256-128-1 perceptron whose output, through a sigmoid, is the
    chance that the player about to throw wins."""

    def __init__(self, path):
        with open(path, 'rb') as fh:
            raw = fh.read()
        assert raw[:4] == b'SNN1'
        (n_layers,) = struct.unpack_from('<I', raw, 4)
        off = 8
        self.layers = []
        for _ in range(n_layers):
            n_in, n_out = struct.unpack_from('<II', raw, off)
            off += 8
            w = struct.unpack_from('<%df' % (n_in * n_out), raw, off)
            off += 4 * n_in * n_out
            b = struct.unpack_from('<%df' % n_out, raw, off)
            off += 4 * n_out
            self.layers.append((n_in, n_out, w, b))
        assert off == len(raw) and self.layers[0][0] == 72 and self.layers[-1][1] == 1
        n_in, n_out, w, b = self.layers[0]
        self.cols = [w[i::n_in] for i in range(n_in)]  # first layer by input
        self.b0 = b
        self.rest = [[(w[j * n_in:(j + 1) * n_in], b[j]) for j in range(n_out)]
                     for n_in, n_out, w, b in self.layers[1:]]
        self.cache = {}

    def value(self, me, opp):
        """me, opp: tuples of squares, seen by the player about to throw."""
        key = (me, opp)
        v = self.cache.get(key)
        if v is not None:
            return v
        c = lambda s: s - 1 if s < 27 else s - 2
        h = list(self.b0)
        active = [(c(s), 1.0) for s in me] + [(29 + c(s), 1.0) for s in opp]
        active += [(58 + 5 - len(me), 1.0), (64 + 5 - len(opp), 1.0),
                   (70, sum(31 - s for s in me) / 100), (71, sum(31 - s for s in opp) / 100)]
        for i, x in active:
            col = self.cols[i]
            h = [a + x * w for a, w in zip(h, col)] if x != 1.0 else [a + w for a, w in zip(h, col)]
        for li, layer in enumerate(self.rest):
            h = [x if x > 0 else 0.0 for x in h]
            h = [bias + sum(map(float.__mul__, row, h)) for row, bias in layer]
        v = 1 / (1 + math.exp(-h[0]))
        if len(self.cache) < 400000:
            self.cache[key] = v
        return v


def _squares(st, p):
    return tuple(s for s in range(1, 31) if st.board[s] == p)


def net_move_values(net, st, t, rs, moves):
    """The network's value of each move for the mover (its `net` bot)."""
    p = st.turn
    vals = []
    for m in moves:
        after, _ = senet.apply_move(st, m, rs)
        me, op = _squares(after, p), _squares(after, 1 - p)
        if not me:
            vals.append(1.0)
        elif t in rs['extra']:
            vals.append(net.value(me, op))
        else:
            vals.append(1.0 - net.value(op, me))
    return vals


def best_index(vals):
    best = 0
    for i in range(1, len(vals)):
        if vals[i] > vals[best] + 1e-12:
            best = i
    return best


def k5_play(rs, players, net, rng):
    """One game. players: a level name or 'net' for white (0) and black (1)."""
    st = senet.new_game(rs, 0)
    throws = decisions = forfeits = 0
    while st.winner < 0 and throws < sim.MAX_THROWS:
        t = senet.throw_value(senet.throw_lot(rs, rng), rs)
        throws += 1
        lm = senet.legal_moves(st, st.turn, t, rs)
        if not lm:
            forfeits += 1
            st = senet.end_turn(st, t, rs, None)
            continue
        if len(lm) > 1:
            decisions += 1
        who = players[st.turn]
        if len(lm) == 1:
            m = lm[0]
        elif who == 'net':
            m = lm[best_index(net_move_values(net, st, t, rs, lm))]
        else:
            m = senet.choose_move(st, t, rs, who, rng)
        st, _ = senet.apply_move(st, m, rs)
        st = senet.end_turn(st, t, rs, m)
    return st.winner, throws, decisions, forfeits


_NET = None


def _bench_init(okeefe):
    global _NET
    set_k5()
    _NET = Net(os.path.join(okeefe, 'senet_net.bin'))


def _bench_pair(job):
    """Two games on the same throws with the colours swapped."""
    tag, a, b, i, seed = job
    rs = senet.ruleset(**K5)
    out = []
    for players in ((a, b), (b, a)):
        rng = random.Random(sim._seed('k5|' + tag, i, seed))
        out.append(k5_play(rs, players, _NET, rng))
    return tag, out


def _position(d, rs):
    st = senet.new_game(rs, 0)
    st.board = [-1] * 32
    for s in d['me']:
        st.board[s] = 0
    for s in d['opp']:
        st.board[s] = 1
    st.off = [5 - len(d['me']), 5 - len(d['opp'])]
    st.turn = 0
    return st


def _bench_decisions(job):
    """Loss of each player on a slice of the outside project's test decisions."""
    decisions, seed = job
    rs = senet.ruleset(**K5)
    rows = []
    for d in decisions:
        st = _position(d, rs)
        lm = senet.legal_moves(st, 0, d['t'], rs)
        vals = d['values']
        if len(lm) != len(vals):
            rows.append(None)
            continue
        best = max(vals)
        pick = {'net': best_index(net_move_values(_NET, st, d['t'], rs, lm))}
        for level in ('normal', 'hard'):
            pick[level] = lm.index(senet.choose_move(st, d['t'], rs, level, random.Random(seed)))
        row = {k: best - vals[i] for k, i in pick.items()}
        row['random'] = best - sum(vals) / len(vals)
        rows.append((d['categories'], row))
    return rows


def cmd_bench(a):
    for name, want in OKEEFE_SHA256.items():
        with open(os.path.join(a.okeefe, name), 'rb') as fh:
            got = hashlib.sha256(fh.read()).hexdigest()
        if got != want:
            raise SystemExit(f'{name}: SHA-256 {got} is not the pinned {want}')
    with open(os.path.join(a.okeefe, 'strength_positions.json')) as fh:
        ref = json.load(fh)
    t0 = time.perf_counter()
    with Pool(a.workers, initializer=_bench_init, initargs=(a.okeefe,)) as pool:
        # 1. Decision quality on the outside project's database-valued decisions.
        dec = ref['decisions']
        step = max(1, len(dec) // (a.workers * 4))
        rows = [r for part in pool.map(_bench_decisions, [(dec[i:i + step], a.seed) for i in range(0, len(dec), step)])
                for r in part]
        mismatched = sum(r is None for r in rows)
        quality = {}
        for who in ('random', 'normal', 'hard', 'net'):
            by = {}
            for r in rows:
                if r is None:
                    continue
                for cat in r[0] + ['all']:
                    by.setdefault(cat, []).append(r[1][who])
            quality[who] = {c: dict(n=len(x), mean=statistics.mean(x), worst=max(x),
                                    errors=sum(v > 2e-6 for v in x) / len(x)) for c, x in sorted(by.items())}
        # 2. Matches, in pairs on shared throws.
        matches = [('net-net', 'net', 'net'), ('normal-normal', 'normal', 'normal'), ('hard-hard', 'hard', 'hard'),
                   ('net-random', 'net', 'random'), ('net-normal', 'net', 'normal'), ('net-hard', 'net', 'hard'),
                   ('hard-normal', 'hard', 'normal')]
        jobs = [(tag, x, y, i, a.seed) for tag, x, y in matches for i in range(a.pairs)]
        res = {}
        for tag, games in pool.imap_unordered(_bench_pair, jobs, chunksize=4):
            res.setdefault(tag, []).append(games)
    out_matches = {}
    for tag, x, y in matches:
        pairs = res[tag]
        flat = [g for pr in pairs for g in pr]
        fin = [g for g in flat if g[0] >= 0]
        # Score of the first-named player per pair: it is white in game 1, black in game 2.
        score = [((pr[0][0] == 0) + (pr[1][0] == 1)) / 2 for pr in pairs]
        m = statistics.mean(score)
        ci = 1.96 * statistics.stdev(score) / math.sqrt(len(score)) if len(score) > 1 else None
        out_matches[tag] = dict(
            first=x, second=y, pairs=len(pairs), games=len(flat), finished=len(fin) / len(flat),
            first_named_win=m, first_named_ci95=ci,
            white_win=sum(g[0] == 0 for g in fin) / len(fin),
            throws_mean=statistics.mean(g[1] for g in fin),
            decisions_mean=statistics.mean(g[2] for g in fin),
            forfeits_mean=statistics.mean(g[3] for g in fin))
    out = _meta(a, trial='bench', source=dict(
        repository='github.com/devinokeefe/senet', commit=OKEEFE_COMMIT, licence='MIT', files=OKEEFE_SHA256,
        published=dict(white_win_perfect=0.502504, throws_perfect_selfplay=198, decisions_perfect_selfplay=132,
                       forfeits_perfect_selfplay=3.5, perfect_vs_random=0.8143, perfect_vs_greedy=0.6511,
                       perfect_vs_expectimax1=0.6100, perfect_vs_net=0.5049,
                       loss_per_decision=dict(random=0.00573, greedy=0.00285, expectimax1=0.00206, net=0.00007)),
        net_reference_stats=ref['reference']['stats']['net']),
        ruleset=K5, decisions=dict(n=len(dec), move_count_mismatches=mismatched, quality=quality),
        matches=out_matches, seconds=round(time.perf_counter() - t0, 1))
    _write('stage3-bench.json', out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('trial', choices=('sticks', 'six', 'bench'))
    ap.add_argument('--games', type=int, default=2000)
    ap.add_argument('--pairs', type=int, default=1000)
    ap.add_argument('--workers', type=int, default=os.cpu_count() or 1)
    ap.add_argument('--seed', type=int, default=52)
    ap.add_argument('--okeefe', help='folder holding senet_net.bin and strength_positions.json')
    a = ap.parse_args()
    if a.trial == 'bench' and not a.okeefe:
        ap.error('bench needs --okeefe DIR')
    {'sticks': cmd_sticks, 'six': cmd_six, 'bench': cmd_bench}[a.trial](a)


if __name__ == '__main__':
    main()
