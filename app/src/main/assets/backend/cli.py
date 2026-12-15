#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=====================================================================
  DZ MATCH GEN — NATIVE TERMINAL EDITION (Termux)
=====================================================================
  NO web view. NO dashboard. NO browser. Pure native terminal menus.

  Runs the same BR Rank Glory engine (br_engine.py) that powers the
  web system, but driven entirely from this CLI:

    [1] Start new squad   -> auto-generate guest bots for a clan
    [2] Add account       -> existing UID + password
    [3] Live status       -> per-bot matches / EXP / glory table
    [4] Pause all         -> hold every worker
    [5] Resume all
    [6] Stop all bots
    [7] Team manager      -> list / delete saved teams
    [8] Settings          -> match target (default UNLIMITED) etc.
    [0] Exit

  MATCH GEN IS UNLIMITED BY DEFAULT:
    SQUAD_MATCH_TARGET      = 0  -> keep playing forever, no auto-stop
    MAX_CONCURRENT_MATCHES  = 0  -> no concurrent-match cap at all

  Team files are saved in ./teams/group_*.json — the exact same
  format the web system uses, so teams are portable between both.

  Run:      python3 cli.py
  Selftest: python3 cli.py --selftest   (offline, no network)
=====================================================================
"""
import asyncio
import json
import os
import random
import sys
import time
from datetime import datetime

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE)

import br_engine as br  # noqa: E402  (engine module: heavy, import after path setup)


def _get_generator():
    """AccountGenerator lives inside br_engine's inline guest_generator module.

    NOTE: never `import guest_generator` (the standalone file, if present)
    BEFORE br_engine — it would shadow the inline copy that carries
    AccountGenerator.generate_batch and break squad generation.
    """
    gg = sys.modules.get("guest_generator")
    return getattr(gg, "AccountGenerator", None)

# ----------------------------- constants -----------------------------
SETTINGS_FILE = os.path.join(BASE, "cli_settings.json")
TEAMS_DIR = os.path.join(BASE, "teams")

REGIONS = ["BD", "IND", "ID", "VN", "TH", "PK", "ME", "TW", "RU", "SAC", "BR", "NA", "SG", "US"]

DEFAULT_SETTINGS = {
    "match_target": 0,           # 0 = UNLIMITED (keep playing forever)
    "default_region": "BD",
    "default_count": 4,
    "auto_load_teams": True,
}


class C:
    """ANSI colors — Termux renders these natively."""
    RST = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    RED = "\033[31m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    CYAN = "\033[36m"
    MAGENTA = "\033[35m"
    WHITE = "\033[37m"


def _stamp():
    return datetime.now().strftime("%H:%M:%S")


# ----------------------------- settings ------------------------------
def load_settings():
    s = dict(DEFAULT_SETTINGS)
    try:
        with open(SETTINGS_FILE, "r", encoding="utf-8") as f:
            s.update(json.load(f))
    except Exception:
        pass
    return s


def save_settings(s):
    try:
        with open(SETTINGS_FILE, "w", encoding="utf-8") as f:
            json.dump(s, f, indent=2)
    except Exception:
        pass


# ------------------------------ state --------------------------------
class CLIState:
    """Terminal replacement for the web app's BotState.

    Implements the exact bot_state interface br_engine calls:
      accounts, account_credentials, account_workers, refresh_callbacks,
      register_account, update_status, update_exp, increment_match,
      increment_match_started, is_paused, toggle_pause, log,
      register_writer, unregister_writer, close_writers_for_account
    """

    def __init__(self):
        self.accounts = {}
        self.account_credentials = {}
        self.account_workers = {}
        self.refresh_callbacks = {}
        self.auth_to_game_id = {}
        self.game_to_auth_id = {}
        self.writers = {}
        self.logs = []
        self.worker_meta = {}          # login uid -> {group_id, clan_id}
        self.paused = set()
        self.total_matches = 0
        self.matches_started = 0
        self.total_exp_gained = 0
        self.start_time = time.time()

    # ---- logs ----
    def log(self, msg, level="info"):
        try:
            msg = str(msg)
            self.logs.append({"t": time.time(), "time": _stamp(), "message": msg, "level": level})
            if len(self.logs) > 800:
                self.logs = self.logs[-800:]
            lvl = (level or "info").lower()
            color = (C.CYAN if lvl == "info" else
                     C.GREEN if lvl in ("success", "ok") else
                     C.RED if lvl in ("error",) else C.YELLOW)
            print(f"{C.DIM}[{_stamp()}]{C.RST} {color}{msg}{C.RST}", flush=True)
        except Exception:
            pass

    # ---- uid mapping (auth uid <-> game id) ----
    def _resolve_uid(self, uid):
        s = str(uid)
        if s in self.accounts:
            return s
        m = self.auth_to_game_id.get(s)
        if m and m in self.accounts:
            return m
        m2 = self.game_to_auth_id.get(s)
        if m2 and m2 in self.accounts:
            return m2
        return m or s

    def get_account(self, uid):
        if not uid:
            return {}
        return self.accounts.get(self._resolve_uid(uid), {})

    # ---- registration / updates ----
    def register_account(self, uid, nickname, region="BD", level=1, exp=0,
                         likes=0, token=None, auth_uid=None, group_id=None, clan_id=None):
        uid = str(uid)
        auth_s = str(auth_uid) if auth_uid else None
        existing = dict(self.accounts.get(uid, {}))
        if auth_s and auth_s != uid and auth_s in self.accounts:
            old_rec = self.accounts.pop(auth_s)
            for k, v in old_rec.items():
                existing.setdefault(k, v)
        if auth_s:
            self.auth_to_game_id[auth_s] = uid
            self.game_to_auth_id[uid] = auth_s
            if auth_s in self.paused:
                self.paused.add(uid)
        prev = existing.get("status")
        cur = prev if prev in ("PAUSED", "IN_MATCH", "SEARCHING", "IN_TEAM", "CONNECTING") else "ONLINE"
        self.accounts[uid] = {
            "uid": uid,
            "account_id": uid,
            "nickname": nickname,
            "region": region,
            "level": level,
            "exp": exp,
            "likes": likes,
            "token": token or existing.get("token"),
            "auth_uid": auth_s or existing.get("auth_uid"),
            "group_id": group_id or existing.get("group_id"),
            "clan_id": clan_id or existing.get("clan_id"),
            "status": cur,
            "current_exp": exp,
            "initial_exp": existing.get("initial_exp", exp),
            "gained_exp": existing.get("gained_exp", 0),
            "matches": existing.get("matches", 0),
            "matches_played": existing.get("matches", 0),
            "active_matches": existing.get("active_matches", 0),
            "last_match_time": existing.get("last_match_time", "Ready"),
            "is_paused": (cur == "PAUSED"),
            "updated_at": time.time(),
        }

    def update_status(self, uid, status, matches=0):
        key = self._resolve_uid(uid)
        if key in self.accounts:
            self.accounts[key]["status"] = str(status)
            try:
                self.accounts[key]["active_matches"] = int(matches or 0)
            except Exception:
                pass
            self.accounts[key]["is_paused"] = (str(status) == "PAUSED")
            self.accounts[key]["updated_at"] = time.time()

    def update_exp(self, uid, exp, level=None):
        key = self._resolve_uid(uid)
        if key in self.accounts:
            a = self.accounts[key]
            old = a.get("current_exp", 0)
            try:
                if exp > old:
                    diff = exp - old
                    a["gained_exp"] = a.get("gained_exp", 0) + diff
                    self.total_exp_gained += diff
                a["current_exp"] = exp
                a["exp"] = exp
            except Exception:
                pass
            if level:
                a["level"] = level
            a["updated_at"] = time.time()

    def increment_match(self, uid):
        self.total_matches += 1
        key = self._resolve_uid(uid)
        if key in self.accounts:
            m = self.accounts[key].get("matches", 0) + 1
            self.accounts[key]["matches"] = m
            self.accounts[key]["matches_played"] = m
            self.accounts[key]["last_match_time"] = datetime.now().strftime("%H:%M:%S")
            self.accounts[key]["updated_at"] = time.time()

    def increment_match_started(self):
        self.matches_started += 1

    # ---- pause ----
    def is_paused(self, uid):
        s = str(uid)
        key = self._resolve_uid(s)
        alt = self.game_to_auth_id.get(key)
        return (s in self.paused) or (key in self.paused) or (bool(alt) and alt in self.paused)

    def toggle_pause(self, uid, state=None):
        s = str(uid)
        key = self._resolve_uid(s)
        alt = self.game_to_auth_id.get(key)
        if state is None:
            state = not self.is_paused(s)
        targets = {x for x in (s, key, alt) if x}
        if state:
            self.paused.update(targets)
            self.update_status(key, "PAUSED")
        else:
            self.paused.difference_update(targets)
            self.update_status(key, "ONLINE")
        return state

    # ---- writers (defensive stubs, engine never relies on them) ----
    def register_writer(self, uid, w):
        self.writers.setdefault(str(uid), []).append(w)

    def unregister_writer(self, uid, w):
        try:
            self.writers.get(str(uid), []).remove(w)
        except Exception:
            pass

    def close_writers_for_account(self, uid):
        for w in list(self.writers.get(str(uid), [])):
            try:
                w.close()
            except Exception:
                pass
        self.writers[str(uid)] = []


# --------------------------- team storage ----------------------------
def save_team_file(clan_id, region, accounts, group_id=None, owner_username="terminal"):
    if group_id:
        gid = group_id
    else:
        gid = f"{clan_id}_{int(time.time() * 1000)}_{random.randint(1000, 9999)}"
    os.makedirs(TEAMS_DIR, exist_ok=True)
    path = os.path.join(TEAMS_DIR, f"group_{gid}.json")
    data = {
        "clan_id": str(clan_id),
        "region": str(region).upper(),
        "group_id": str(gid),
        "created_at": time.time(),
        "accounts": accounts,
        "owner_username": str(owner_username or ""),
    }
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
    return str(gid)


def load_all_team_files():
    teams = []
    if not os.path.isdir(TEAMS_DIR):
        return teams
    for fname in sorted(os.listdir(TEAMS_DIR)):
        if fname.startswith("group_") and fname.endswith(".json"):
            try:
                with open(os.path.join(TEAMS_DIR, fname), "r", encoding="utf-8") as fp:
                    d = json.load(fp)
                accs = d.get("accounts", [])
                if accs:
                    d["file_key"] = fname[6:-5]
                    if not d.get("group_id") or d.get("group_id") == d.get("clan_id"):
                        d["group_id"] = d["file_key"]
                    teams.append(d)
            except Exception:
                continue
    return teams


def delete_team_file(gid):
    path = os.path.join(TEAMS_DIR, f"group_{gid}.json")
    if os.path.exists(path):
        os.remove(path)
        return True
    return False


# --------------------------- launcher core ---------------------------
async def _launch_worker(state, uid, password, region, clan_id, gid):
    """Launch one br_engine guest loop task and track it."""
    uid_s = str(uid)
    state.worker_meta[uid_s] = {"group_id": str(gid), "clan_id": str(clan_id), "region": str(region)}
    task = asyncio.create_task(br.account_loop_guest(
        uid_s, str(password),
        region_override=str(region),
        clan_override=str(clan_id) if str(clan_id) not in ("", "0") else None,
        group_id=str(gid),
    ))
    state.account_workers[uid_s] = task
    return task


async def start_new_squad(state, settings):
    print(f"\n{C.BOLD}{C.CYAN}--- START NEW SQUAD (auto guest generation) ---{C.RST}")
    print(f"{C.DIM}Region options: {' '.join(REGIONS)}{C.RST}")
    raw = (await ainput(f"Clan / Guild ID [{C.BOLD}required{C.RST}]: ")).strip()
    if not raw:
        print(f"{C.RED}[!] Clan ID required — cancelled.{C.RST}")
        return
    clan_id = raw

    region = (await ainput(f"Region [{settings.get('default_region', 'BD')}]: ")).strip().upper()
    if not region:
        region = settings.get("default_region", "BD")
    if region not in REGIONS:
        print(f"{C.YELLOW}[!] Unknown region '{region}', falling back to BD{C.RST}")
        region = "BD"

    raw_n = (await ainput(f"Bot count [{settings.get('default_count', 4)}]: ")).strip()
    try:
        count = int(raw_n) if raw_n else int(settings.get("default_count", 4))
    except ValueError:
        count = 4
    count = max(1, min(count, 12))

    tgt = br.SQUAD_MATCH_TARGET
    tgt_txt = "UNLIMITED (keep playing forever)" if int(tgt or 0) == 0 else f"{tgt} matches then auto-stop"
    print(f"\n{C.MAGENTA}>>> Generating {count} guest bots | Region: {region} | Clan: {clan_id}{C.RST}")
    print(f"{C.MAGENTA}>>> Match target: {tgt_txt}{C.RST}\n")

    def _prog(msg):
        state.log(f"[GENERATOR] {msg}", "info")

    loop = asyncio.get_running_loop()
    gen_cls = _get_generator()
    if gen_cls is None:
        print(f"{C.RED}[!] AccountGenerator not available in engine — package broken.{C.RST}")
        return
    gen_cls.PROGRESS_HOOK = _prog  # pacing / quota messages also visible live
    try:
        accounts = await loop.run_in_executor(
            None,
            lambda: gen_cls.generate_batch(
                count=count, region=region, prefix="DZ",
                active_mode=True, callback=_prog,
            ),
        )
    except Exception as e:
        print(f"{C.RED}[!] Account generation failed: {e}{C.RST}")
        return
    finally:
        gen_cls.PROGRESS_HOOK = None

    if not accounts:
        print(f"{C.RED}[!] No accounts generated — try again.{C.RST}")
        return

    team_accounts = [{
        "uid": str(a["uid"]),
        "password": str(a["password"]),
        "account_id": str(a.get("account_id", "")),
        "nickname": str(a.get("name", "")),
        "jwt_token": str(a.get("jwt_token") or a.get("token") or ""),
        "server_url": str(a.get("server_url") or ""),
        "functional_addrs": str(a.get("functional_addrs") or ""),
        "informational_addrs": str(a.get("informational_addrs") or ""),
        "server_time": int(a.get("server_time") or time.time()),
        "aes_ak": a.get("aes_ak", ""),
        "iv_i": a.get("iv_i", ""),
    } for a in accounts]

    gid = save_team_file(clan_id, region, team_accounts)
    state.log(f"[TEAM SAVED] Group {gid} | {len(accounts)} bots | clan {clan_id} ({region})", "success")

    print(f"\n{C.BOLD}Launching {len(accounts)} bot workers into lobby...{C.RST}")
    for i, a in enumerate(accounts):
        uid_s = str(a["uid"])
        state.register_account(
            uid=str(a.get("account_id") or uid_s),
            nickname=str(a.get("name") or a.get("nickname") or br._REX_nick(uid_s)),
            region=region,
            level=int(a.get("level", 2) or 2),
            exp=int(a.get("exp", 48) or 48),
            likes=0,
            token=a.get("jwt_token") or a.get("token"),
            auth_uid=uid_s,
            group_id=gid,
            clan_id=str(clan_id),
        )
        state.update_status(str(a.get("account_id") or uid_s), "CONNECTING", 0)
        await _launch_worker(state, uid_s, a["password"], region, clan_id, gid)
        print(f"  {C.GREEN}[OK]{C.RST} worker {i + 1}/{len(accounts)} active (UID: {uid_s})")
        await asyncio.sleep(0.2)

    print(f"\n{C.GREEN}{C.BOLD}[DONE] All {len(accounts)} bots active & matchmaking.{C.RST}")
    print(f"{C.DIM}Matches: UNLIMITED — bots keep playing until you stop them (menu 6).{C.RST}")


async def add_existing_account(state, settings):
    print(f"\n{C.BOLD}{C.CYAN}--- ADD EXISTING ACCOUNT ---{C.RST}")
    uid = (await ainput("Account UID: ")).strip()
    pwd = (await ainput("Password: ")).strip()
    if not uid or not pwd:
        print(f"{C.RED}[!] UID and password required — cancelled.{C.RST}")
        return
    region = (await ainput(f"Region [{settings.get('default_region', 'BD')}]: ")).strip().upper() or \
        settings.get("default_region", "BD")
    if region not in REGIONS:
        region = "BD"
    clan = (await ainput("Clan / Guild ID [Enter = none]: ")).strip() or "0"

    gid = save_team_file(clan, region, [{"uid": uid, "password": pwd}])
    state.register_account(
        uid=uid, nickname=br._REX_nick(uid), region=region,
        auth_uid=uid, group_id=gid, clan_id=clan,
    )
    state.update_status(uid, "CONNECTING", 0)
    await _launch_worker(state, uid, pwd, region, clan, gid)
    print(f"{C.GREEN}[OK] Worker launched for {uid} (group {gid}, region {region}).{C.RST}")


# ---------------------------- status view ----------------------------
STATUS_COLORS = {
    "ONLINE": C.GREEN, "IN_MATCH": C.GREEN, "SEARCHING": C.CYAN,
    "IN_TEAM": C.CYAN, "JOINING": C.CYAN, "CONNECTING": C.YELLOW,
    "PAUSED": C.MAGENTA, "TARGET_DONE": C.YELLOW, "ERROR": C.RED,
    "OFFLINE": C.WHITE, "BANNED": C.RED,
}


def print_status(state):
    now = time.time()
    uptime = int(now - state.start_time)
    hh, mm, ss = uptime // 3600, (uptime % 3600) // 60, uptime % 60
    live = sum(1 for a in state.accounts.values()
               if not a.get("is_paused") and any(
                   k in str(a.get("status", "")).upper()
                   for k in ("ONLINE", "IN_MATCH", "SEARCHING", "IN_TEAM", "JOINING", "CONNECTING")))
    active = sum(int(a.get("active_matches", 0) or 0) for a in state.accounts.values())

    print(f"\n{C.BOLD}{C.CYAN}================ LIVE STATUS ================{C.RST}")
    print(f" Uptime {hh:02d}:{mm:02d}:{ss:02d} | Bots: {len(state.accounts)} "
          f"(live {live}) | Live matches: {active}")
    print(f" Matches started: {C.BOLD}{state.matches_started}{C.RST} | "
          f"Matches played: {C.BOLD}{state.total_matches}{C.RST} | "
          f"EXP gained: {C.BOLD}{state.total_exp_gained}{C.RST}")
    tgt = br.SQUAD_MATCH_TARGET
    print(f" Match target: {C.BOLD}{'UNLIMITED (0)' if int(tgt or 0) == 0 else tgt}{C.RST} | "
          f"Concurrent cap: {C.BOLD}{'NONE (0)' if int(br.MAX_CONCURRENT_MATCHES or 0) == 0 else br.MAX_CONCURRENT_MATCHES}{C.RST}")
    print("-" * 64)
    if not state.accounts:
        print(f" {C.DIM}(no bots yet — use menu 1 or 2){C.RST}")
    else:
        hdr = f" {'UID':<14} {'NICK':<12} {'REG':<4} {'STATUS':<12} {'ACT':>4} {'PLAY':>5} {'EXP+':>6}"
        print(f"{C.BOLD}{hdr}{C.RST}")
        print("-" * 64)
        for a in sorted(state.accounts.values(), key=lambda x: str(x.get("uid"))):
            st = str(a.get("status", "OFFLINE")).upper()
            col = STATUS_COLORS.get(st, C.WHITE)
            paused = " (P)" if a.get("is_paused") else ""
            print(f" {str(a.get('auth_uid') or a.get('uid')):<14} "
                  f"{str(a.get('nickname') or '')[:12]:<12} "
                  f"{str(a.get('region') or ''):<4} "
                  f"{col}{st[:12]:<12}{C.RST}{paused:<3} "
                  f"{int(a.get('active_matches', 0) or 0):>4} "
                  f"{int(a.get('matches_played', 0) or 0):>5} "
                  f"{int(a.get('gained_exp', 0) or 0):>6}")
    print("=" * 64)


# ---------------------------- team manager ---------------------------
async def team_manager(state):
    teams = load_all_team_files()
    print(f"\n{C.BOLD}{C.CYAN}--- TEAM MANAGER ---{C.RST}")
    if not teams:
        print(f" {C.DIM}(no saved teams){C.RST}")
        return
    for i, t in enumerate(teams, 1):
        created = t.get("created_at", 0)
        cs = datetime.fromtimestamp(created).strftime("%Y-%m-%d %H:%M") if created else "?"
        print(f" [{i}] group {t.get('group_id')} | clan {t.get('clan_id')} | "
              f"{t.get('region')} | {len(t.get('accounts', []))} bots | saved {cs}")
    raw = (await ainput("Delete which team? (number, Enter = cancel): ")).strip()
    if not raw:
        return
    try:
        idx = int(raw) - 1
        t = teams[idx]
    except (ValueError, IndexError):
        print(f"{C.RED}[!] Invalid choice.{C.RST}")
        return
    gid = str(t.get("group_id") or t.get("file_key"))
    stopped = 0
    for login_uid, meta in list(state.worker_meta.items()):
        if str(meta.get("group_id")) == gid:
            task = state.account_workers.get(login_uid)
            if task:
                task.cancel()
                state.account_workers.pop(login_uid, None)
                stopped += 1
    delete_team_file(gid)
    print(f"{C.GREEN}[OK] Team {gid} deleted, {stopped} worker(s) stopped.{C.RST}")


# ------------------------------ settings -----------------------------
async def settings_menu(state, settings):
    while True:
        tgt = int(settings.get("match_target", 0) or 0)
        print(f"\n{C.BOLD}{C.CYAN}--- SETTINGS ---{C.RST}")
        print(f" [1] Match target       : {C.BOLD}{'UNLIMITED — keep playing forever' if tgt == 0 else tgt}{C.RST}")
        print(f" [2] Default region     : {settings.get('default_region', 'BD')}")
        print(f" [3] Default bot count  : {settings.get('default_count', 4)}")
        print(f" [4] Auto-load teams on start: {settings.get('auto_load_teams', True)}")
        print(f" [0] Back")
        ch = (await ainput("choice > ")).strip()
        if ch == "0":
            return
        if ch == "1":
            raw = (await ainput("New match target (0 = UNLIMITED): ")).strip()
            try:
                v = max(0, int(raw))
            except ValueError:
                print(f"{C.RED}[!] Not a number.{C.RST}")
                continue
            settings["match_target"] = v
            br.SQUAD_MATCH_TARGET = v
            save_settings(settings)
            print(f"{C.GREEN}[OK] Match target = {'UNLIMITED' if v == 0 else v} (applies to newly started squads).{C.RST}")
        elif ch == "2":
            raw = (await ainput(f"Region ({' '.join(REGIONS)}): ")).strip().upper()
            if raw in REGIONS:
                settings["default_region"] = raw
                save_settings(settings)
                print(f"{C.GREEN}[OK] Default region = {raw}{C.RST}")
            else:
                print(f"{C.RED}[!] Unknown region.{C.RST}")
        elif ch == "3":
            raw = (await ainput("Default bot count (1-12): ")).strip()
            try:
                settings["default_count"] = max(1, min(12, int(raw)))
                save_settings(settings)
                print(f"{C.GREEN}[OK] Default count = {settings['default_count']}{C.RST}")
            except ValueError:
                print(f"{C.RED}[!] Not a number.{C.RST}")
        elif ch == "4":
            settings["auto_load_teams"] = not settings.get("auto_load_teams", True)
            save_settings(settings)
            print(f"{C.GREEN}[OK] Auto-load = {settings['auto_load_teams']}{C.RST}")


# --------------------------- worker control --------------------------
async def stop_all_bots(state):
    n = len(state.account_workers)
    for t in list(state.account_workers.values()):
        t.cancel()
    state.account_workers.clear()
    state.worker_meta.clear()
    if n:
        print(f"{C.YELLOW}[OK] Sent stop to {n} worker(s). Waiting...{C.RST}")
        await asyncio.sleep(1.0)
        print(f"{C.GREEN}[OK] All bots stopped. Saved teams remain in ./teams (use menu 7 to delete).{C.RST}")
    else:
        print(f"{C.DIM}(no running bots){C.RST}")


async def pause_all(state, pause: bool):
    if not state.accounts:
        print(f"{C.DIM}(no bots){C.RST}")
        return
    for uid in list(state.accounts.keys()):
        state.toggle_pause(uid, state=pause)
    word = "PAUSED" if pause else "RESUMED"
    print(f"{C.GREEN}[OK] All bots {word}.{C.RST}")


async def autoload_teams(state):
    teams = load_all_team_files()
    if not teams:
        return
    total = 0
    print(f"{C.CYAN}[AUTOLOAD] Found {len(teams)} saved team(s)...{C.RST}")
    for t in teams:
        gid = str(t.get("group_id") or t.get("file_key"))
        clan = str(t.get("clan_id") or "0")
        region = str(t.get("region") or "BD").upper()
        for a in t.get("accounts", []):
            uid_s = str(a.get("uid", ""))
            pwd = str(a.get("password", ""))
            if not uid_s or not pwd:
                continue
            state.register_account(
                uid=str(a.get("account_id") or uid_s),
                nickname=str(a.get("nickname") or br._REX_nick(uid_s)),
                region=region,
                level=int(a.get("level", 2) or 2),
                exp=int(a.get("exp", 48) or 48),
                likes=0,
                token=a.get("jwt_token") or a.get("token"),
                auth_uid=uid_s,
                group_id=gid,
                clan_id=clan,
            )
            state.update_status(str(a.get("account_id") or uid_s), "CONNECTING", 0)
            await _launch_worker(state, uid_s, pwd, region, clan, gid)
            total += 1
            await asyncio.sleep(0.1)
    if total:
        print(f"{C.GREEN}[AUTOLOAD] {total} bot worker(s) launched from saved teams.{C.RST}")


# ------------------------------- UI ----------------------------------
BANNER = fr"""{C.CYAN}{C.BOLD}
  ____  _____ ____    __  __              _____                       _   _
 |  _ \| ____|  _ \  |  \/  | __ _ _ __  | ____|_  ___ __   ___  _ __| |_| |
 | | | |  _| | |_) | | |\/| |/ _` | '__| |  _| \ \/ / '_ \ / _ \| '__| __| |
 | |_| | |___|  _ <  | |  | | (_| | |    | |___ >  <| |_) | (_) | |  | |_|_|
 |____/|_____|_| \_\ |_|  |_|\__,_|_|    |_____/_/\_\ .__/ \___/|_|   \__(_|
                                      (Termux Native Terminal){C.RST}{C.DIM}
   NO web view - NO dashboard - pure CLI.  Match gen: UNLIMITED.{C.RST}
"""


def print_menu():
    print(f"\n{C.BOLD}{C.WHITE}+================= MAIN MENU =================+{C.RST}")
    print(f"  {C.BOLD}[1]{C.RST} Start new squad   (generate guest bots)")
    print(f"  {C.BOLD}[2]{C.RST} Add account       (existing UID+password)")
    print(f"  {C.BOLD}[3]{C.RST} Live status")
    print(f"  {C.BOLD}[4]{C.RST} Pause all bots")
    print(f"  {C.BOLD}[5]{C.RST} Resume all bots")
    print(f"  {C.BOLD}[6]{C.RST} Stop all bots")
    print(f"  {C.BOLD}[7]{C.RST} Team manager      (saved teams)")
    print(f"  {C.BOLD}[8]{C.RST} Settings          (match target: "
          f"{C.GREEN}{'UNLIMITED' if int(br.SQUAD_MATCH_TARGET or 0) == 0 else br.SQUAD_MATCH_TARGET}{C.RST})")
    print(f"  {C.BOLD}[0]{C.RST} Exit")
    print(f"{C.BOLD}{C.WHITE}+=============================================+{C.RST}")


android_input_provider = None


def set_android_input_provider(provider):
    global android_input_provider
    android_input_provider = provider


async def ainput(prompt=""):
    if android_input_provider is not None:
        return await android_input_provider(prompt)
    loop = asyncio.get_running_loop()
    return await loop.run_in_executor(None, input, prompt)


# ---------------------------- selftest -------------------------------
def run_selftest():
    """Offline verification: engine config + state interface. No network."""
    ok = True

    def check(name, cond):
        nonlocal ok
        print(f"  [{'PASS' if cond else 'FAIL'}] {name}")
        ok = ok and cond

    print("A9X/DZ Match Gen — self test (offline)")
    check("br_engine imported", br is not None)
    check("SQUAD_MATCH_TARGET == 0 (UNLIMITED)", br.SQUAD_MATCH_TARGET is not None
          and int(br.SQUAD_MATCH_TARGET) == 0)
    check("MAX_CONCURRENT_MATCHES == 0 (no cap)", br.MAX_CONCURRENT_MATCHES is not None
          and int(br.MAX_CONCURRENT_MATCHES) == 0)
    check("account_loop_guest available", callable(getattr(br, "account_loop_guest", None)))
    check("AccountGenerator.generate_batch available (inline guest_generator)",
          _get_generator() is not None
          and callable(getattr(_get_generator(), "generate_batch", None)))
    check("set_bot_state available", callable(getattr(br, "set_bot_state", None)))

    st = CLIState()
    br.set_bot_state(st)
    st.register_account(uid="111", nickname="DZ1111", auth_uid="A111", region="BD")
    st.update_status("111", "IN_MATCH", 2)
    st.increment_match("111")
    st.update_exp("111", 150, 3)
    st.toggle_pause("111", True)
    check("state.register/update/increment/exp", st.accounts["111"]["matches"] == 1
          and st.accounts["111"]["status"] == "PAUSED" and st.accounts["111"]["gained_exp"] == 150)
    check("state.is_paused via auth uid", st.is_paused("A111"))
    st.toggle_pause("A111", False)
    check("state.resume via auth uid", not st.is_paused("A111"))

    os.makedirs(TEAMS_DIR, exist_ok=True)
    check("teams dir created", os.path.isdir(TEAMS_DIR))
    gid = save_team_file("999", "BD", [{"uid": "t1", "password": "p"}])
    files = load_all_team_files()
    check("team save/load round-trip", any(t.get("group_id") == gid for t in files))
    delete_team_file(gid)
    check("team delete", not any(t.get("group_id") == gid for t in load_all_team_files()))

    check("no aiohttp web server in cli (start_web_dashboard stubbed)",
          not callable(getattr(br, "serve_index", None)))
    print(f"\n  RESULT: {'ALL PASS' if ok else 'FAILED'}")
    return 0 if ok else 1


# ------------------------------- main --------------------------------
async def menu_loop(state, settings):
    while True:
        print_menu()
        try:
            ch = (await ainput("choice > ")).strip()
        except (EOFError, KeyboardInterrupt):
            ch = "0"
        if ch == "0":
            return
        elif ch == "1":
            await start_new_squad(state, settings)
        elif ch == "2":
            await add_existing_account(state, settings)
        elif ch == "3":
            print_status(state)
        elif ch == "4":
            await pause_all(state, pause=True)
        elif ch == "5":
            await pause_all(state, pause=False)
        elif ch == "6":
            await stop_all_bots(state)
        elif ch == "7":
            await team_manager(state)
        elif ch == "8":
            await settings_menu(state, settings)
        elif ch == "":
            print_status(state)
        else:
            print(f"{C.RED}[!] Unknown option: {ch}{C.RST}")


async def main():
    settings = load_settings()

    # apply settings to the engine BEFORE any team starts
    tgt = int(settings.get("match_target", 0) or 0)
    br.SQUAD_MATCH_TARGET = tgt          # 0 = unlimited
    br.MAX_CONCURRENT_MATCHES = 0        # unlimited concurrent matches

    state = CLIState()
    br.set_bot_state(state)

    os.makedirs(TEAMS_DIR, exist_ok=True)

    print(BANNER)
    state.log("DZ Match Gen — Native Terminal Edition ready (no web view).", "success")
    tgt_txt = "UNLIMITED (0) — keep playing forever" if tgt == 0 else f"{tgt} matches per squad"
    state.log(f"Match target: {tgt_txt} | Concurrent cap: NONE", "info")

    if settings.get("auto_load_teams", True):
        await autoload_teams(state)

    try:
        await menu_loop(state, settings)
    finally:
        # graceful shutdown of every worker
        for t in list(state.account_workers.values()):
            t.cancel()
        if state.account_workers:
            await asyncio.gather(*state.account_workers.values(), return_exceptions=True)
        print(f"{C.YELLOW}[BYE] Bots stopped. Teams saved in ./teams for next run.{C.RST}")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(run_selftest())
    if "--target" in sys.argv:
        i = sys.argv.index("--target")
        try:
            _t = max(0, int(sys.argv[i + 1]))
            _s = load_settings()
            _s["match_target"] = _t
            save_settings(_s)
            print(f"[OK] match target = {'UNLIMITED' if _t == 0 else _t}")
        except (IndexError, ValueError):
            print("[!] usage: python3 cli.py --target 0")
        sys.exit(0)
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print(f"\n{C.YELLOW}[BYE] stopped.{C.RST}")
