"""Stage 4: follow-ups to the simulated human games. GERM-DEV-0031.

  python3 stage4.py six2     [--games 2000] [--workers N]
  python3 stage4.py variants [--games 2000] [--workers N]
  python3 stage4.py expert   [--pairs 200] [--workers N] [--okeefe DIR]

six2      The one odd cell of stage 3 (cones win 45.9% under Germain Old
          Kingdom Master at six a side) replayed on SEEDS, balance games only.
variants  Rule changes that answer what the simulated human players reported
          for the Germain Rules (long games, cheap hits late in the game,
          entry churn), each measured like stage 2. Only rule-set fields the
          engine already has are used; see VARIANTS.
expert    A stronger computer player, "expert": for each legal move it plays
          ROLLOUTS short games on with the app's normal player for both sides
          and keeps the move with the best average outcome. It is measured
          against the app's hard player on every rule set with a choice of
          move, and, with --okeefe, against the outside near-perfect network
          on Kendall's rules at five a side (see stage3.py).

The engine files the sweep locks (senet.py, sim.py, space.py) are not edited.

Standard library only.
"""
from __future__ import annotations

import argparse
import json
import math
import os
import random
import statistics
from multiprocessing import Pool

import registry
import senet
import sim
import stage2
import stage3

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, 'results')

SEEDS = (52, 53, 54, 55, 56, 57)

GERMAIN_SETS = ('germain_contest', 'germain_master', 'germain_ok_contest', 'germain_ok_master')
# Name -> fields laid over the rule set. 27 is the water and never held.
VARIANTS = {
    'base': {},
    'safe_end': {'safe': (26, 28, 29, 30)},          # no strikes on the last five squares
    'loose_off': {'exactOff': False},                # a throw at least as large as needed bears off
    'safe_entry': {'safe': (1, 2, 3, 4, 5)},         # no strikes on the entry squares
    'safe_end+loose_off': {'safe': (26, 28, 29, 30), 'exactOff': False},
    'all_three': {'safe': (1, 2, 3, 4, 5, 26, 28, 29, 30), 'exactOff': False},
    'no_stop26': {'mustStop26': False},              # no forced stop on square 26
    'safe_entry+loose_off': {'safe': (1, 2, 3, 4, 5), 'exactOff': False},
    'no_stop26+loose_off': {'mustStop26': False, 'exactOff': False},
    'no_stop26+safe_entry+loose_off': {'mustStop26': False, 'safe': (1, 2, 3, 4, 5), 'exactOff': False},
}

ROLLOUTS = 24
DEPTH = 40
EXPERT_SETS = ('minimal', 'kendall', 'jequier', 'bell', 'piccione', 'germain_contest',
               'germain_master', 'germain_ok_contest', 'germain_ok_master')


def _write(name, out):
    path = os.path.join(RESULTS, name)
    with open(path, 'w') as fh:
        json.dump(out, fh, indent=2)
        fh.write('\n')
    print('wrote', os.path.relpath(path, HERE))


def _meta(a, **kw):
    return dict(project='GERM-DEV-0031', stage=4, finished_utc=registry.now_utc(),
                max_throws=sim.MAX_THROWS, code_hash=registry.code_hash(), **kw)


# ---------- six a side, more seeds ----------

def _six_job(job):
    key, rsd, n, seed = job
    rs = senet.ruleset(**rsd)
    fin = cones = first = 0
    for i in range(n):
        g = sim.play(rs, ('normal', 'normal'), i % 2, random.Random(sim._seed(key + '|bal', i, seed)))
        if g['winner'] >= 0:
            fin += 1
            cones += g['winner'] == 0
            first += g['winner'] == i % 2
    return seed, dict(finished=fin, cones=cones, first=first)


def cmd_six2(a):
    sets = stage2.app_rulesets()
    key = 'germain_ok_master'
    rsd = dict(sets[key]['rs'], pieces=6, start='alternate')
    with Pool(a.workers) as pool:
        res = dict(pool.map(_six_job, [(key, rsd, a.games, s) for s in SEEDS], chunksize=1))
    fin = sum(r['finished'] for r in res.values())
    cones = sum(r['cones'] for r in res.values())
    out = _meta(a, trial='six2', games=a.games, rule_set=key, pieces=6,
                by_seed={str(s): res[s] for s in SEEDS},
                pooled=dict(finished=fin, cones=cones, cones_win=cones / fin, ci95=stage2.ci95(cones, fin)))
    _write('stage4-six2.json', out)
    for s in SEEDS:
        r = res[s]
        print(s, f"cones {100 * r['cones'] / r['finished']:.1f}%  first {100 * r['first'] / r['finished']:.1f}%")
    print('pooled', f"{100 * cones / fin:.1f}% ± {100 * stage2.ci95(cones, fin):.1f}")


# ---------- rule variants ----------

def _variant_job(job):
    label, key, short, rsd, n, seed = job
    _, r = stage2.run_set((key, short, rsd, n, seed))
    return label, r


def cmd_variants(a):
    sets = stage2.app_rulesets()
    jobs = []
    for k in GERMAIN_SETS:
        for name, over in VARIANTS.items():
            rsd = dict(sets[k]['rs'])
            rsd.update({f: list(v) if isinstance(v, tuple) else v for f, v in over.items()})
            jobs.append((f'{k}|{name}', k, sets[k]['short'], rsd, a.games, a.seed))
    with Pool(a.workers) as pool:
        res = dict(pool.map(_variant_job, jobs, chunksize=1))
    out = _meta(a, trial='variants', games=a.games, seed=a.seed,
                variants={n: {f: list(v) if isinstance(v, tuple) else v for f, v in o.items()} for n, o in VARIANTS.items()},
                results={k: {n: res[f'{k}|{n}'] for n in VARIANTS} for k in GERMAIN_SETS})
    _write('stage4-variants.json', out)


# ---------- the expert player ----------

def _rollout(st, p, rs, dist, rng, depth, cap):
    n = 0
    while st.winner < 0 and n < depth:
        t = senet.throw_value(senet.throw_lot(rs, rng), rs)
        n += 1
        lm = senet.legal_moves(st, st.turn, t, rs)
        if not lm:
            st = senet.end_turn(st, t, rs, None)
            continue
        m = lm[0] if len(lm) == 1 else senet.choose_move(st, t, rs, 'normal', rng)
        st, _ = senet.apply_move(st, m, rs)
        st = senet.end_turn(st, t, rs, m)
    if st.winner == p:
        return cap
    if st.winner == 1 - p:
        return -cap
    return max(-cap, min(cap, senet.evaluate(st, p, rs, dist)))


def choose_expert(st, t, rs, prng, rollouts=ROLLOUTS, depth=DEPTH):
    """Best move by short rollouts. The same throws are used for every move."""
    p = st.turn
    moves = senet.legal_moves(st, p, t, rs)
    if not moves:
        return None
    if len(moves) == 1:
        return moves[0]
    dist = senet.value_dist(rs)
    cap = 40.0 * rs['pieces']
    base = prng.getrandbits(48)
    best, best_v = None, None
    for m in moves:
        after, _ = senet.apply_move(st, m, rs)
        if after.winner == p:
            return m
        after = senet.end_turn(after, t, rs, m)
        v = 0.0
        for j in range(rollouts):
            v += _rollout(after.clone(), p, rs, dist, random.Random(base + j), depth, cap)
        if best_v is None or v > best_v + 1e-9:
            best, best_v = m, v
    return best


def play_match(rs, players, starter, rng, prng, net=None):
    """One game. players: 'expert', 'net' or an engine level, by seat."""
    st = senet.new_game(rs, starter)
    throws = 0
    while st.winner < 0 and throws < sim.MAX_THROWS:
        t = senet.throw_value(senet.throw_lot(rs, rng), rs)
        throws += 1
        lm = senet.legal_moves(st, st.turn, t, rs)
        if not lm:
            st = senet.end_turn(st, t, rs, None)
            continue
        who = players[st.turn]
        if len(lm) == 1:
            m = lm[0]
        elif who == 'expert':
            m = choose_expert(st, t, rs, prng)
        elif who == 'net':
            m = lm[stage3.best_index(stage3.net_move_values(net, st, t, rs, lm))]
        else:
            m = senet.choose_move(st, t, rs, who, prng)
        st, _ = senet.apply_move(st, m, rs)
        st = senet.end_turn(st, t, rs, m)
    return st.winner, throws


_NET = None
_K5 = False


def _expert_init(okeefe):
    global _NET
    if okeefe:
        _NET = stage3.Net(os.path.join(okeefe, 'senet_net.bin'))


def _set_rules(k5):
    """Switch the engine between the app's rules and the outside project's."""
    global _K5
    if k5 and not _K5:
        stage3.set_k5()
    elif not k5 and _K5:
        senet.legal_moves = _APP_LEGAL
        senet.end_turn = _APP_END
    _K5 = k5


_APP_LEGAL = senet.legal_moves
_APP_END = senet.end_turn


def _expert_pair(job):
    """Two games on the same throws with the players swapped."""
    tag, key, rsd, x, y, i, seed, k5 = job
    _set_rules(k5)
    rs = senet.ruleset(**rsd)
    starter = 0 if k5 else i % 2
    out = []
    for players in ((x, y), (y, x)):
        rng = random.Random(sim._seed(f'x4|{tag}', i, seed))
        prng = random.Random(sim._seed(f'x4p|{tag}', i, seed))
        out.append(play_match(rs, players, starter, rng, prng, _NET))
    return tag, out


def _summarise(rows, pairs):
    """rows: [(game x-first, game y-first)] per pair. Win rate of player x."""
    wins = done = 0
    throws = []
    for g1, g2 in rows:
        for (w, th), x_seat in ((g1, 0), (g2, 1)):
            if w >= 0:
                done += 1
                wins += w == x_seat
                throws.append(th)
    return dict(pairs=pairs, finished=done, x_wins=wins, x_win=wins / done if done else None,
                ci95=stage2.ci95(wins, done), throws_mean=statistics.mean(throws) if throws else None)


def cmd_expert(a):
    sets = stage2.app_rulesets()
    matches = []  # (tag, key, rule fields, x, y, pairs, k5)
    for k in EXPERT_SETS:
        matches.append((f'{k}|expert-hard', k, sets[k]['rs'], 'expert', 'hard', a.pairs, False))
        matches.append((f'{k}|expert-expert', k, sets[k]['rs'], 'expert', 'expert', max(a.pairs // 4, 1), False))
        matches.append((f'{k}|hard-hard', k, sets[k]['rs'], 'hard', 'hard', a.pairs, False))
    if a.okeefe:
        k5 = {f: list(v) if isinstance(v, tuple) else v for f, v in stage3.K5.items()}
        matches.append(('k5|net-expert', 'k5', k5, 'net', 'expert', a.pairs, True))
        matches.append(('k5|expert-hard', 'k5', k5, 'expert', 'hard', a.pairs, True))
    jobs = [(tag, key, rsd, x, y, i, a.seed, k5) for tag, key, rsd, x, y, n, k5 in matches for i in range(n)]
    # Longest games first, so the pool stays busy to the end.
    jobs.sort(key=lambda j: ('expert-expert' not in j[0], 'ok_master' not in j[0]))
    with Pool(a.workers, initializer=_expert_init, initargs=(a.okeefe,)) as pool:
        done = pool.map(_expert_pair, jobs, chunksize=1)
    by = {}
    for tag, out in done:
        by.setdefault(tag, []).append(out)
    res = {tag: dict(x=x, y=y, **_summarise(by[tag], n)) for tag, key, rsd, x, y, n, k5 in matches}
    out = _meta(a, trial='expert', seed=a.seed, rollouts=ROLLOUTS, depth=DEPTH, results=res)
    if a.okeefe:
        out['okeefe'] = dict(commit=stage3.OKEEFE_COMMIT)
    _write(a.out or 'stage4-expert.json', out)
    for tag, r in res.items():
        print(f"{tag:38s} {r['x']} wins {100 * r['x_win']:.1f}% ± {100 * r['ci95']:.1f}  throws {r['throws_mean']:.0f}  n={r['finished']}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('trial', choices=('six2', 'variants', 'expert'))
    ap.add_argument('--games', type=int, default=2000)
    ap.add_argument('--pairs', type=int, default=200)
    ap.add_argument('--workers', type=int, default=os.cpu_count() or 1)
    ap.add_argument('--seed', type=int, default=52)
    ap.add_argument('--okeefe', help='folder holding senet_net.bin (see stage3.py)')
    ap.add_argument('--out', help='result file name for the expert trial')
    a = ap.parse_args()
    dict(six2=cmd_six2, variants=cmd_variants, expert=cmd_expert)[a.trial](a)


if __name__ == '__main__':
    main()
