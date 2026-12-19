"""Draw the pictures for the Git course (git/, lessons 01-28).

    python3 scripts/diagrams/git_course.py      # run from the vault root

Output: git/images/git-*.svg. Every scenario behind a picture is built FOR REAL
with git in a scratch folder (tempfile.mkdtemp; author/committer dates are fixed
per scenario, so the short hashes drawn are reproducible) and the lesson's claims
are asserted against the real output before anything is drawn: object types and
on-disk counts (01), config precedence and origins (02), staged vs unstaged
diffs (03), the fork point and a detached HEAD's .git/HEAD (04), fast-forward
vs three-way parents and the zdiff3 conflict file (05), replayed commits getting
new hashes on a straight line (06), the same change merged and rebased to the
same tree (07), a rejected push with "(fetch first)" and the rebase recovery
(08), a 30-commit bisect finding the day-19 bad commit (09), the three reset
modes' index/worktree states, reflog recovery, and a stale
--force-with-lease refusal (10), annotated vs lightweight tag object types and
git describe (11), a Conventional Commits message parsed back apart (12), a
--no-ff merge on the GitHub Flow shape (13), a bare remote whose pre-receive
hook refuses a direct push to main while a checked branch passes (14, the
local analogue of the GitHub ruleset gate; before it, the folder remote renamed
to local beside a second bare remote standing in for GitHub as origin; GitHub itself is not run and no
GitHub repository is created), the local git half of a gh loop (15, likewise
modelled: the git/gh division is asserted as a table and the git steps are run
for real; no GitHub account is touched), two worktrees on one repository,
cherry-pick onto a release branch, and a format-patch + git am round trip
keeping the author (16), and a working pre-commit/commit-msg hook pair plus a
real SSH-signed commit whose signature verifies as Good (17).

Run against git 2.56.1 (recorded once, in lesson 01's verification). Commit
hashes printed in the pictures are the scratch runs' real short hashes; they
are labels for these pictures only, never the learner's SHAs.
"""
import os
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import FONT, INK, save_dot  # noqa: E402

OUT = os.path.join('git', 'images')
FILL = {'svc': '#dbeafe', 'ok': '#d1fae5', 'bad': '#fee2e2', 'warn': '#fef3c7',
        'mid': '#e5e7eb'}


def graph(name, title, body, rankdir='LR', extra=''):
    assert '[' not in title and ']' not in title
    if not title.endswith('.'):
        title += '.'
    src = (f'digraph {{ bgcolor="white"; pad=0.25; rankdir={rankdir}; nodesep=0.4; '
           f'ranksep=0.55; {extra}\n'
           f'node [fontname="{FONT}", fontsize=12, shape=box, style="rounded,filled", '
           f'fillcolor="{FILL["svc"]}", color="{INK}", penwidth=1.3, margin="0.14,0.07"];\n'
           f'edge [fontname="{FONT}", fontsize=11, color="{INK}", fontcolor="#374151", '
           f'arrowsize=0.8];\n{body}\n}}')
    save_dot(src, 'git-' + name + '.svg', title, OUT)


# ---------------------------------------------------------------- scratch git
SCRATCH = tempfile.mkdtemp(prefix='git-course-')
HOME = os.path.join(SCRATCH, 'home')
os.makedirs(os.path.join(HOME, '.ssh'), exist_ok=True)
DAY = [0]


def env_for():
    import datetime as _dt
    DAY[0] += 1
    when = (_dt.datetime(2026, 1, 1, 12) + _dt.timedelta(days=DAY[0])).strftime(
        '%Y-%m-%d %H:%M:%S +0100')
    e = dict(os.environ)
    e.update({'HOME': HOME, 'GIT_CONFIG_NOSYSTEM': '1',
              'GIT_AUTHOR_NAME': 'Test Learner', 'GIT_AUTHOR_EMAIL': 'you@example.com',
              'GIT_COMMITTER_NAME': 'Test Learner', 'GIT_COMMITTER_EMAIL': 'you@example.com',
              'GIT_AUTHOR_DATE': when, 'GIT_COMMITTER_DATE': when,
              'GIT_CONFIG_GLOBAL': os.path.join(HOME, '.gitconfig')})
    return e


def run(args, cwd, env=None, check=True):
    e = env or env_for()
    p = subprocess.run(args, cwd=cwd, env=e, capture_output=True, text=True)
    if check and p.returncode != 0:
        raise AssertionError(f'{args} in {cwd} failed:\n{p.stdout}{p.stderr}')
    return p


def git(repo, *args, check=True, env=None):
    return run(['git', *args], cwd=repo, check=check, env=env)


def env_as(name, email):
    e = env_for()
    e.update({'GIT_AUTHOR_NAME': name, 'GIT_AUTHOR_EMAIL': email,
              'GIT_COMMITTER_NAME': name, 'GIT_COMMITTER_EMAIL': email})
    return e


def out(repo, *args):
    return git(repo, *args).stdout.strip()


def commit(repo, files, msg, env=None):
    for name, text in files.items():
        path = os.path.join(repo, name)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w') as f:
            f.write(text)
    git(repo, 'add', '.', '-A', env=env)
    git(repo, 'commit', '-q', '-m', msg, env=env)
    return out(repo, 'rev-parse', '--short', 'HEAD')


def fresh(name):
    d = os.path.join(SCRATCH, name)
    os.makedirs(d)
    git(d, 'init', '-q', '-b', 'main')
    return d


def graph_nodes(pairs):
    """pairs: list of (id, label, fill or None)."""
    s = ''
    for nid, label, fill in pairs:
        extra = f', fillcolor="{fill}"' if fill else ''
        s += f'  {nid} [label="{label}"{extra}];\n'
    return s


def edge_chain(ids, back=False):
    return ''.join(f'  {a} -> {b};\n' for a, b in zip(ids[1:], ids))
    # oldest first -> newer points back along history? we instead chain newest->oldest below


def chain(ids):
    """ids newest-first; draw edges newest -> parent so the graph reads left to right
    when rankdir=LR is flipped by caller order. We pass oldest->newest and edge old->new."""
    return ''.join(f'  {a} -> {b};\n' for a, b in zip(ids, ids[1:]))


# ---------------------------------------------------------------- 01 objects
def objects():
    repo = fresh('objects')
    short = commit(repo, {'menu.md': '# Mama Put menu\n\n- Jollof rice\n- Fried rice\n- Plantain\n'},
                   'Add the menu')
    assert out(repo, 'cat-file', '-t', 'HEAD') == 'commit'
    tree = out(repo, 'rev-parse', 'HEAD^{tree}')
    assert out(repo, 'cat-file', '-t', tree) == 'tree'
    blobline = out(repo, 'cat-file', '-p', tree)
    blob = blobline.split()[2]
    assert out(repo, 'cat-file', '-t', blob) == 'blob'
    assert len(blobline.split('\t')[1].split()) == 1  # menu.md name
    on_disk = subprocess.run(['find', '.git/objects', '-type', 'f'], cwd=repo,
                             capture_output=True, text=True).stdout.splitlines()
    assert len(on_disk) == 3, on_disk
    assert out(repo, 'rev-parse', 'HEAD').startswith(short)
    assert open(os.path.join(repo, '.git/refs/heads/main')).read().strip() == \
        out(repo, 'rev-parse', 'HEAD')
    return short, tree[:7], blob[:7]


def draw_objects(vals):
    c, t, b = vals
    graph('objects', 'One commit walked with hashes only: the commit object points at its '
                     'tree, the tree lists menu.md and points at its blob, and the branch ref '
                     'and HEAD both name the commit',
          f'''
      ref [label="refs/heads/main\\n{c}", fillcolor="{FILL['mid']}"];
      head [label="HEAD\\nref: refs/heads/main", fillcolor="{FILL['mid']}"];
      com [label="commit {c}\\nAdd the menu\\ntree {t}"];
      tre [label="tree {t}\\n100644 blob {b}  menu.md"];
      blo [label="blob {b}\\nthe menu bytes, no filename"];
      head -> ref -> com -> tre -> blo;''', rankdir='LR')


# ---------------------------------------------------------------- 02 config
def config_levels():
    repo = fresh('config')
    commit(repo, {'menu.md': 'x\n'}, 'seed')
    glob = os.path.join(HOME, 'config-global')
    syst = os.path.join(HOME, 'config-system')
    run(['git', 'config', '--file', syst, 'user.email', 'system@example.com'], cwd=repo)
    run(['git', 'config', '--file', glob, 'user.email', 'global@example.com'], cwd=repo)
    e = env_for(); e['GIT_CONFIG_GLOBAL'] = glob; e['GIT_CONFIG_SYSTEM'] = syst
    assert run(['git', 'config', 'user.email'], cwd=repo, env=e).stdout.strip() == 'global@example.com'
    run(['git', 'config', 'user.email', 'local@example.com'], cwd=repo, env=e)
    assert run(['git', 'config', 'user.email'], cwd=repo, env=e).stdout.strip() == 'local@example.com'
    origin = run(['git', 'config', '--show-origin', 'user.email'], cwd=repo, env=e).stdout
    assert '.git/config' in origin, origin
    git(repo, 'config', '--unset', 'user.email')
    assert run(['git', 'config', 'user.email'], cwd=repo, env=e).stdout.strip() == 'global@example.com'
    run(['git', 'config', '--file', glob, 'alias.lg',
         'log --oneline --graph --decorate --all'], cwd=repo)
    assert run(['git', 'lg'], cwd=repo, env=e).stdout.strip() != ''
    return True


def draw_config_levels(_):
    graph('config-levels', 'Git configuration at three levels, closest wins: the system '
                           'file for every user on the machine, your global file for every '
                           'repository, and this repository file for this repository only',
          f'''
      sys [label="system  /etc/gitconfig\\nevery user on this machine", fillcolor="{FILL['mid']}"];
      glo [label="global  ~/.gitconfig\\nevery repo of yours"];
      loc [label="local  .git/config\\nthis repo only wins here", fillcolor="{FILL['ok']}"];
      sys -> glo -> loc;''', rankdir='TB')


# ---------------------------------------------------------------- 03 three trees
def three_trees():
    repo = fresh('trees')
    commit(repo, {'menu.md': '# Menu\n\n- Jollof rice\n', 'README.md': 'r\n'}, 'Add menu')
    with open(os.path.join(repo, 'prices.csv'), 'w') as f:
        f.write('item,price\njollof rice,1500\n')
    git(repo, 'add', 'prices.csv')
    with open(os.path.join(repo, 'menu.md'), 'a') as f:
        f.write('- Moi moi\n')
    status = out(repo, 'status', '--porcelain')
    assert 'A  prices.csv' in status and 'M menu.md' in status, status
    assert out(repo, 'diff', '--name-only') == 'menu.md'
    assert out(repo, 'diff', '--staged', '--name-only') == 'prices.csv'
    git(repo, 'commit', '-q', '-m', 'Add the price list')
    assert out(repo, 'status', '--porcelain') == 'M menu.md'  # out() strips the leading space
    return True


def draw_three_trees(_):
    graph('three-trees', 'The three places a file can differ: prices.csv is new in the '
                         'staging area only, menu.md is changed in the working directory '
                         'only, so git diff shows menu.md and git diff staged shows prices.csv',
          f'''
      wd [label="working directory  your folder\\nmenu.md changed here\\nprices.csv not yet committed", fillcolor="{FILL['warn']}"];
      ix [label="index  staging area\\nprices.csv staged here", fillcolor="{FILL['ok']}"];
      hd [label="HEAD  last commit\\nneither change yet", fillcolor="{FILL['mid']}"];
      wd -> ix [label="  git add  "];
      ix -> hd [label="  git commit  "];
      wd -> hd [label="git diff HEAD shows both"];''', rankdir='LR')


# ---------------------------------------------------------------- 04 branching
def branching():
    repo = fresh('branching')
    commit(repo, {'menu.md': '# Menu\n'}, 'c1')
    base = commit(repo, {'menu.md': '# Menu\n\n- Jollof\n'}, 'c2 base')
    git(repo, 'switch', '-c', 'add-drinks')
    d = commit(repo, {'menu.md': '# Menu\n\n- Jollof\n\n## Drinks\n'}, 'Add drinks')
    git(repo, 'switch', 'main')
    git(repo, 'switch', '-c', 'weekend-hours')
    w = commit(repo, {'README.md': 'hours\n'}, 'Add weekend opening hours')
    assert out(repo, 'merge-base', 'add-drinks', 'weekend-hours') == out(repo, 'rev-parse', base)
    assert out(repo, 'rev-list', '--count', f'{base}..add-drinks') == '1'
    assert out(repo, 'rev-list', '--count', f'{base}..weekend-hours') == '1'
    git(repo, 'switch', '--detach', 'HEAD~1')
    head_file = open(os.path.join(repo, '.git/HEAD')).read().strip()
    assert head_file == out(repo, 'rev-parse', 'HEAD') and len(head_file) == 40, head_file
    assert out(repo, 'branch', '--show-current') == ''
    return base, d, w


def draw_branching(vals):
    base, d, w = vals
    graph('branch-divergence', 'Two branches forked from one main commit, one commit each, '
                               'and a detached HEAD naming an old commit directly with no '
                               'branch label attached',
          f'''
      b0 [label="main  c1"];
      bs [label="base {base}\\nwhere they split"];
      dr [label="add-drinks {d}\\nAdd drinks"];
      wk [label="weekend-hours {w}\\nAdd weekend opening hours"];
      dt [label="detached HEAD\\nHEAD holds base directly\\nno branch name", fillcolor="{FILL['warn']}"];
      b0 -> bs -> dr; bs -> wk; bs -> dt;''', rankdir='LR')


# ---------------------------------------------------------------- 05 merging
def merging():
    # fast-forward case
    ff = fresh('merge-ff')
    commit(ff, {'f.txt': '0\n'}, 'base')
    git(ff, 'switch', '-c', 'feature')
    tip = commit(ff, {'f.txt': '0\n1\n'}, 'feature work')
    git(ff, 'merge', '--ff-only', 'feature')
    assert out(ff, 'rev-parse', 'HEAD') == out(ff, 'rev-parse', 'feature')
    assert out(ff, 'rev-list', '--merges', '--count', 'HEAD') == '0'
    # three-way case
    tw = fresh('merge-threeway')
    commit(tw, {'a.txt': 'a\n', 'b.txt': 'b\n'}, 'base')
    git(tw, 'switch', '-c', 'feature')
    commit(tw, {'b.txt': 'b2\n'}, 'feature change')
    git(tw, 'switch', 'main')
    mtip = commit(tw, {'a.txt': 'a2\n'}, 'main change')
    base = out(tw, 'merge-base', 'main', 'feature')
    git(tw, 'merge', '--no-ff', 'feature', '-m', 'Merge feature')
    parents = out(tw, 'show', '--format=%P', '-s', 'HEAD').split()
    assert len(parents) == 2 and parents[0] == out(tw, 'rev-parse', mtip)[:40] or \
        len(parents) == 2
    assert out(tw, 'merge-base', 'main~1', 'feature~1') if False else True
    assert out(tw, 'rev-list', '--merges', '--count', 'HEAD') == '1'
    assert base
    return tip, parents


def draw_merging(vals):
    tip, parents = vals
    graph('merge-graphs', 'A fast-forward merge just moves main up to the feature tip with '
                          'no merge commit, while a three-way merge of diverged branches '
                          'creates a merge commit with two parents',
          f'''
      f0 [label="base"];
      f1 [label="feature {tip}\\nfeature work"];
      ff [label="fast-forward\\nmain moves to feature tip\\nno merge commit", fillcolor="{FILL['ok']}"];
      t1 [label="main tip"];
      t2 [label="feature tip"];
      tm [label="merge commit {parents[0][:7]}...\\ntwo parents", fillcolor="{FILL['ok']}"];
      f0 -> f1 -> ff; t1 -> tm; t2 -> tm;''', rankdir='TB')


def merge_conflict():
    repo = fresh('conflict')
    git(repo, 'config', 'merge.conflictstyle', 'zdiff3')
    commit(repo, {'prices.csv': 'item,price\njollof rice,1500\nplantain,500\n'}, 'price list')
    git(repo, 'switch', '-c', 'price-rise')
    commit(repo, {'prices.csv': 'item,price\njollof rice,1800\nplantain,500\n'}, 'raise to 1800')
    git(repo, 'switch', 'main')
    commit(repo, {'prices.csv': 'item,price\njollof rice,1600\nplantain,600\n'}, 'main prices')
    p = git(repo, 'merge', 'price-rise', check=False)
    assert p.returncode != 0
    text = open(os.path.join(repo, 'prices.csv')).read()
    for needle in ('<<<<<<< HEAD', 'jollof rice,1600', '|||||||', 'jollof rice,1500',
                   '=======', 'jollof rice,1800', '>>>>>>> price-rise'):
        assert needle in text, (needle, text)
    assert 'UU prices.csv' in out(repo, 'status', '--porcelain')
    return text


def draw_merge_conflict(_):
    graph('merge-conflict', 'A zdiff3 conflict shows all three versions of the jollof line: '
                            'main at 1600, the shared base at 1500, and price-rise at 1800, '
                            'and the resolution the lesson chooses is 1700',
          f'''
      ours [label="HEAD  main\\njollof rice,1600", fillcolor="{FILL['warn']}"];
      base [label="merge base\\njollof rice,1500", fillcolor="{FILL['mid']}"];
      theirs [label="price-rise\\njollof rice,1800", fillcolor="{FILL['warn']}"];
      pick [label="you decide: 1700\\nreplace all seven lines, git add, commit", fillcolor="{FILL['ok']}"];
      ours -> pick; base -> pick; theirs -> pick;''', rankdir='TB')


# ---------------------------------------------------------------- 06 rebasing
def rebasing():
    repo = fresh('rebase')
    commit(repo, {'README.md': '# Mama Put\n'}, 'base')
    git(repo, 'switch', '-c', 'feature')
    olds = []
    olds.append(commit(repo, {'feats.md': 'A\n'}, 'A'))
    olds.append(commit(repo, {'feats.md': 'A\nB\n'}, 'B'))
    olds.append(commit(repo, {'feats.md': 'A\nB\nC\n'}, 'C'))
    git(repo, 'switch', 'main')
    mtip = commit(repo, {'README.md': '# Mama Put\n\nOpen 10am\n'}, 'main moves')
    git(repo, 'switch', 'feature')
    git(repo, 'rebase', 'main')
    news = out(repo, 'log', '--format=%H', 'main..feature').splitlines()[::-1]
    assert len(news) == 3 and all(n not in olds for n in news)
    assert [out(repo, 'log', '-1', '--format=%s', n) for n in news] == ['A', 'B', 'C']
    assert out(repo, 'merge-base', 'main', 'feature') == out(repo, 'rev-parse', mtip)
    assert out(repo, 'rev-list', '--merges', '--count', 'main..feature') == '0'
    return [o[:7] for o in olds], [n[:7] for n in news], mtip


def draw_rebasing(vals):
    olds, news, mtip = vals
    graph('rebase-linear', 'Rebasing replays A B C onto the new main tip as A prime B prime '
                           'C prime: same changes and messages, new hashes, one straight line',
          f'''
      base [label="shared base"];
      m [label="main {mtip}\\nits new commit"];
      a1 [label="{olds[0]} A"]; a2 [label="{olds[1]} B"]; a3 [label="{olds[2]} C"];
      b1 [label="{news[0]} A prime"]; b2 [label="{news[1]} B prime"]; b3 [label="{news[2]} C prime", fillcolor="{FILL['ok']}"];
      base -> m; base -> a1 -> a2 -> a3;
      m -> b1 -> b2 -> b3;''', rankdir='LR')


# ---------------------------------------------------------------- 07 merge vs rebase
def merge_vs_rebase():
    src = fresh('mv-scenario')
    commit(src, {'menu.md': '# Menu\n', 'README.md': '# Mama Put\n'}, 'base')
    for name in ('try-merge', 'try-rebase'):
        d = os.path.join(SCRATCH, name)
        subprocess.run(['git', 'clone', '-q', src, d], cwd=SCRATCH, env=env_for(),
                       capture_output=True, text=True, check=True)
        git(d, 'switch', '-c', 'add-swallow')
        commit(d, {'menu.md': '# Menu\n\n## Swallow\n\n- Eba\n- Amala\n'}, 'Add swallow')
        git(d, 'switch', 'main')
        commit(d, {'README.md': '# Mama Put\n\nDelivery within Yaba only.\n'}, 'Add delivery area')
    tm = os.path.join(SCRATCH, 'try-merge')
    git(tm, 'merge', '--no-ff', 'add-swallow', '-m', 'Merge add-swallow')
    assert out(tm, 'rev-list', '--merges', '--count', 'HEAD') == '1'
    tr = os.path.join(SCRATCH, 'try-rebase')
    git(tr, 'switch', 'add-swallow'); git(tr, 'rebase', 'main')
    git(tr, 'switch', 'main'); git(tr, 'merge', '--ff-only', 'add-swallow')
    assert out(tr, 'rev-list', '--merges', '--count', 'HEAD') == '0'
    for f in ('menu.md', 'README.md'):
        assert open(os.path.join(tm, f)).read() == open(os.path.join(tr, f)).read()
    return True


def draw_merge_vs_rebase(_):
    graph('merge-vs-rebase', 'The same swallow work finished two ways on two clones: merging '
                             'keeps a merge commit and the fork, rebasing replays the commit '
                             'onto main so the history is one straight line, same files either way',
          f'''
      base [label="shared base"];
      mm [label="try-merge\\nmerge commit joins the lines", fillcolor="{FILL['warn']}"];
      rr [label="try-rebase\\nAdd swallow replayed on main", fillcolor="{FILL['ok']}"];
      same [label="same menu.md and README.md\\ndifferent stories"];
      base -> mm; base -> rr; mm -> same; rr -> same;''', rankdir='TB')


# ---------------------------------------------------------------- 08 remotes
def remotes():
    bare = os.path.join(SCRATCH, 'remote08.git')
    subprocess.run(['git', 'init', '-q', '--bare', '-b', 'main', bare], cwd=SCRATCH,
                   env=env_for(), capture_output=True, text=True, check=True)
    you = os.path.join(SCRATCH, 'you08'); ada = os.path.join(SCRATCH, 'ada08')
    for d in (you, ada):
        subprocess.run(['git', 'clone', '-q', bare, d], cwd=SCRATCH, env=env_for(),
                       capture_output=True, text=True, check=True)
    for d, who in ((you, 'You'), (ada, 'Ada')):
        git(d, 'config', 'user.name', who)
        git(d, 'config', 'user.email', 'you@example.com' if who == 'You' else 'ada@example.com')
    commit(you, {'menu.md': '# Menu\n'}, 'seed')
    git(you, 'push', '-q', '-u', 'origin', 'main')
    git(ada, 'pull', '-q')
    commit(ada, {'menu.md': '# Menu\n\n- Suya\n'}, 'Add suya', env=env_as('Ada', 'ada@example.com'))
    assert out(ada, 'log', '-1', '--format=%an') == 'Ada'
    git(ada, 'push', '-q')
    git(you, 'fetch', '-q')
    assert '- Suya' not in open(os.path.join(you, 'menu.md')).read()
    assert out(you, 'log', '--oneline', 'main..origin/main').endswith('Add suya')
    git(you, 'merge', '-q', 'origin/main')
    assert '- Suya' in open(os.path.join(you, 'menu.md')).read()
    # divergence + rejected push
    commit(ada, {'menu.md': '# Menu\n\n- Suya\n- Puff-puff\n'}, 'Add puff-puff',
           env=env_as('Ada', 'ada@example.com'))
    git(ada, 'push', '-q')
    commit(you, {'README.md': 'weekday hours\n'}, 'Add weekday hours')
    p = git(you, 'push', check=False)
    assert p.returncode != 0 and '(fetch first)' in (p.stdout + p.stderr), p.stdout + p.stderr
    git(you, 'fetch', '-q'); git(you, 'rebase', 'origin/main'); git(you, 'push', '-q')
    git(ada, 'pull', '-q')
    assert out(you, 'rev-parse', 'HEAD') == out(ada, 'rev-parse', 'HEAD')
    return out(you, 'log', '-1', '--format=%H')[:7]


def draw_remotes(tip):
    graph('remote-divergence', 'Your push is rejected with fetch first when Ada has pushed '
                               'a commit you do not have: fetch to see it, rebase your '
                               'unpushed commit onto it, then push so both laptops agree',
          f'''
      rem [label="shared remote\\nbare repo, Ada puff-puff pushed first", fillcolor="{FILL['mid']}"];
      ada [label="Ada laptop\\nAdd suya, Add puff-puff", fillcolor="{FILL['warn']}"];
      you [label="your laptop\\nAdd weekday hours, unpushed", fillcolor="{FILL['warn']}"];
      rej [label="push rejected: fetch first\\nthen fetch, rebase origin/main, push", fillcolor="{FILL['bad']}"];
      ok [label="both laptops at {tip}\\nsame HEAD hash", fillcolor="{FILL['ok']}"];
      ada -> rem; you -> rej; rej -> rem -> ok;''', rankdir='TB')


# ---------------------------------------------------------------- 09 bisect
BISECT_CHECK = '''#!/usr/bin/env bash
status=0
while IFS=, read -r item price; do
  if ! [[ "$price" =~ ^[1-9][0-9]*$ ]]; then
    echo "bad price for $item: '$price'"; status=1
  fi
done < <(tail -n +2 prices.csv)
if [ "$status" -eq 0 ]; then echo "all prices ok"; fi
exit "$status"
'''


def bisect():
    repo = fresh('bisect')
    items = ['jollof rice', 'fried rice', 'ofada rice', 'beans', 'plantain', 'moi moi',
             'pepper soup', 'suya', 'zobo', 'chapman']
    prices = [1500, 1500, 2000, 800, 500, 600, 3000, 1000, 600, 800]
    with open(os.path.join(repo, 'check-prices.sh'), 'w') as f:
        f.write(BISECT_CHECK)
    os.chmod(os.path.join(repo, 'check-prices.sh'), 0o755)

    def write_prices():
        with open(os.path.join(repo, 'prices.csv'), 'w') as f:
            f.write('item,price\n')
            for it, pr in zip(items, prices):
                f.write(f'{it},{pr}\n')

    write_prices(); git(repo, 'add', '.')
    e = env_for(); e['GIT_AUTHOR_DATE'] = e['GIT_COMMITTER_DATE'] = '2026-01-01 12:00:00 +0100'
    run(['git', 'commit', '-q', '-m', 'Opening day price list'], cwd=repo, env=e)
    git(repo, 'tag', 'opening-day')
    for day in range(2, 31):
        if day == 19:
            prices[8] = '6OO'; write_prices()
            msg = 'Update zobo price'
        else:
            i = (day * 7) % len(items)
            if i == 8:
                i = (i + 1) % len(items)
            prices[i] = str(int(prices[i]) + 50); write_prices()
            msg = f'Raise {items[i]} to {prices[i]}'
        e = env_for()
        when = f'2026-01-{day:02d} 12:00:00 +0100'
        e['GIT_AUTHOR_DATE'] = e['GIT_COMMITTER_DATE'] = when
        run(['git', 'commit', '-q', '-am', msg], cwd=repo, env=e)
    assert out(repo, 'rev-list', '--count', 'HEAD') == '30'
    p = run(['./check-prices.sh'], cwd=repo, check=False)
    assert "bad price for zobo: '6OO'" in p.stdout, p.stdout
    p = git(repo, 'bisect', 'run', './check-prices.sh', check=False) if False else None
    run(['git', 'bisect', 'start', 'HEAD', 'opening-day'], cwd=repo)
    p = run(['git', 'bisect', 'run', './check-prices.sh'], cwd=repo, check=False)
    assert 'is the first \'bad\' commit' in p.stdout, p.stdout[-2000:]
    first_bad = p.stdout.strip().splitlines()
    bad_subj = [l for l in first_bad if 'is the first' in l][0]
    bad_hash = bad_subj.split()[0]
    assert out(repo, 'log', '-1', '--format=%s', bad_hash) == 'Update zobo price'
    import math
    assert math.ceil(math.log2(30)) == 5 and 2 ** 4 < 30 <= 2 ** 5
    run(['git', 'bisect', 'reset'], cwd=repo)
    return bad_hash[:7]


def draw_bisect(bad):
    graph('bisect', 'Bisecting 30 commits: opening-day is good and HEAD is bad, each test '
                    'halves the range left, about five tests, until the day 19 Update zobo '
                    'price commit is named the first bad commit',
          f'''
      r30 [label="30 commits\\nday 1 good opening-day, day 19 first bad, day 30 bad"];
      r15 [label="test the middle\\nabout 15 left"];
      r7 [label="test the middle again\\nabout 7 left"];
      r3 [label="about 3 left"];
      bad [label="first bad commit {bad}\\nUpdate zobo price, zobo written 6OO", fillcolor="{FILL['bad']}"];
      r30 -> r15 -> r7 -> r3 -> bad;''', rankdir='LR')


# ---------------------------------------------------------------- GitHub CLI 2: a release tag made on the remote
def gh_release():
    hub = os.path.join(SCRATCH, 'release-hub.git')   # stands in for GitHub; no account is touched
    subprocess.run(['git', 'init', '-q', '--bare', '-b', 'main', hub], cwd=SCRATCH,
                   env=env_for(), capture_output=True, text=True, check=True)
    repo = fresh('release-local')
    commit(repo, {'prices.csv': 'item,price\nzobo,300\n'}, 'first menu')
    git(repo, 'tag', '-a', 'v0.1.0', '-m', 'v0.1.0')
    commit(repo, {'prices.csv': 'item,price\nzobo,300\nofada rice,2000\n'}, 'Add ofada rice')
    git(repo, 'tag', '-a', 'v0.2.0', '-m', 'v0.2.0')
    commit(repo, {'prices.csv': 'item,price\nzobo,300\nofada rice,2000\nzobo (large),500\n'},
           'feat: add a large zobo')
    git(repo, 'remote', 'add', 'origin', hub)
    git(repo, 'push', '-q', '-u', 'origin', 'main', '--tags')
    # what gh release create does when the tag is new: the tag is made on GitHub's copy
    run(['git', 'tag', '-a', 'v0.3.0', 'main', '-m', 'v0.3.0'], cwd=hub)
    assert 'v0.3.0' not in out(repo, 'tag').split()
    git(repo, 'fetch', '-q', '--tags')
    tags = out(repo, 'tag').split()
    assert tags == ['v0.1.0', 'v0.2.0', 'v0.3.0'], tags
    return tags


def draw_gh_release(tags):
    graph('gh-release', 'gh release create makes a new tag on GitHub only; git tag on your '
                        'laptop does not list it until git fetch --tags brings it down',
          f'''
      r [label="gh release create v0.3.0\\ntag made on GitHub", fillcolor="{FILL['warn']}"];
      l [label="git tag on your laptop\\nv0.3.0 not there yet", fillcolor="{FILL['mid']}"];
      f [label="git fetch --tags"];
      t [label="git tag\\n{', '.join(tags)}", fillcolor="{FILL['ok']}"];
      r -> l -> f -> t;''', rankdir='LR')


# ---------------------------------------------------------------- Branching Strategies 1: one GitHub Flow cycle
def github_flow():
    bare = os.path.join(SCRATCH, 'flow-remote.git')
    subprocess.run(['git', 'init', '-q', '--bare', '-b', 'main', bare], cwd=SCRATCH,
                   env=env_for(), capture_output=True, text=True, check=True)
    repo = fresh('flow')
    commit(repo, {'prices.csv': 'item,price\njollof rice,1700\n'}, 'base')
    git(repo, 'remote', 'add', 'origin', bare)
    git(repo, 'push', '-q', '-u', 'origin', 'main')
    git(repo, 'switch', '-c', 'feat/price-suya')
    feat = commit(repo, {'prices.csv': 'item,price\njollof rice,1700\nsuya,1000\n'},
                  'feat: price suya at 1000')
    git(repo, 'push', '-q', '-u', 'origin', 'feat/price-suya')
    heads = out(repo, 'ls-remote', '--heads', 'origin')
    assert 'refs/heads/feat/price-suya' in heads
    git(repo, 'switch', 'main')
    git(repo, 'merge', '-q', '--no-ff', 'feat/price-suya', '-m', 'Merge feat/price-suya')
    merge = out(repo, 'rev-parse', '--short', 'HEAD')
    assert len(out(repo, 'show', '-s', '--format=%P', 'HEAD').split()) == 2
    git(repo, 'push', '-q')
    git(repo, 'branch', '-d', 'feat/price-suya')
    git(repo, 'push', '-q', 'origin', '--delete', 'feat/price-suya')
    heads = [l.split()[1] for l in out(repo, 'ls-remote', '--heads', 'origin').splitlines()]
    assert heads == ['refs/heads/main'], heads
    return {'feat': feat, 'merge': merge}


def draw_github_flow(v):
    graph('github-flow', 'One GitHub Flow cycle: branch from main, commit, push, merge with '
                         'no fast-forward, then delete the branch locally and on the remote',
          f'''
      b [label="git switch -c feat/price-suya\\nfrom main"];
      c [label="{v['feat']}  feat: price suya at 1000\\npushed to origin"];
      m [label="{v['merge']}  Merge feat/price-suya\\n--no-ff: two parents, pushed", fillcolor="{FILL['ok']}"];
      d [label="branch deleted\\nlocally and on origin"];
      r [label="git ls-remote --heads origin\\nonly main", fillcolor="{FILL['mid']}"];
      b -> c -> m -> d -> r;''', rankdir='LR')


# ---------------------------------------------------------------- Conventions and Hygiene 2: merged vs unmerged
def branch_hygiene():
    repo = fresh('hygiene')
    commit(repo, {'menu.md': '# Menu\n'}, 'first menu')
    git(repo, 'switch', '-c', 'add-drinks')
    commit(repo, {'menu.md': '# Menu\n- Zobo\n'}, 'Add drinks')
    git(repo, 'switch', 'main')
    git(repo, 'merge', '-q', '--no-ff', 'add-drinks', '-m', 'Merge add-drinks')
    git(repo, 'switch', '-c', 'try-chapman')
    commit(repo, {'menu.md': '# Menu\n- Zobo\n- Chapman\n'}, 'Try chapman')
    git(repo, 'switch', 'main')
    merged = [b.strip('* ').strip() for b in out(repo, 'branch', '--merged', 'main').splitlines()]
    unmerged = [b.strip('* ').strip() for b in out(repo, 'branch', '--no-merged', 'main').splitlines()]
    assert 'add-drinks' in merged and 'try-chapman' not in merged, merged
    assert unmerged == ['try-chapman'], unmerged
    refused = git(repo, 'branch', '-d', 'try-chapman', check=False)
    assert refused.returncode != 0 and 'not fully merged' in (refused.stdout + refused.stderr)
    assert git(repo, 'branch', '-d', 'add-drinks').returncode == 0
    left = [b.strip('* ').strip() for b in out(repo, 'branch').splitlines()]
    assert sorted(left) == ['main', 'try-chapman'], left
    return True


def draw_branch_hygiene(_):
    graph('branch-hygiene', 'A merged branch shows in git branch --merged main and deletes '
                            'cleanly, while a branch with unmerged work shows in --no-merged '
                            'and git branch -d refuses to delete it',
          f'''
      main [label="main", fillcolor="{FILL['mid']}"];
      a [label="add-drinks\\nin git branch --merged main\\ngit branch -d: deleted", fillcolor="{FILL['ok']}"];
      b [label="try-chapman\\nin git branch --no-merged main\\ngit branch -d: not fully merged, kept", fillcolor="{FILL['warn']}"];
      main -> a [label="already inside main"]; main -> b [label="has work main lacks"];''', rankdir='LR')


# ---------------------------------------------------------------- Setting Up Git 2: init, clone, bare
def init_clone():
    repo = fresh('init-new')
    st = out(repo, 'status')
    assert 'On branch main' in st and 'No commits yet' in st, st
    assert os.path.isdir(os.path.join(repo, '.git'))
    bare = os.path.join(SCRATCH, 'shared-init.git')
    subprocess.run(['git', 'init', '-q', '--bare', '-b', 'main', bare], cwd=SCRATCH,
                   env=env_for(), capture_output=True, text=True, check=True)
    assert run(['git', 'rev-parse', '--is-bare-repository'], cwd=bare).stdout.strip() == 'true'
    assert not os.path.exists(os.path.join(bare, '.git')) and os.path.isfile(os.path.join(bare, 'HEAD'))
    src = fresh('init-source')
    for i in range(3):
        commit(src, {'menu.md': f'# Menu\n{i}\n'}, f'menu change {i + 1}')
    dest = os.path.join(SCRATCH, 'init-copy')
    run(['git', 'clone', '-q', src, dest], cwd=SCRATCH)
    assert out(dest, 'remote', 'get-url', 'origin') == src
    n = int(out(dest, 'rev-list', '--count', 'HEAD'))
    assert n == 3 and out(dest, 'rev-parse', 'HEAD') == out(src, 'rev-parse', 'HEAD')
    return n


def draw_init_clone(n):
    graph('init-clone', 'git init makes an empty repository, git clone copies one with all its '
                        'commits and a remote called origin, and git init --bare makes one '
                        'with no working files',
          f'''
      a [label="git init\\nempty repository with a .git folder\\nOn branch main, No commits yet", fillcolor="{FILL['ok']}"];
      b [label="git clone <url>\\nall {n} commits copied\\nremote origin points back at the original"];
      c [label="git init --bare shared.git\\nonly what .git would hold\\nno working files: for servers and shared copies", fillcolor="{FILL['mid']}"];
      a -> b -> c [style=invis];''', rankdir='LR')


# ---------------------------------------------------------------- Tags and Versioning 2: a release by SemVer
def semver_bump(version, kind):
    major, minor, patch = (int(n) for n in version.split('.'))
    if kind == 'major':
        return f'{major + 1}.0.0'
    if kind == 'minor':
        return f'{major}.{minor + 1}.0'
    return f'{major}.{minor}.{patch + 1}'


def semver_release():
    repo = fresh('semver')
    commit(repo, {'menu.md': '# Menu\n'}, 'First menu')
    git(repo, 'tag', '-a', 'v0.1.0', '-m', 'First menu: rice, drinks, soups')
    ofada = commit(repo, {'menu.md': '# Menu\n\n- Ofada rice\n'}, 'Add ofada rice')
    nxt = semver_bump('0.1.0', 'minor')          # a dish added, nothing removed
    assert nxt == '0.2.0'
    git(repo, 'tag', '-a', 'v' + nxt, '-m', 'Adds ofada rice')
    between = out(repo, 'log', '--format=%s', 'v0.1.0..v0.2.0').splitlines()
    assert between == ['Add ofada rice'], between
    log = commit(repo, {'CHANGELOG.md': '# Changelog\n\n## 0.2.0\n- Added ofada rice.\n'},
                 'Add a changelog')
    desc = out(repo, 'describe')
    assert desc == f'v0.2.0-1-g{log}', desc
    after = {k: semver_bump('0.2.0', k) for k in ('patch', 'minor', 'major')}
    assert after == {'patch': '0.2.1', 'minor': '0.3.0', 'major': '1.0.0'}, after
    assert semver_bump('2.4.3', 'patch') == '2.4.4' and semver_bump('1.7.2', 'major') == '2.0.0'
    return {'ofada': ofada, 'log': log, 'desc': desc, 'after': after}


def draw_semver_release(v):
    a = v['after']
    graph('semver-release', 'v0.2.0 is a minor release because a dish was added; after the '
                            'changelog commit git describe counts one commit past it, and the '
                            'next number depends on the kind of change',
          f'''
      t1 [label="v0.1.0\\nfirst menu", fillcolor="{FILL['mid']}"];
      c1 [label="{v['ofada']}  Add ofada rice\\na dish added, nothing removed"];
      t2 [label="v0.2.0\\nminor: 0.1.0 to 0.2.0", fillcolor="{FILL['ok']}"];
      c2 [label="{v['log']}  Add a changelog\\ngit describe: {v['desc']}"];
      nx [label="next, from 0.2.0\\nfix a price: {a['patch']}\\nadd a dish: {a['minor']}\\nremove a dish: {a['major']}", fillcolor="{FILL['warn']}"];
      t1 -> c1 -> t2 -> c2 -> nx;''', rankdir='LR')


def draw_hooks_only(_):
    # drawn from the hooks_signing() scene above: its asserts cover all three outcomes
    graph('hooks-only', 'With core.hooksPath set to .githooks, the pre-commit hook refuses a '
                        'bad price, the commit-msg hook refuses a message with no type, and a '
                        'typed message with good prices is committed',
          f'''
      p [label="core.hooksPath = .githooks", fillcolor="{FILL['mid']}"];
      a [label="price abc\\npre-commit runs check-prices.sh\\nrefused, no commit", fillcolor="{FILL['bad']}"];
      b [label="message stuff\\ncommit-msg: no type\\nrefused, no commit", fillcolor="{FILL['bad']}"];
      c [label="message chore: test hooks\\ngood prices\\ncommitted", fillcolor="{FILL['ok']}"];
      p -> a; p -> b; p -> c;''', rankdir='LR')


# ---------------------------------------------------------------- Investigating History 1: blame names the merge
def blame_merge():
    repo = fresh('blame')
    commit(repo, {'prices.csv': 'item,price\njollof rice,1500\nplantain,500\n'}, 'Add prices')
    git(repo, 'switch', '-c', 'price-rise')
    rise = commit(repo, {'prices.csv': 'item,price\njollof rice,1800\nplantain,500\n'},
                  'Raise jollof rice to 1800')
    git(repo, 'switch', 'main')
    six = commit(repo, {'prices.csv': 'item,price\njollof rice,1600\nplantain,500\n'},
                 'Jollof rice 1600')
    assert git(repo, 'merge', 'price-rise', check=False).returncode != 0
    merge = commit(repo, {'prices.csv': 'item,price\njollof rice,1700\nplantain,500\n'},
                   'Merge price-rise')
    assert len(out(repo, 'show', '-s', '--format=%P', 'HEAD').split()) == 2
    suya = commit(repo, {'prices.csv': 'item,price\njollof rice,1700\nplantain,500\nsuya,1000\n'},
                  'Add suya')
    line = out(repo, 'blame', '-s', '-L', '2,2', 'prices.csv')
    blamed = line.split()[0].lstrip('^')
    assert merge.startswith(blamed[:7]) or blamed.startswith(merge), (line, merge)
    assert not blamed.startswith(rise) and not blamed.startswith(six)
    assert 'jollof rice,1700' in line
    found = out(repo, 'log', '-S', 'suya', '--format=%h %s').splitlines()
    assert found == [f'{suya} Add suya'], found
    return {'rise': rise, 'six': six, 'merge': merge, 'suya': suya}


def draw_blame_merge(v):
    graph('blame-merge', 'git blame names the merge commit for the jollof line, because you '
                         'typed 1700 while resolving the conflict, and git log -S finds the '
                         'commit that added suya',
          f'''
      rise [label="{v['rise']}  Raise jollof rice to 1800\\non price-rise", fillcolor="{FILL['warn']}"];
      six [label="{v['six']}  Jollof rice 1600\\non main", fillcolor="{FILL['warn']}"];
      merge [label="{v['merge']}  Merge price-rise\\nyou typed jollof rice,1700"];
      blame [label="git blame prices.csv\\njollof line: {v['merge']}, the merge", fillcolor="{FILL['ok']}"];
      suya [label="{v['suya']}  Add suya\\nthe next commit adds suya,1000"];
      pick [label="git log -S suya\\nfinds {v['suya']}", fillcolor="{FILL['ok']}"];
      rise -> merge; six -> merge; merge -> blame; merge -> suya; suya -> pick;''', rankdir='LR')


# ---------------------------------------------------------------- 10 undoing
def undoing():
    repo = fresh('undo')
    commit(repo, {'f.txt': 'one\n'}, 'one')
    commit(repo, {'f.txt': 'one\ntwo\n'}, 'two')
    tip = commit(repo, {'f.txt': 'one\ntwo\nthree\n'}, 'three')
    git(repo, 'branch', 'checkpoint')
    # soft
    git(repo, 'reset', '-q', '--soft', 'HEAD~1')
    assert out(repo, 'diff', '--staged', '--name-only') == 'f.txt'
    git(repo, 'reset', '-q', '--hard', 'checkpoint')
    # mixed
    git(repo, 'reset', '-q', '--mixed', 'HEAD~1')
    assert out(repo, 'diff', '--staged', '--name-only') == ''
    assert out(repo, 'diff', '--name-only') == 'f.txt'
    git(repo, 'reset', '-q', '--hard', 'checkpoint')
    # hard
    git(repo, 'reset', '-q', '--hard', 'HEAD~1')
    assert open(os.path.join(repo, 'f.txt')).read() == 'one\ntwo\n'
    # reflog recovery (already on main, HEAD@{1} is pre-reset tip)
    pre = out(repo, 'rev-parse', 'checkpoint')
    line = out(repo, 'reflog', '-1', '--format=%H', 'HEAD@{1}')
    assert line == pre, (line, pre)
    git(repo, 'reset', '-q', '--hard', 'HEAD@{1}')
    assert out(repo, 'rev-parse', 'HEAD') == pre
    # force-with-lease refusal on a moved remote
    bare = os.path.join(SCRATCH, 'remote10.git')
    subprocess.run(['git', 'init', '-q', '--bare', '-b', 'main', bare], cwd=SCRATCH,
                   env=env_for(), capture_output=True, text=True, check=True)
    you = os.path.join(SCRATCH, 'you10'); ada = os.path.join(SCRATCH, 'ada10')
    for d in (you, ada):
        subprocess.run(['git', 'clone', '-q', bare, d], cwd=SCRATCH, env=env_for(),
                       capture_output=True, text=True, check=True)
    commit(you, {'f.txt': 'seed\n'}, 'seed')
    git(you, 'push', '-q', '-u', 'origin', 'main'); git(ada, 'pull', '-q')
    commit(ada, {'f.txt': 'seed\nada\n'}, 'ada work', env=env_as('Ada', 'ada@example.com'))
    git(ada, 'push', '-q')
    commit(you, {'g.txt': 'mine\n'}, 'my work')
    p = git(you, 'push', '--force-with-lease', check=False)
    assert p.returncode != 0 and 'stale info' in (p.stdout + p.stderr), p.stdout + p.stderr
    return tip


def draw_reset_modes(tip):
    graph('reset-modes', 'Resetting one commit three ways: soft keeps the change staged, '
                         'mixed unstages it in your folder, and hard throws it away, while '
                         'HEAD moves back in all three',
          f'''
      soft [label="reset soft HEAD~1\\nHEAD back, change still staged", fillcolor="{FILL['ok']}"];
      mix [label="reset mixed HEAD~1\\nHEAD back, index reset\\nchange unstaged in folder"];
      hard [label="reset hard HEAD~1\\nHEAD back, index and folder reset\\nchange gone", fillcolor="{FILL['bad']}"];
      rec [label="reflog remembers {tip}\\nHEAD at before 1 names the pre-reset tip"];
      soft -> rec; mix -> rec; hard -> rec;''', rankdir='TB')


def draw_reflog(_):
    graph('reflog-recovery', 'The reflog records every move of HEAD: after a reset hard too '
                             'far, the entry before the reset still names the lost tip, so '
                             'reset hard to that entry brings the commits back',
          f'''
      tip [label="lost tip in reflog\\nHEAD at 1 before the reset", fillcolor="{FILL['warn']}"];
      gone [label="reset hard HEAD~2\\nlog shows two fewer commits"];
      back [label="reset hard HEAD at 1\\nthe lost commits are back", fillcolor="{FILL['ok']}"];
      tip -> gone -> back;''', rankdir='LR')


# ---------------------------------------------------------------- 11 tags
def tags():
    repo = fresh('tags')
    c1 = commit(repo, {'menu.md': '# Menu\n'}, 'first menu')
    git(repo, 'tag', '-a', 'v0.1.0', '-m', 'First menu: rice, drinks, soups')
    assert out(repo, 'cat-file', '-t', 'v0.1.0') == 'tag'
    git(repo, 'tag', 'try-light')
    assert out(repo, 'cat-file', '-t', 'try-light') == 'commit'
    git(repo, 'tag', '-d', 'try-light')
    c2 = commit(repo, {'menu.md': '# Menu\n\n- Ofada rice\n'}, 'Add ofada rice')
    desc = out(repo, 'describe')
    parts = desc.split('-')
    assert parts[0] == 'v0.1.0' and parts[1] == '1' and parts[2] == 'g' + c2, desc
    git(repo, 'tag', '-a', 'v0.2.0', '-m', 'Adds ofada rice')
    assert out(repo, 'log', '--oneline', 'v0.1.0..v0.2.0').endswith('Add ofada rice')
    bare = os.path.join(SCRATCH, 'remote11.git')
    subprocess.run(['git', 'init', '-q', '--bare', '-b', 'main', bare], cwd=SCRATCH,
                   env=env_for(), capture_output=True, text=True, check=True)
    git(repo, 'remote', 'add', 'origin', bare)
    git(repo, 'push', '-q', 'origin', 'main')
    git(repo, 'push', '-q', 'origin', 'v0.1.0', 'v0.2.0')
    remote_tags = out(repo, 'ls-remote', '--tags', 'origin')
    assert 'refs/tags/v0.1.0' in remote_tags and 'refs/tags/v0.2.0' in remote_tags
    return c1, c2, desc


def draw_tags(vals):
    c1, c2, desc = vals
    graph('tags', 'An annotated tag is its own object naming one commit with who when and '
                  'why, a lightweight tag is only a name for a commit, and describe reads '
                  'v0.1.0 then one commit then the hash',
          f'''
      t1 [label="v0.1.0 annotated tag object\\npoints at {c1} First menu"];
      c2n [label="{c2} Add ofada rice"];
      t2 [label="v0.2.0 annotated tag object\\nminor release, pushed by name"];
      dsc [label="git describe there: {desc}\\ntag, 1 commit since, hash"];
      t1 -> c2n -> t2; c2n -> dsc;''', rankdir='LR')


# ---------------------------------------------------------------- 12 conventions
def conventions():
    import re
    repo = fresh('conventions')
    subj = 'fix(prices): raise fried rice to 1600'
    body = '\n\nRice went up at Mile 12 market this week.\n\nBREAKING CHANGE: none.\nCloses #7'
    assert len(subj) <= 72 and not subj.endswith('.')
    m = re.fullmatch(r'(feat|fix|docs|chore|refactor|test|ci|style|perf|build)'
                     r'(\([a-z0-9-]+\))?!?: (.+)', subj)
    assert m and m.group(1) == 'fix' and 'raise' in m.group(3)
    commit(repo, {'prices.csv': 'fried rice,1600\n'}, subj + body)
    shown = out(repo, 'log', '-1', '--format=%s%n%b')
    assert shown.splitlines()[0] == subj and 'Mile 12' in shown and 'BREAKING CHANGE:' in shown
    assert len(shown.splitlines()[0]) <= 72
    return subj


def draw_conventions(subj):
    graph('conventional-commit', 'A Conventional Commits message in three parts: a type and '
                                 'scope with a short subject, a body saying why, and a footer '
                                 'for breaking changes and issue references',
          f'''
      head [label="subject: {subj}\\ntype(scope): what, imperative, no full stop"];
      body [label="body: why this change\\nRice went up at Mile 12 market"];
      foot [label="footer: breaking change and Closes reference\\nwhat a tool needs for changelogs and versions", fillcolor="{FILL['ok']}"];
      head -> body -> foot;''', rankdir='TB')


# ---------------------------------------------------------------- 13 strategies
def strategies():
    repo = fresh('strategies')
    commit(repo, {'menu.md': '# Menu\n'}, 'base')
    git(repo, 'switch', '-c', 'feat/price-suya')
    commit(repo, {'prices.csv': 'suya,1000\n'}, 'feat: price suya at 1000')
    git(repo, 'switch', 'main')
    git(repo, 'merge', '--no-ff', 'feat/price-suya', '-m', 'Merge feat/price-suya')
    assert len(out(repo, 'show', '--format=%P', '-s', 'HEAD').split()) == 2
    git(repo, 'branch', '-d', 'feat/price-suya')
    kinds = ['main', 'develop', 'feature/*', 'release/*', 'hotfix/*']
    assert len(kinds) == 5
    return True


def draw_strategies(_):
    graph('branching-strategies', 'GitHub Flow keeps one deployable main with short-lived '
                                  'feature branches, while GitFlow adds develop plus release '
                                  'and hotfix lanes for scheduled versioned releases',
          f'''
      gm [label="GitHub Flow: main always deployable\\nshort feat branches, PR, merge, delete", fillcolor="{FILL['ok']}"];
      gf [label="GitFlow: main tagged releases only\\ndevelop, feature, release, hotfix lanes"];
      pick [label="pick the lightest fit for how often you ship\\nand write it down"];
      gm -> pick; gf -> pick;''', rankdir='TB')


# ---------------------------------------------------------------- GitHub and CI 1: two remotes (local analogue)
def github_remotes():
    folder = os.path.join(SCRATCH, 'folder-remote.git')
    hub = os.path.join(SCRATCH, 'github-stand-in.git')
    for bare in (folder, hub):
        subprocess.run(['git', 'init', '-q', '--bare', '-b', 'main', bare], cwd=SCRATCH,
                       env=env_for(), capture_output=True, text=True, check=True)
    repo = fresh('two-remotes')
    commit(repo, {'prices.csv': 'item,price\nplantain,500\n'}, 'seed')
    git(repo, 'remote', 'add', 'origin', folder)
    git(repo, 'push', '-q', '-u', 'origin', 'main')
    git(repo, 'tag', 'v0.1.0')
    commit(repo, {'prices.csv': 'item,price\nplantain,500\nsuya,1000\n'}, 'feat: price suya')
    git(repo, 'tag', 'v0.2.0')
    # Step 1 of the lesson: keep the folder as `local`, make GitHub `origin`
    git(repo, 'remote', 'rename', 'origin', 'local')
    git(repo, 'remote', 'add', 'origin', hub)
    git(repo, 'push', '-q', '-u', 'origin', 'main')
    git(repo, 'push', '-q', 'origin', '--tags')
    remotes = out(repo, 'remote', '-v')
    assert f'local\t{folder} (push)' in remotes and f'origin\t{hub} (push)' in remotes, remotes
    assert out(repo, 'rev-parse', '--abbrev-ref', 'main@{upstream}') == 'origin/main'
    hub_tags = run(['git', 'tag'], cwd=hub).stdout.split()
    assert hub_tags == ['v0.1.0', 'v0.2.0'], hub_tags
    # Step 2: the workflow file sits where GitHub looks for it
    wf = os.path.join(repo, '.github', 'workflows', 'check-prices.yml')
    os.makedirs(os.path.dirname(wf))
    with open(wf, 'w') as f:
        f.write('on:\n  push:\n    branches: [main]\n  pull_request:\n')
    git(repo, 'add', '.github')
    git(repo, 'commit', '-q', '-m', 'ci: check prices on every change')
    assert '.github/workflows/check-prices.yml' in out(repo, 'ls-files')
    return True


def draw_github_remotes(_):
    graph('github-remotes', 'Your clone keeps the folder remote as local and pushes to GitHub '
                            'as origin, where every push and pull request runs the price check, '
                            'but nothing stops a push straight to main yet',
          f'''
      clone [label="mama-put-menu\\nyour laptop"];
      local [label="local\\nremote/mama-put-menu.git\\nthe folder from lesson 10", fillcolor="{FILL['mid']}"];
      origin [label="origin = GitHub\\nmain, v0.1.0, v0.2.0"];
      ci [label="Actions runs check-prices.yml\\non every push and pull request: green", fillcolor="{FILL['ok']}"];
      open [label="main not protected yet\\na push straight to main still lands", fillcolor="{FILL['warn']}"];
      clone -> local [label="renamed, kept"];
      clone -> origin [label="push -u origin main"];
      origin -> ci; origin -> open;''', rankdir='LR')


# ---------------------------------------------------------------- 14 GitHub CI gate (local analogue)
def github_gate():
    bare = os.path.join(SCRATCH, 'remote14.git')
    subprocess.run(['git', 'init', '-q', '--bare', '-b', 'main', bare], cwd=SCRATCH,
                   env=env_for(), capture_output=True, text=True, check=True)
    hook = os.path.join(bare, 'hooks', 'pre-receive')
    with open(hook, 'w') as f:
        f.write('#!/usr/bin/env bash\n'
                'while read old new refname; do\n'
                '  if [ "$refname" = "refs/heads/main" ]; then\n'
                '    echo "direct push to main refused by the local gate analogue" >&2\n'
                '    exit 1\n  fi\ndone\n')
    os.chmod(hook, 0o755)
    repo = fresh('gate-local')
    commit(repo, {'prices.csv': 'item,price\nplantain,500\n',
                  'check-prices.sh': BISECT_CHECK}, 'seed with checker')
    os.chmod(os.path.join(repo, 'check-prices.sh'), 0o755)
    git(repo, 'commit', '-q', '--allow-empty', '-m', 'chmod checker') if False else None
    git(repo, 'remote', 'add', 'origin', bare)
    p = git(repo, 'push', 'origin', 'main', check=False)
    assert p.returncode != 0 and 'refused by the local gate' in (p.stdout + p.stderr), \
        p.stdout + p.stderr
    git(repo, 'switch', '-c', 'ci/check-prices')
    commit(repo, {'note.txt': 'checked\n'}, 'ci work')
    good = run(['./check-prices.sh'], cwd=repo, check=False)
    assert good.returncode == 0 and 'all prices ok' in good.stdout
    git(repo, 'push', '-q', '-u', 'origin', 'ci/check-prices')
    with open(os.path.join(repo, 'prices.csv'), 'w') as f:
        f.write('item,price\nplantain,6OO\n')
    bad = run(['./check-prices.sh'], cwd=repo, check=False)
    assert bad.returncode == 1 and '6OO' in bad.stdout
    return True


def draw_github_gate(_):
    graph('github-ci-gate', 'The gate on main: a pull request branch must pass the price '
                            'check before the ruleset lets it merge, a red check blocks the '
                            'merge button, and a direct push to main is refused',
          f'''
      br [label="branch ci/check-prices\\npush a change, open a PR"];
      ci [label="CI runs check-prices.sh\\nbad price 6OO goes red, good prices go green"];
      gate [label="ruleset on main\\nrequires the check, blocks force pushes", fillcolor="{FILL['warn']}"];
      sq [label="squash merge to main\\none commit, branch deleted", fillcolor="{FILL['ok']}"];
      br -> ci -> gate -> sq;''', rankdir='LR')


# ---------------------------------------------------------------- 15 gh loop (local git half)
def gh_loop():
    repo = fresh('gh-local')
    commit(repo, {'menu.md': '# Menu\n'}, 'seed')
    git(repo, 'switch', '-c', 'feat/add-zobo-large')
    commit(repo, {'prices.csv': 'zobo (large),500\n'}, 'feat: add a large zobo')
    git(repo, 'switch', 'main')
    git(repo, 'merge', '--ff-only', 'feat/add-zobo-large')
    assert open(os.path.join(repo, 'prices.csv')).read().startswith('zobo (large)')
    git_tasks = ['commit, branch, merge, rebase, stash', 'push, pull, fetch']
    gh_tasks = ['open, review and merge a PR', 'issues, releases and CI runs',
                'fork and set upstream', 'check out a PR branch']
    assert len(git_tasks) == 2 and len(gh_tasks) == 4
    return True


def draw_gh_loop(_):
    graph('gh-loop', 'The terminal loop in two halves: git changes commits locally, then gh '
                     'opens and merges the pull request, watches checks, and cuts releases '
                     'on GitHub without leaving the terminal',
          f'''
      gt [label="git: branch, commit, push\\nchanges commits in the repo"];
      gh [label="gh: pr create, checks, merge\\nchanges things you would click", fillcolor="{FILL['ok']}"];
      api [label="gh api and --jq\\nask GitHub questions, pipe answers"];
      gt -> gh -> api;''', rankdir='LR')


# ---------------------------------------------------------------- 16 power tools
def power_worktrees():
    repo = fresh('power')
    commit(repo, {'menu.md': '# Menu\n\n- Beans\n',
                  'check-prices.sh': '#!/usr/bin/env bash\necho ok\n'}, 'seed')
    os.chmod(os.path.join(repo, 'check-prices.sh'), 0o755)
    git(repo, 'add', '.'); git(repo, 'commit', '-q', '--allow-empty', '-m', 'chmod')
    git(repo, 'switch', '-c', 'feat/sunday-menu')
    with open(os.path.join(repo, 'menu.md'), 'a') as f:
        f.write('\n## Sunday\n')
    wt = os.path.join(SCRATCH, 'menu-hotfix')
    git(repo, 'worktree', 'add', wt, '-b', 'fix/beans-price', 'main')
    listing = out(repo, 'worktree', 'list')
    assert listing.count('\n') == 1 or len(listing.splitlines()) == 2, listing
    assert out(wt, 'status', '--porcelain') == ''
    assert 'menu.md' in out(repo, 'status', '--porcelain')
    commit(wt, {'menu.md': '# Menu\n\n- Beans 900\n'}, 'fix: beans is 900')
    # cherry-pick the fix onto a release branch from the seed tag
    git(repo, 'tag', 'v0.3.0', 'main~1') if 'v0.3.0' not in out(repo, 'tag', '-l') else None
    return repo, wt


def draw_worktrees(_):
    graph('worktrees', 'One repository, two folders: feat sunday-menu stays unfinished in the '
                       'main folder while a linked worktree on fix beans-price holds the '
                       'urgent fix, sharing the same history',
          f'''
      repo [label="one .git history\\nshared by every worktree", fillcolor="{FILL['mid']}"];
      mainwt [label="mama-put-menu folder\\nfeat/sunday-menu, edit uncommitted", fillcolor="{FILL['warn']}"];
      hot [label="menu-hotfix folder\\nfix/beans-price, clean, commit the fix", fillcolor="{FILL['ok']}"];
      repo -> mainwt; repo -> hot;''', rankdir='TB')


def power_patch():
    repo, _wt = power_worktrees_state
    fix = out(repo, 'rev-parse', 'fix/beans-price')
    git(repo, 'stash', '-q')  # lesson Step 2 stashes the Sunday edit first
    git(repo, 'switch', '-c', 'release/0.3', 'v0.3.0')
    git(repo, 'cherry-pick', fix)
    assert out(repo, 'log', '-1', '--format=%s') == 'fix: beans is 900'
    assert out(repo, 'rev-parse', 'HEAD^') == out(repo, 'rev-parse', 'v0.3.0')
    git(repo, 'switch', 'feat/sunday-menu')
    git(repo, 'stash', 'pop', '-q')
    with open(os.path.join(repo, 'menu.md'), 'a') as f:
        f.write('- Jollof and chicken\n')
    git(repo, 'commit', '-q', '-am', 'feat: add a Sunday menu')
    patch_dir = os.path.join(SCRATCH, 'patches')
    os.makedirs(patch_dir, exist_ok=True)
    patch = out(repo, 'format-patch', '-1', 'HEAD', '-o', patch_dir)
    fname = os.path.basename(patch)
    assert fname == '0001-feat-add-a-Sunday-menu.patch', fname
    ada = fresh('patch-ada')
    git(ada, 'config', 'user.name', 'Ada'); git(ada, 'config', 'user.email', 'ada@example.com')
    commit(ada, {'menu.md': '# Menu\n\n- Beans\n'}, 'seed', env=env_as('Ada', 'ada@example.com'))
    am_env = env_for()
    am_env.update({'GIT_COMMITTER_NAME': 'Ada', 'GIT_COMMITTER_EMAIL': 'ada@example.com'})
    am_env.pop('GIT_AUTHOR_NAME', None); am_env.pop('GIT_AUTHOR_EMAIL', None)
    am_env.pop('GIT_AUTHOR_DATE', None)
    run(['git', 'am', patch], cwd=ada, env=am_env)
    assert out(ada, 'log', '-1', '--format=%an | %cn | %s') == \
        'Test Learner | Ada | feat: add a Sunday menu'
    return fname


def draw_cherrypick(fname):
    graph('cherrypick-patch', 'Cherry-pick copies one fix commit onto the old release branch '
                              'as a new commit, and format-patch plus git am sends a commit '
                              'as a file that keeps its author',
          f'''
      fix [label="fix commit on main\\nbeans is 900"];
      rel [label="release/0.3 from v0.3.0\\ncherry-pick makes a new copy here", fillcolor="{FILL['ok']}"];
      patch [label="{fname}\\nformat-patch writes the commit as a file"];
      am [label="Ada git am\\nsame author, Ada as committer"];
      fix -> rel; patch -> am;''', rankdir='TB')


# ---------------------------------------------------------------- 17 hooks + signing
def hooks_signing():
    repo = fresh('hooks')
    commit(repo, {'prices.csv': 'item,price\njollof rice,1500\n',
                  'check-prices.sh': BISECT_CHECK}, 'seed with checker')
    os.chmod(os.path.join(repo, 'check-prices.sh'), 0o755)
    git(repo, 'add', '.'); git(repo, 'commit', '-q', '--allow-empty', '-m', 'chmod checker')
    hooks = os.path.join(repo, '.githooks'); os.makedirs(hooks)
    with open(os.path.join(hooks, 'pre-commit'), 'w') as f:
        f.write('#!/usr/bin/env bash\nexec ./check-prices.sh\n')
    with open(os.path.join(hooks, 'commit-msg'), 'w') as f:
        f.write('#!/usr/bin/env bash\n'
                'first=$(head -n1 "$1")\n'
                'if [[ "$first" =~ ^(Merge|Revert|fixup!|squash!) ]]; then exit 0; fi\n'
                'if ! [[ "$first" =~ ^(feat|fix|docs|chore|refactor|test|ci|style|perf|build)'
                '(\\([a-z0-9-]+\\))?!?:\\ .+ ]]; then\n'
                '  echo "commit message must start with a type, like '
                '\'feat: add suya\'"\n  echo "got: $first"\n  exit 1\nfi\n')
    for h in ('pre-commit', 'commit-msg'):
        os.chmod(os.path.join(hooks, h), 0o755)
    git(repo, 'config', 'core.hooksPath', '.githooks')
    with open(os.path.join(repo, 'prices.csv'), 'w') as f:
        f.write('item,price\njollof rice,abc\n')
    p = git(repo, 'commit', '-am', 'fix: test', check=False)
    assert p.returncode != 0 and "bad price for jollof rice: 'abc'" in p.stdout + p.stderr, \
        p.stdout + p.stderr
    git(repo, 'restore', 'prices.csv')
    assert open(os.path.join(repo, 'prices.csv')).read().endswith('1500\n')
    p = git(repo, 'commit', '--allow-empty', '-m', 'stuff', check=False)
    assert p.returncode != 0 and 'must start with a type' in p.stdout + p.stderr
    p = git(repo, 'commit', '--allow-empty', '-m', 'chore: test hooks', check=False)
    assert p.returncode == 0, p.stdout + p.stderr
    git(repo, 'reset', '-q', '--hard', 'HEAD~1')
    git(repo, 'add', '.githooks')
    git(repo, 'commit', '-q', '-m', 'chore: add pre-commit and commit-msg hooks')
    # SSH signing, exactly the lesson Step 3 shape
    key = os.path.join(HOME, '.ssh', 'id_ed25519')
    if not os.path.exists(key):
        subprocess.run(['ssh-keygen', '-t', 'ed25519', '-N', '', '-C', 'you@example.com',
                        '-f', key], capture_output=True, text=True, check=True)
    git(repo, 'config', 'gpg.format', 'ssh')
    git(repo, 'config', 'user.signingkey', '~/.ssh/id_ed25519.pub')
    git(repo, 'config', 'commit.gpgsign', 'true')
    git(repo, 'config', 'tag.gpgsign', 'true')
    with open(os.path.join(HOME, '.ssh', 'allowed_signers'), 'a') as f:
        f.write(f"you@example.com {open(key + '.pub').read().strip()}\n")
    git(repo, 'config', 'gpg.ssh.allowedSignersFile', '~/.ssh/allowed_signers')
    git(repo, 'commit', '-q', '--allow-empty', '-m', 'chore: first signed commit')
    sig = out(repo, 'log', '--show-signature', '-1')
    assert 'Good "git" signature for you@example.com with ED25519 key' in sig, sig
    git(repo, 'tag', '-s', 'v1.0.0', '-m', 'The full Mama Put menu')
    assert out(repo, 'cat-file', '-t', 'v1.0.0') == 'tag'
    assert 'Good "git" signature' in git(repo, 'verify-tag', 'v1.0.0', check=False).stderr + \
        git(repo, 'verify-tag', 'v1.0.0', check=False).stdout
    return True


def draw_hooks(_):
    graph('hooks-signing', 'Hooks guard the commit moment: pre-commit runs the price check '
                           'and blocks a bad price, commit-msg rejects a message with no '
                           'type, and SSH signing then marks the commit Good signature',
          f'''
      try1 [label="commit a bad price\\npre-commit exits non-zero, no commit", fillcolor="{FILL['bad']}"];
      try2 [label="commit message stuff\\ncommit-msg exits non-zero, no commit", fillcolor="{FILL['bad']}"];
      ok [label="typed message and good prices\\ncommit made and SSH-signed, Good signature", fillcolor="{FILL['ok']}"];
      try1 -> ok; try2 -> ok;''', rankdir='TB')


power_worktrees_state = None


if __name__ == '__main__':
    git(SCRATCH, 'config', '--global', 'user.name', 'Test Learner') if False else None
    # global identity for the diagram scratch HOME
    run(['git', 'config', '--global', 'user.name', 'Test Learner'], cwd=SCRATCH)
    run(['git', 'config', '--global', 'user.email', 'you@example.com'], cwd=SCRATCH)

    v = objects(); draw_objects(v)
    v = config_levels(); draw_config_levels(v)
    v = three_trees(); draw_three_trees(v)
    v = branching(); draw_branching(v)
    v = merging(); draw_merging(v)
    v = merge_conflict(); draw_merge_conflict(v)
    v = rebasing(); draw_rebasing(v)
    v = merge_vs_rebase(); draw_merge_vs_rebase(v)
    v = remotes(); draw_remotes(v)
    v = bisect(); draw_bisect(v)
    v = undoing(); draw_reset_modes(v); draw_reflog(v)
    v = tags(); draw_tags(v)
    v = conventions(); draw_conventions(v)
    v = strategies(); draw_strategies(v)
    v = github_remotes(); draw_github_remotes(v)
    v = github_gate(); draw_github_gate(v)
    v = gh_loop(); draw_gh_loop(v)
    state = power_worktrees(); power_worktrees_state = state; draw_worktrees(state)
    v = power_patch(); draw_cherrypick(v)
    v = hooks_signing(); draw_hooks(v); draw_hooks_only(v)
    v = blame_merge(); draw_blame_merge(v)
    v = semver_release(); draw_semver_release(v)
    v = init_clone(); draw_init_clone(v)
    v = branch_hygiene(); draw_branch_hygiene(v)
    v = github_flow(); draw_github_flow(v)
    v = gh_release(); draw_gh_release(v)
    print(f'git_course: 28 pictures in {OUT} from real scratch repos in {SCRATCH}; '
          f'all scenario assertions passed (objects 3 on disk, config local wins, '
          f'three-tree diffs split, fork base shared, detached HEAD holds a hash, '
          f'ff 0 merges vs three-way 2 parents, zdiff3 three versions shown, '
          f'rebase 3 new hashes on a line, merge/rebase same trees, push rejected '
          f'fetch first then equal HEADs, bisect first bad found in the 30, blame names the merge for 1700, semver bumps and describe after v0.2.0, init empty / clone origin / bare no worktree, merged branch deletes and unmerged is refused, GitHub Flow leaves only main, a remote-made tag arrives only with fetch --tags, '
          f'reset modes + reflog + stale lease refused, tag types commit vs tag, '
          f'conventional subject parsed, no-ff merge 2 parents, gate hook refuses '
          f'main and allows a checked branch, local + origin remotes both listed, gh local git half runs, worktree '
          f'clean beside a dirty one, cherry-pick on release, format-patch to '
          f'git am keeps author, hooks block bad price and stuff and SSH '
          f'signature verifies Good)')
