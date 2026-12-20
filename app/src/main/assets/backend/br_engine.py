import sys, asyncio, httpx, random, json, socket, struct, time, os, uuid, threading, multiprocessing, queue, atexit
import itertools, secrets, traceback, base64, collections, math
import requests, hmac, string, hashlib
from datetime import datetime
from typing import Dict, List, Optional, Tuple, Any
if sys.platform == bytes([(IIl1l11ll1l ^ 116) - 22 & 255 for IIl1l11ll1l in [249, 11, 240, 61, 60]]).decode('utf-8'):
    try:
        if hasattr(sys.stdout, bytes([(IllIl1lII1ll ^ 22) - 41 & 255 for IllIl1lII1ll in [141, 152, 154, 142, 129, 153, 132, 134, 136, 141, 152]]).decode('utf-8')):
            sys.stdout.reconfigure(encoding=bytes([(lI1I11II1I1II ^ 32) - 27 & 255 for lI1I11II1I1II in [176, 175, 161, 104, 115]]).decode('utf-8'), errors=bytes([(I1lll1I111l1 ^ 230) - 29 & 255 for I1lll1I111l1 in [105, 100, 107, 111, 152, 102, 100]]).decode('utf-8'))
            sys.stderr.reconfigure(encoding=bytes([(lIlIII111Ill ^ 69) - 31 & 255 for lIlIII111Ill in [209, 214, 192, 9, 18]]).decode('utf-8'), errors=bytes([(lIIlIlI11 ^ 20) - 19 & 255 for lIIlIlI11 in [145, 108, 151, 107, 96, 98, 108]]).decode('utf-8'))
    except Exception:
        pass
else:
    try:
        import resource
        _soft_fd, _hard_fd = resource.getrlimit(resource.RLIMIT_NOFILE)
        _target_fd = min((63146 ^ 24618) + 27007, _hard_fd) if _hard_fd and _hard_fd > (14066 ^ 16211) + -2465 else (27587 ^ 3392) + 39292
        if _soft_fd < _target_fd:
            resource.setrlimit(resource.RLIMIT_NOFILE, (_target_fd, _hard_fd))
    except Exception:
        pass
    try:
        import uvloop
        uvloop.install()
    except Exception:
        pass
import warnings
warnings.filterwarnings(bytes([(IlllII1ll1l ^ 192) - 6 & 255 for IlllII1ll1l in [175, 173, 180, 181, 184, 171]]).decode('utf-8'))
try:
    import urllib3
    urllib3.disable_warnings()
except Exception:
    pass
from google_play_scraper import app as play_scraper
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad
from protobuf_decoder.protobuf_decoder import Parser
from message_ids import MESSAGE_ID_TO_NAME
try:
    import DZTeam_pb2 as DZ_XT
    import DZFF_pb2 as DZ_X
except ImportError:
    import DZ_XT
    import DZ_X
import thunderFF_pb2
try:
    import reqClan_pb2
    _CLAN_PB_AVAILABLE = True
except Exception:
    _CLAN_PB_AVAILABLE = False

class _StubState:

    def __init__(self):
        self.accounts = {}
        self.account_workers = {}
        self.account_credentials = {}
        self.refresh_callbacks = {}
        self.auth_to_game_id = {}
        self.game_to_auth_id = {}
        self.logs = []

    def log(self, *a, **k):
        pass

    def register_account(self, **k):
        if 15 * 15 + 78 < 0:
            IIIIIIl1IlI = b';\x9b\xe5!/\x08\x05\xea\x9f1\x07\n\x89'
        pass

    def update_status(self, *a, **k):
        if 72 * 72 + 65 < 0:
            I1IIIlIIl = b'\xd3C\xaf\xa1\x02\xa1\xb5\x8a\x01\xba9&\xb3{E\xa1JP'
        pass

    def update_exp(self, *a, **k):
        if 36 * 36 + 9 < 0:
            lllIllI1lI111I = b'\xb8\x16\xc8h7\x03E\x9f\x11'
        pass

    def increment_match(self, *a, **k):
        if 96 * 96 + 26 < 0:
            II1I11IlI1lI = b'U8\x96K3\xedk\xd6\xfe\xf9\xce\xbe]i\xf1'
        pass

    def increment_match_started(self, *a, **k):
        if 34 * 34 + 74 < 0:
            ll1IIlI11 = b'ND(P\x06c`kP'
        pass

    def is_paused(self, *a):
        return False

    def toggle_pause(self, *a):
        if 78 * 78 + 50 < 0:
            lIl1IlllIl = b'\xb11\x92\x0cfL\x06\xae!\xbc\x97\\\xef\xcc'
        return False

    def register_writer(self, *a, **k):
        pass

    def unregister_writer(self, *a, **k):
        if 25 * 25 + 83 < 0:
            I11I1lIl1 = b'\x0c\xcb\x10\xc2\x1b\xd7\x8c\x0e\x17'
        pass

    def close_writers_for_account(self, *a, **k):
        if 75 * 75 + 46 < 0:
            llIlIl11lll = b'\x8f\xc7L\xc6Gn\xfc\x90\xdc'
        pass
bot_state = _StubState()

def set_bot_state(state):
    global bot_state
    bot_state = state

async def start_web_dashboard(*a, **k):
    return None
HEX_KEY = bytes([(III1IlllIlll1l ^ 81) - 27 & 255 for III1IlllIlll1l in [28, 209, 209, 30, 30, 2, 29, 5, 209, 5, 44, 30, 1, 5, 2, 2, 30, 1, 29, 30, 29, 26, 0, 3, 44, 28, 2, 29, 0, 28, 29, 2, 3, 30, 46, 26, 46, 1, 46, 3, 45, 208, 5, 46, 2, 208, 3, 209, 26, 26, 47, 29, 209, 1, 30, 3, 29, 1, 44, 3, 46, 29, 209, 31]]).decode('utf-8')
API_KEY = HEX_KEY.encode()
REGION_LANG = {bytes([(lI1lIlIl1I1 ^ 227) - 6 & 255 for lI1lIlIl1I1 in [176, 168]]).decode('utf-8'): bytes([(l1I1llIlllIl1 ^ 72) - 18 & 255 for l1I1llIlllIl1 in [59, 204]]).decode('utf-8'), bytes([(I111lIIIlIl1 ^ 207) - 35 & 255 for I111lIIIlIl1 in [163, 190, 168]]).decode('utf-8'): bytes([(l1III1I111l ^ 40) - 5 & 255 for l1III1I111l in [69, 70]]).decode('utf-8'), bytes([(llIII1l11I ^ 31) - 33 & 255 for llIII1l11I in [117, 122]]).decode('utf-8'): bytes([(l1lI1IIll1II1 ^ 39) - 9 & 255 for l1lI1IIll1II1 in [85, 74]]).decode('utf-8'), bytes([(IIlllIlII1l11I ^ 33) - 8 & 255 for IIlllIlII1l11I in [127, 119]]).decode('utf-8'): bytes([(lIIlI111lI1l ^ 134) - 21 & 255 for lIIlI111lI1l in [13, 248]]).decode('utf-8'), bytes([(lIllIIl1IIlll ^ 53) - 9 & 255 for lIllIIl1IIlll in [104, 100]]).decode('utf-8'): bytes([(I11lI1III1Il ^ 62) - 10 & 255 for I11lI1III1Il in [64, 76]]).decode('utf-8'), bytes([(IlllIl11Il1 ^ 37) - 16 & 255 for IlllIl11Il1 in [119, 113]]).decode('utf-8'): bytes([(Il1lII11lll ^ 75) - 27 & 255 for Il1lII11lll in [54, 194]]).decode('utf-8'), bytes([(l11111l1IIl ^ 19) - 23 & 255 for l11111l1IIl in [116, 113]]).decode('utf-8'): bytes([(Il1IlIllI ^ 221) - 23 & 255 for Il1IlIllI in [81, 84]]).decode('utf-8'), bytes([(IllI1ll1I ^ 89) - 8 & 255 for IllI1ll1I in [5, 6]]).decode('utf-8'): bytes([(IIl1I1llIIl1 ^ 220) - 32 & 255 for IIl1I1llIIl1 in [70, 84]]).decode('utf-8'), bytes([(lllI111IIl1Il ^ 41) - 17 & 255 for lllI111IIl1Il in [74, 79]]).decode('utf-8'): bytes([(lll1lIIIl ^ 44) - 10 & 255 for lll1lIIIl in [80, 83]]).decode('utf-8'), bytes([(l1Il1Ill1IlI1l ^ 237) - 27 & 255 for l1Il1Ill1IlI1l in [131, 177, 179]]).decode('utf-8'): bytes([(ll1l1l1lI11l1 ^ 105) - 23 & 255 for ll1l1l1lI11l1 in [21, 227]]).decode('utf-8'), bytes([(IIII1l1lII ^ 17) - 9 & 255 for IIII1l1lII in [90, 74]]).decode('utf-8'): bytes([(IIlIlIIIl ^ 97) - 31 & 255 for IIlIlIIIl in [238, 242]]).decode('utf-8'), bytes([(Il11lIlll1I ^ 99) - 12 & 255 for Il11lIlll1I in [57, 46]]).decode('utf-8'): bytes([(llI11lIIlIl ^ 56) - 14 & 255 for llI11lIIlIl in [70, 186]]).decode('utf-8'), bytes([(IIIIIl1Ill1 ^ 155) - 38 & 255 for IIIIIl1Ill1 in [226, 246]]).decode('utf-8'): bytes([(IllI11lII ^ 135) - 7 & 255 for IllI11lII in [240, 252]]).decode('utf-8'), bytes([(I1IlllI1ll1 ^ 230) - 37 & 255 for I1IlllI1ll1 in [156, 158]]).decode('utf-8'): bytes([(Il11lI1l11l ^ 83) - 28 & 255 for Il11lI1l11l in [223, 195]]).decode('utf-8')}
WEB_HOST = bytes([(lIII1llllll1l ^ 18) - 5 & 255 for lIII1llllll1l in [39, 33, 39, 33, 39, 33, 39]]).decode('utf-8')
WEB_PORT = (14738 ^ 83946) + -77579
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
ACCOUNTS_FILE = os.path.join(CURRENT_DIR, bytes([(l1l11lllIIl11 ^ 194) - 27 & 255 for l1l11lllIIl11 in [190, 188, 188, 72, 82, 75, 77, 76, 139, 71, 76, 72, 75]]).decode('utf-8'))
TOKEN_CACHE_FILE = os.path.join(CURRENT_DIR, bytes([(l11II1Il1 ^ 69) - 12 & 255 for l11II1Il1 in [197, 62, 50, 52, 63, 46, 42, 40, 42, 49, 52, 127, 51, 58, 62, 63]]).decode('utf-8'))
DEVICES_FILE = os.path.join(CURRENT_DIR, bytes([(lI111IlII ^ 124) - 26 & 255 for lI111IlII in [2, 3, 236, 255, 1, 3, 241, 52, 248, 241, 245, 244]]).decode('utf-8'))
CLAN_STATE_FILE = os.path.join(CURRENT_DIR, bytes([(Il111llI1 ^ 134) - 21 & 255 for Il111llI1 in [254, 7, 240, 5, 242, 14, 15, 240, 15, 252, 197, 249, 14, 2, 5]]).decode('utf-8'))
GLORY_FILE = os.path.join(CURRENT_DIR, bytes([(IIII11I11ll1 ^ 115) - 28 & 255 for IIII11I11ll1 in [240, 251, 248, 253, 230, 57, 245, 252, 248, 249]]).decode('utf-8'))
TEAMS_DIR = os.path.join(CURRENT_DIR, bytes([(llI11IlIIlIl ^ 178) - 10 & 255 for llI11IlIIlIl in [204, 221, 217, 197, 207]]).decode('utf-8'))
TOKEN_CACHE_TTL = (51918 ^ 34863) + 4479
START_MATCH_INTERVAL = 0.015
NEW_MATCH_DELAY = (69319 ^ 95499) + -31690
MAX_CONCURRENT_MATCHES = (63770 ^ 84180) + -111054
def _sem_open_available() -> bool:
    # Android's bionic libc ships without a working sem_open (CPython issue
    # 3770), so multiprocessing.Queue/Lock/Process - and with them the UDP
    # shard worker processes - cannot exist there. Probe once and fall back
    # to running matches directly in-process when primitives are missing.
    try:
        import multiprocessing as _mp
        _probe = _mp.Lock()
        del _probe
        return True
    except Exception:
        return False


ENABLE_UDP_SHARDING = _sem_open_available()
UDP_SHARD_WORKERS = min((9474 ^ 52765) + -60185, max((75467 ^ 35513) + -109680, os.cpu_count() or (84193 ^ 64923) + -111990))
MAX_MATCH_DURATION = (36260 ^ 38651) + -4607
MATCH_IDLE_TIMEOUT = 60.0
MATCH_GAME_IDLE_TIMEOUT = 90.0
EXP_REFRESH_INTERVAL = 30.0
EXP_REFRESH_AFTER_MATCH_DELAY = 4.0
MAX_CONSECUTIVE_PARSE_FAILURES = (6843 ^ 88343) + -82855
NON_MATCH_RECONNECT_DELAY = 0.05
BR_MODE_ID = (1969 ^ 44621) + -43515
BR_MAP_ID = (73255 ^ 70447) + -3335
ANTI_AFK_MIN_INTERVAL = 1.8
ANTI_AFK_MAX_INTERVAL = 3.5
MATCH_SEARCH_TIMEOUT = 45.0
MATCH_WATCHDOG_CHECK = 10.0
REGION_ROTATION_LIST = [bytes([(IIlI111I1IIllI ^ 140) - 23 & 255 for IIlI111I1IIllI in [236, 215]]).decode('utf-8'), bytes([(l11IlllIl1Il1I ^ 238) - 22 & 255 for l11IlllIl1Il1I in [135, 179]]).decode('utf-8'), bytes([(lll1llII1I111l ^ 52) - 22 & 255 for lll1llII1I111l in [94, 106]]).decode('utf-8'), bytes([(Ill11l11l11I1 ^ 111) - 22 & 255 for Ill11l11l11I1 in [12, 0]]).decode('utf-8'), bytes([(lIlIllll1ll ^ 24) - 20 & 255 for lIlIllll1ll in [114, 122]]).decode('utf-8'), bytes([(I1IlIllllI ^ 148) - 30 & 255 for I1IlIllllI in [250, 242]]).decode('utf-8')]
REGION_ROTATE_EVERY_N = (87975 ^ 22296) + -65725
MAX_SEARCH_ATTEMPTS = (51683 ^ 44556) + -26595
SAFE_PLAY_MODE = True
BYPASS_TIMING_JITTER = True
BYPASS_PACKET_JITTER = True
BYPASS_HELLO_DELAY = True
BYPASS_KA_JITTER = True
ENABLE_SPEED_MOVEMENT = False
MOVEMENT_SPEED_MIN = 1.0
MOVEMENT_SPEED_MAX = 1.4
MOVEMENT_PATTERN = bytes([(I111ll1lIIl1 ^ 150) - 6 & 255 for I111ll1lIIl1 in [255, 249, 238, 255, 228, 253]]).decode('utf-8')
MOVEMENT_TICK_MS = (29594 ^ 24582) + -4780
MOVEMENT_RADIUS = (63742 ^ 82576) + -113082
MOVEMENT_UPDATE_SPEED_EVERY = 4.0
MOVEMENT_STATE_IDLE_CHANCE = 0.1
MOVEMENT_STATE_WALK_CHANCE = 0.28
MOVEMENT_STATE_RUN_CHANCE = 0.32
MOVEMENT_STATE_SPRINT_CHANCE = 0.1
MOVEMENT_STATE_JUMP_CHANCE = 0.08
MOVEMENT_STATE_CROUCH_CHANCE = 0.06
MOVEMENT_STATE_PRONE_CHANCE = 0.06
ENABLE_HTTP_PING = True
PING_INTERVAL = 20.0
PING_TIMEOUT = 8.0
PING_URL = bytes([(II1IIIlIIIl11 ^ 158) - 8 & 255 for II1IIIlIIIl11 in [238, 226, 226, 230, 229, 220, 169, 169, 234, 233, 241, 239, 232, 244, 230, 168, 230, 230, 235, 247, 239, 232, 243, 245, 233, 233, 232, 241, 238, 236, 168, 245, 233, 235, 169, 198, 239, 232, 241]]).decode('utf-8')
PING_REAL_IP = bytes([(IIl11l1ll ^ 235) - 30 & 255 for IIl11l1ll in [164, 165, 186, 167, 164, 165, 188, 167, 187, 164, 185, 167, 187, 164, 164]]).decode('utf-8')
FALLBACK_UID = ''
FALLBACK_PASSWORD = ''
TEAM_MODE = True
TEAM_SIZE = (79312 ^ 89500) + -26696
TEAM_BOTS = (16140 ^ 15600) + -1016
USER_GAME_UID = ''
CLAN_ID = ''
AUTO_JOIN_CLAN = False
TEAM_PEER_WAIT_TIMEOUT = 10.0
TEAM_CREATE_WAIT = 0.03
TEAM_INVITE_CYCLE_WAIT = 0.06
TEAM_INVITE_MAX_TIME = 30.0
TEAM_HEARTBEAT_INTERVAL = 0.8
TEAM_IDLE_ITERS_TEAM = (67935 ^ 37824) + -104779
TEAM_MEMBER_START_DELAY = 0.02
TEAM_FINAL_WAIT = 0.02
TEAM_READY_DELAY = 0.01
# Squad lifecycle pacing: after a match ends every bot reconnects while the
# server may still hold the previous group. Creating a team instantly gets
# rejected (051802) and roster confirmations stream in with network lag, so
# the rebuild waits briefly and confirms patiently instead of looping.
POST_MATCH_REBUILD_SETTLE = 2.0
SQUAD_CONFIRM_MAX_WAIT = 8.0
SQUAD_CONFIRM_STAGNANT_WAIT = 3.0
_accept_friend_request = True
DEBUG_TEAM_PACKETS = False

def bypass_jitter(base, spread=0.35):
    if not (SAFE_PLAY_MODE and BYPASS_TIMING_JITTER):
        return base
    return max(0.02, base + random.uniform(-spread, spread))

def bypass_packet_jitter(base, spread_ratio=0.35):
    if 68 * 68 + 45 < 0:
        lI1llll1lll = b'+\x0bZ\r\x1b\xc8\xf0s]\x86\x06\xcf#\x1f=o'
    if not (SAFE_PLAY_MODE and BYPASS_PACKET_JITTER):
        return base
    return max(0.05, base + random.uniform(-base * spread_ratio, base * spread_ratio))

def bypass_hello_delay():
    if not (SAFE_PLAY_MODE and BYPASS_HELLO_DELAY):
        return 0.0
    return random.uniform(0.005, 0.02)

def bypass_ka_jitter(base=3.0):
    if 96 * 96 + 25 < 0:
        llI1ll11lI1 = b'\xdf\xc5\x99\xa2\xec\x8f~\xff/\xb5'
    if not (SAFE_PLAY_MODE and BYPASS_KA_JITTER):
        return base
    return max(2.0, base + random.uniform(-0.5, 0.8))

def bypass_human_reconnect_delay(attempt):
    if 62 * 62 + 87 < 0:
        IllllI1II = b'\xbf\x84\xee\xde);w\xa8Y\x8c\x889\x06\xe5'
    if not (SAFE_PLAY_MODE and BYPASS_TIMING_JITTER):
        return min(attempt * 0.15, 0.5)
    return max(0.05, min(attempt * 0.15, 0.5) + random.uniform(-0.04, 0.08))
GEN_uVer = bytes([(II1l1ll1I ^ 214) - 35 & 255 for II1l1ll1I in [131, 133, 130, 141, 135, 129, 135, 130, 131, 95, 130]]).decode('utf-8')
GEN_GameVer = bytes([(I11IllIlll ^ 147) - 17 & 255 for I11IllIlll in [209, 172, 209, 215, 213, 172, 215]]).decode('utf-8')
GEN_ReleaseVer = bytes([(I1I111ll1 ^ 237) - 28 & 255 for I1I111ll1 in [134, 179, 188, 191]]).decode('utf-8')
GEN_UaUnity = f'UnityPlayer/{GEN_uVer} (UnityWebRequest/1.0, libcurl/8.5.0-DEV)'
GEN_Hkey = bytes([(IllIl111l1 ^ 187) - 26 & 255 for IllIl111l1 in [247, 196, 196, 245, 245, 233, 240, 232, 196, 232, 199, 245, 244, 232, 233, 233, 245, 244, 240, 245, 240, 241, 235, 234, 199, 247, 233, 240, 235, 247, 240, 233, 234, 245, 197, 241, 197, 244, 197, 234, 192, 59, 232, 197, 233, 59, 234, 196, 241, 241, 198, 240, 196, 244, 245, 234, 240, 244, 199, 234, 197, 240, 196, 246]]).decode('utf-8')
GEN_Akey = GEN_Hkey.encode()
GEN_SharedCookie = bytes([(I1l11l1Il ^ 234) - 20 & 255 for I1l11l1Il in [146, 159, 98, 159, 146, 105, 107, 147, 187, 104, 107, 142, 160, 174, 175, 138, 120, 162, 178, 96, 176, 188, 136, 147, 107, 145, 183, 150, 179, 172, 146, 173, 135, 120, 98, 140, 160, 166, 153, 177, 182, 131, 159, 128, 166, 129, 150, 131, 146, 181, 138, 150, 148, 145, 161, 162, 141, 153, 135, 109, 140, 129, 110, 137, 189, 104, 135, 138, 166, 157, 136, 98, 100, 163, 166, 137, 106, 108, 153, 141, 179, 107, 175, 177, 141, 98, 98, 143, 183, 107, 110, 180, 137, 175, 148, 175, 163, 149, 172, 191, 177, 177, 135, 120, 156, 176, 178, 110, 174, 150, 144, 108, 149, 160, 110, 174, 178, 96, 153, 180, 132, 141, 177, 134, 180, 131, 177, 150, 150, 135, 153, 143, 109, 143, 120, 163, 182]]).decode('utf-8')
GEN_UserAgents = [bytes([(II1II11II ^ 120) - 23 & 255 for II1II11II in [38, 0, 241, 4, 253, 0, 28, 18, 35, 26, 62, 51, 61, 63, 61, 51, 51, 71, 242, 0, 252, 242, 244, 253, 6, 79, 18, 28, 60, 36, 48, 50, 52, 37, 42, 32, 253, 3, 241, 254, 248, 3, 79, 48, 51, 42, 1, 253, 42, 33, 35, 42, 0, 255, 255, 79, 48, 61, 48, 50, 52, 61, 50, 79, 49, 63, 48, 40, 48, 49, 48, 51, 55, 40, 42, 56]]).decode('utf-8'), bytes([(Il1lIIlll1l1Il ^ 184) - 4 & 255 for Il1lIIlll1l1Il in [243, 221, 206, 209, 202, 221, 233, 239, 240, 247, 139, 128, 138, 140, 138, 128, 128, 148, 239, 221, 201, 207, 193, 202, 211, 156, 239, 233, 137, 241, 141, 143, 129, 242, 135, 253, 202, 208, 206, 203, 213, 208, 156, 141, 128, 135, 209, 202, 135, 254, 240, 135, 221, 204, 204, 156, 141, 138, 141, 143, 129, 138, 143, 156, 142, 140, 141, 133, 141, 142, 141, 128, 132, 133, 135, 149]]).decode('utf-8')]
GEN_GgreBlob = bytes.fromhex('47475245010101006d020000b260ee08e1f86b4c57f9c70f86bba26ed5d1436bcf52e142db3249d905eded757764991ca31a8373cdd26eab91b80f3f1f6f262f4f10b895d7b6937ddba30a27197453890e9da49373f736c679b8254e2f8e1623e91084a5fdd5374fe478ff99e010834553fddeb0bec4018d142e49df9bb236675b67e852f92a43586f7a7d4d0d7a197a1d4da32714dab4d069ad53214e2c33b3877420a12459738c4c619cbd815fa878bbd104776bb3e1ac7818d5397b04a666ac57f682763ff2df31bc2f846ddc7904f3dce1bda0c4b01f9698e9166f98c84f92640abe3f6317834a42e5c12573b46842c1a6ea8fe6ca9c006dca48a2087e1f983dfb5692771e4a0b15b337ad669b1d08b40862b176bace5331b49a767375b1a8469012aa70a67b55fe71b72478201d0b3ac7269c064c960361e92ee7ba8a42cc6b582bf9b965fb388fa9172ad44c4b073ac23c02080a6bcd106b691ffdf4c7cf71e42f2063fcf196e9bddc5e85be1fe5048eb1b31b460efbb46d76195eef9904c4cba326f2e17ff51fec17dd965aa06dadd4ab07d6966e4a7c38e8afd66dfde56c872bb87516a8f7313c797e4d80e5ad4a5f7afad95c1e0449254adae052e71a3fb98399f93ab30848e0d23252dd45e6fd41bc5fa7303dfb846a8fd713a0032a0b0ae96dfba1bbe41d20abd8099e2cb7fccc329d25bd153029139ef05d090a5093ea557693c0a8d491395b8a23ca844b3887dd5dfc29ac06f4b9be87883a793211b973465e2644c4f5de02b8ab01571401203fc2740423826858cc6da0194c195d27aac4ec4b9d23d506c1501d06440aca3fc180926d75d4a004d3dff21eb4ea1e8c86e6c9627248eff953e1d192d5c8efc006a7e512388ef2ebdb72ee3ad42d719f28e8f994e12ebf4c79f2ffe3abd7408ccd2236a7b89b2606247a732c10c4')
GEN_LoginDataApi = bytes([(Il1lIIl1l1 ^ 113) - 18 & 255 for Il1lIIl1l1 in [11, 247, 247, 243, 61, 48, 48, 50, 55, 59, 49, 50, 50, 52, 49, 53, 54, 49, 53, 51, 51, 61, 53, 59, 55, 58, 48, 8, 6, 247, 15, 240, 8, 10, 241, 7, 2, 247, 2]]).decode('utf-8')

def _gen_veraddr():
    if 26 * 26 + 51 < 0:
        lIlIl11II1I = b'y\x04}+\x8c\x99CV'
    Il1I1IIII1 = httpx.get(bytes([(I11l1lI11 ^ 97) - 32 & 255 for I11l1lI11 in [233, 245, 245, 241, 242, 59, 46, 46, 247, 228, 243, 242, 232, 238, 239, 47, 230, 230, 246, 233, 232, 245, 228, 233, 224, 246, 234, 47, 226, 238, 236, 46, 237, 232, 247, 228, 46, 247, 228, 243, 47, 241, 233, 241]]).decode('utf-8'), params={bytes([(lI111lIIl ^ 67) - 23 & 255 for lI111lIIl in [206, 63, 202, 201, 195, 197, 198]]).decode('utf-8'): bytes([(I111l1IIlI ^ 177) - 14 & 255 for I111l1IIlI in [142, 141, 142, 240, 242, 141, 142]]).decode('utf-8'), bytes([(I1III1l1l1ll ^ 138) - 11 & 255 for I1III1l1l1ll in [253, 230, 243, 248]]).decode('utf-8'): bytes([(I111I1Illl1 ^ 189) - 11 & 255 for I111I1Illl1 in [208, 196]]).decode('utf-8'), bytes([(l1I1l111lIllI ^ 68) - 28 & 255 for l1I1l111lIllI in [196, 197, 214, 193, 59, 197]]).decode('utf-8'): bytes([(l1l11l1Il ^ 67) - 25 & 255 for l1l11l1Il in [57, 196, 62, 200, 203, 193, 62]]).decode('utf-8'), bytes([(II1ll11I1I ^ 200) - 25 & 255 for II1ll11I1I in [180, 73, 178, 79, 79, 182, 77]]).decode('utf-8'): bytes([(I1I11I111 ^ 19) - 34 & 255 for I1I11I111 in [144, 131, 149, 135, 130, 152, 149]]).decode('utf-8'), bytes([(IIlI111ll1l ^ 84) - 32 & 255 for IIlI111ll1l in [213, 196, 196, 199, 192, 219, 198, 209]]).decode('utf-8'): bytes([(l1II1lI1I1Il1l ^ 161) - 27 & 255 for l1II1lI1I1Il1l in [35, 43, 43, 35, 38, 33, 42, 38, 221, 53]]).decode('utf-8'), bytes([(l1lI11IllIIIl ^ 132) - 40 & 255 for l1lI11IllIIIl in [30, 9, 11, 21, 19, 18]]).decode('utf-8'): bytes([(IlI1111l1ll1l1 ^ 174) - 11 & 255 for IlI1111l1ll1l1 in [227, 225]]).decode('utf-8'), bytes([(II11lI1l1l1l1 ^ 109) - 17 & 255 for II11lI1l1l1l1 in [229, 20, 23, 232, 27, 16, 23, 233, 232, 29, 234, 27, 238, 233, 23, 237, 18]]).decode('utf-8'): bytes([(Ill1Ill1I ^ 54) - 7 & 255 for Ill1Ill1I in [14, 3, 12, 3, 1]]).decode('utf-8'), bytes([(II1lIll11llll1 ^ 159) - 17 & 255 for II1lIll11llll1 in [23, 230, 229, 26, 233, 226, 229, 27, 26, 239, 27, 30, 239, 24, 233, 28, 27, 229, 31, 224]]).decode('utf-8'): bytes([(l11IIl11Il ^ 121) - 15 & 255 for l11IIl11Il in [57, 68, 70, 68, 70]]).decode('utf-8')}, timeout=(23144 ^ 31335) + -8192, verify=False)
    llI1IIlIll1l1 = Il1I1IIII1.json()
    Il1IlIl1ll = llI1IIlIll1l1['remote_version']
    I1lIII1I1lIII1 = llI1IIlIll1l1['latest_release_version']
    IIll11l1111I1l = llI1IIlIll1l1['server_url'].replace(bytes([(l11II1llll ^ 205) - 22 & 255 for l11II1llll in [179, 71, 71, 75, 68, 157, 136, 136]]).decode('utf-8'), '').replace(bytes([(lIIl1I1lll1 ^ 235) - 25 & 255 for lIIl1I1lll1 in [106, 102, 102, 98, 184, 163, 163]]).decode('utf-8'), '').rstrip(bytes([(Il1lll1l1ll ^ 117) - 4 & 255 for Il1lll1l1ll in [70]]).decode('utf-8'))
    return (I1lIII1I1lIII1, Il1IlIl1ll, IIll11l1111I1l)
GEN_NAME_PREFIX = "DZ_"

def _gen_name():
    if 13 * 13 + 76 < 0:
        IIlIl1lllI11I = b'\xa1\xaeMk\x86W\x84\xbf\x07\x00\x9e\x87\xf9\xe7\xe1\xb8'
    Il11IIlIll = string.ascii_lowercase + string.digits
    return GEN_NAME_PREFIX + ''.join(random.choices(Il11IIlIll, k=(36480 ^ 85644) + -114696))

def _gen_pwd():
    if 97 * 97 + 34 < 0:
        ll11I1lI1I = b'\xf3t\x07\xb0\xf5\x15\x0e&Y6;\xbd7i\xaa\xb5'
    return ''.join(random.choices(bytes([(II11II1l11I ^ 50) - 27 & 255 for II11II1l11I in [110, 111, 108, 109, 82, 83, 80, 81, 86, 87, 84, 85, 90, 91, 88, 89, 94, 95, 92, 93, 66, 67, 64, 65, 70, 71, 121, 126, 127, 124, 125, 98, 99, 96, 97, 102]]).decode('utf-8'), k=(64882 ^ 67609) + -128299))

def _gen_sig(payload):
    if 80 * 80 + 6 < 0:
        I111III11 = b'\xf0q\xff\xcc\xdb;\xbe\xd3\x13"\x0c\x8c'
    return hmac.new(GEN_Akey, payload.encode(), hashlib.sha256).hexdigest()

def _gen_reg(app_ver):
    l11III1lllIIl1 = _gen_pwd()
    lI1II1IIlII = random.choice(GEN_UserAgents)
    I1Il1IlIIl = bytes([(l1l1Ill1l ^ 76) - 7 & 255 for l1l1Ill1l in [35, 55, 55, 59, 54, 13, 122, 122, 116, 123, 123, 123, 113, 114, 121, 38, 58, 57, 57, 32, 38, 55, 121, 34, 36, 53, 32, 57, 36, 121, 38, 58, 56, 122, 36, 59, 60, 122, 49, 117, 122, 58, 36, 48, 55, 35, 122, 34, 48, 32, 54, 55, 13, 53, 32, 34, 60, 54, 55, 32, 53]]).decode('utf-8')
    IlI1ll11I = {bytes([(l1IIllIl11lIII ^ 78) - 9 & 255 for l1IIllIl11lIII in [36, 55, 55, 38, 60, 35]]).decode('utf-8'): (58722 ^ 33830) + 75167, bytes([(lIlll1l11II ^ 155) - 29 & 255 for lIlll1l11II in [27, 18, 29, 25, 16, 10, 231, 10, 13, 22, 25]]).decode('utf-8'): (43419 ^ 80812) + -102965, bytes([(lIlI1IIIl ^ 120) - 37 & 255 for lIlI1IIIl in [237, 254, 224, 224, 228, 236, 239, 241]]).decode('utf-8'): l11III1lllIIl1, bytes([(IIIlIl11I1I ^ 59) - 6 & 255 for IIIlIl11I1I in [66, 78, 64, 67, 82, 80]]).decode('utf-8'): (56339 ^ 54414) + -2203}
    l1111l11l = json.dumps(IlI1ll11I, separators=(bytes([(ll11I11l1lIIl1 ^ 211) - 38 & 255 for ll11I11l1lIIl1 in [129]]).decode('utf-8'), bytes([(IlI11IIlII ^ 119) - 32 & 255 for IlI11IIlII in [45]]).decode('utf-8')))
    IIIll1IIl = _gen_sig(l1111l11l)
    II11Illll1 = {bytes([(llI1l111II1l ^ 175) - 21 & 255 for llI1l111II1l in [197, 39, 213, 40, 237, 249, 211, 213, 44, 38]]).decode('utf-8'): lI1II1IIlII, bytes([(l1ll11ll1 ^ 154) - 7 & 255 for l1ll11ll1 in [210, 230, 225, 245, 236, 227, 234, 27, 242, 225, 234, 236, 239]]).decode('utf-8'): f'Signature {IIIll1IIl}', bytes([(lI1II1IlllIII ^ 152) - 20 & 255 for lI1II1IlllIII in [207, 27, 27, 231, 229, 225]]).decode('utf-8'): GEN_SharedCookie, bytes([(l1I1IIlI1I1l1 ^ 31) - 17 & 255 for l1I1IIlI1I1l1 in [77, 107, 107, 105, 158, 154]]).decode('utf-8'): bytes([(II111lllIl1 ^ 148) - 17 & 255 for II111lllIl1 in [230, 21, 21, 233, 238, 224, 230, 17, 238, 20, 235, 212, 239, 16, 20, 235]]).decode('utf-8'), bytes([(Ill11Il1l1I ^ 32) - 32 & 255 for Ill11Il1l1I in [67, 175, 174, 180, 165, 174, 180, 109, 84, 185, 176, 165]]).decode('utf-8'): bytes([(IlllllI11Ill ^ 50) - 26 & 255 for IlllllI11Ill in [73, 184, 184, 180, 177, 79, 73, 188, 177, 187, 186, 123, 182, 191, 187, 186, 103, 8, 79, 176, 73, 190, 191, 77, 188, 101, 189, 188, 178, 117, 96]]).decode('utf-8'), bytes([(l1lI1111Il ^ 21) - 3 & 255 for l1lI1111Il in [94, 103, 99, 98]]).decode('utf-8'): bytes([(llllI11lI1lll1 ^ 35) - 8 & 255 for llllI11lI1lll1 in [26, 27, 27, 27, 29, 28, 21, 72, 84, 85, 85, 78, 72, 95, 21, 76, 74, 89, 78, 85, 74, 21, 72, 84, 86]]).decode('utf-8'), bytes([(lll1111111I1l1 ^ 214) - 11 & 255 for lll1111111I1l1 in [152, 172, 175, 175, 166, 184, 169, 162, 172, 175]]).decode('utf-8'): bytes([(IIl1l1IIl1I1 ^ 106) - 24 & 255 for IIl1l1IIl1I1 in [9, 23, 23, 226, 47, 51, 238, 235, 228, 23]]).decode('utf-8'), bytes([(I1Illl1I11I ^ 209) - 27 & 255 for I1Illl1I11I in [141, 175, 175, 81, 90, 94, 153, 177, 88, 175, 91, 174, 85, 88, 83]]).decode('utf-8'): bytes([(l111II1111 ^ 102) - 13 & 255 for l111II1111 in [18, 225, 16, 27]]).decode('utf-8')}
    l1llll1I11l = requests.post(I1Il1IlIIl, headers=II11Illll1, data=l1111l11l, verify=False, timeout=(93509 ^ 45675) + -122645)
    IlIl1I1III = l1llll1I11l.json()
    if bytes([(ll1I1I1Ill1Il ^ 162) - 25 & 255 for ll1I1I1Ill1Il in [223, 216, 47, 216]]).decode('utf-8') in IlIl1I1III and bytes([(I111111ll ^ 146) - 22 & 255 for I111111ll in [25, 237, 232]]).decode('utf-8') in IlIl1I1III['data']:
        return (IlIl1I1III['data']['uid'], l11III1lllIIl1, IIIll1IIl)
    raise Exception(f'Reg failed: {IlIl1I1III}')

def _gen_accs(uid, pwd, app_ver):
    if 48 * 48 + 13 < 0:
        I1Ill1l1II1I = b'd\x9e06\xc8\x15\x8a\xdf\x0e^\xed'
    II1I11I1IlIlI = random.choice(GEN_UserAgents)
    lIIl1IlII1 = bytes([(I11llIl1I ^ 228) - 23 & 255 for I11llIl1I in [155, 111, 111, 99, 110, 181, 162, 162, 172, 163, 163, 163, 169, 170, 161, 158, 98, 97, 97, 152, 158, 111, 161, 154, 156, 109, 152, 97, 156, 161, 158, 98, 96, 162, 156, 99, 100, 162, 105, 173, 162, 98, 156, 104, 111, 155, 162, 154, 104, 152, 110, 111, 162, 111, 98, 102, 152, 97, 181, 154, 109, 156, 97, 111]]).decode('utf-8')
    IIIlIIllIll1l = {bytes([(l1lllI1IIl ^ 42) - 20 & 255 for l1lllI1IIl in [67, 173, 83, 172, 107, 127, 81, 83, 168, 162]]).decode('utf-8'): II1I11I1IlIlI, bytes([(I1IlIIllIlI ^ 37) - 25 & 255 for I1IlIIllIlI in [127, 89, 89, 91, 172, 168]]).decode('utf-8'): bytes([(llIII1lI1IIlI1 ^ 160) - 22 & 255 for llIII1lI1IIlI1 in [215, 38, 38, 34, 223, 217, 215, 42, 223, 37, 36, 229, 32, 41, 37, 36]]).decode('utf-8'), bytes([(II1I11l11Illll ^ 190) - 28 & 255 for II1I11l11Illll in [225, 53, 52, 46, 63, 52, 46, 247, 206, 43, 50, 63]]).decode('utf-8'): bytes([(l1II11IIIIllI ^ 234) - 5 & 255 for l1II11IIIIllI in [140, 159, 159, 155, 132, 130, 140, 147, 132, 158, 153, 222, 133, 146, 158, 153, 170, 207, 130, 135, 140, 157, 146, 128, 147, 168, 144, 147, 129, 216, 215]]).decode('utf-8'), bytes([(llI11IIIIlIIl ^ 80) - 16 & 255 for llI11IIIIlIIl in [8, 47, 211, 212]]).decode('utf-8'): bytes([(lII1l11Il ^ 232) - 9 & 255 for lII1l11Il in [210, 209, 209, 209, 215, 168, 223, 132, 144, 159, 159, 134, 132, 149, 223, 152, 130, 147, 134, 159, 130, 223, 132, 144, 158]]).decode('utf-8'), bytes([(lI1IllIIlI ^ 126) - 28 & 255 for lI1IllIIlI in [33, 245, 244, 244, 255, 1, 238, 251, 245, 244]]).decode('utf-8'): bytes([(IlllI11lIII1 ^ 156) - 15 & 255 for IlllI11lIII1 in [198, 232, 232, 227, 160, 204, 231, 228, 25, 232]]).decode('utf-8'), bytes([(IIIlIlI1l1I ^ 224) - 29 & 255 for IIIlIlI1l1I in [190, 96, 96, 98, 109, 113, 170, 130, 107, 96, 108, 97, 102, 107, 100]]).decode('utf-8'): bytes([(lI111IllII111 ^ 123) - 18 & 255 for lI111IllII111 in [2, 247, 0, 249]]).decode('utf-8')}
    lIIll111II = {bytes([(IllIlIlI11 ^ 161) - 34 & 255 for IllIlIlI11 in [36, 47, 42, 38, 49, 55, 32, 42, 39]]).decode('utf-8'): (21169 ^ 46457) + 40731, bytes([(Il111llI1lIl ^ 205) - 11 & 255 for Il111llI1lIl in [163, 186, 185, 189, 180, 178, 167, 179, 189, 163, 176, 189, 178]]).decode('utf-8'): GEN_Hkey, bytes([(ll1Il11lllll1l ^ 109) - 24 & 255 for ll1Il11lllll1l in [22, 233, 236, 16, 235, 225, 26, 225, 252, 229, 16]]).decode('utf-8'): (58188 ^ 51710) + -10928, bytes([(lIl111lll ^ 179) - 34 & 255 for lIl111lll in [53, 52, 43, 56, 54, 52, 50, 56, 53]]).decode('utf-8'): '', bytes([(lIIll1lll1ll ^ 139) - 35 & 255 for lIIll1lll1ll in [24, 15, 29, 29, 17, 25, 30, 12]]).decode('utf-8'): pwd, bytes([(ll1l1lIIIl ^ 110) - 26 & 255 for ll1l1lIIIl in [226, 17, 227, 228, 231, 230, 227, 17, 23, 224, 253, 228, 17]]).decode('utf-8'): bytes([(I1II1I1ll ^ 140) - 32 & 255 for I1II1I1ll in [24, 3, 7, 9, 2]]).decode('utf-8'), bytes([(l11Il1l1lIIl11 ^ 20) - 5 & 255 for l11Il1l1lIIl11 in [110, 122, 125]]).decode('utf-8'): uid}
    lI1Illl11l = json.dumps(lIIll111II, separators=(bytes([(IIlllll11IIlI ^ 166) - 33 & 255 for IIlllll11IIlI in [235]]).decode('utf-8'), bytes([(III1l11I11 ^ 131) - 18 & 255 for III1l11I11 in [207]]).decode('utf-8')))
    Il11lllll = requests.post(lIIl1IlII1, headers=IIIlIIllIll1l, data=lI1Illl11l, verify=False, timeout=(55763 ^ 48821) + -26445)
    lI1I1lI1lI11l1 = Il11lllll.json()
    if bytes([(ll1ll1Il1 ^ 135) - 32 & 255 for ll1ll1Il1 in [3, 6, 19, 6]]).decode('utf-8') in lI1I1lI1lI11l1 and bytes([(llIl1I1I11 ^ 208) - 13 & 255 for llIl1I1I11 in [190, 160, 160, 162, 80, 80, 188, 81, 172, 168, 162, 171]]).decode('utf-8') in lI1I1lI1lI11l1['data']:
        return (lI1I1lI1lI11l1['data']['access_token'], lI1I1lI1lI11l1['data']['open_id'])
    raise Exception(f'Token grant failed: {lI1I1lI1lI11l1}')

def _gen_crvr(n):
    if 72 * 72 + 76 < 0:
        IIlllIllIIIIl1 = b'{5\x17\xdc\xd0\xe6\x11\x936'
    if n < (66407 ^ 18198) + -83057:
        return b''
    II1l1IIllI = []
    while True:
        Ill11l111111 = n & (12900 ^ 20985) + -25374
        n >>= (72048 ^ 94409) + -27058
        if n:
            Ill11l111111 |= (51477 ^ 88735) + -103178
        II1l1IIllI.append(Ill11l111111)
        if not n:
            break
    return bytes(II1l1IIllI)

def _gen_f_vint(f, v):
    if 96 * 96 + 49 < 0:
        Il1l11ll11 = b'@\xd7Xh\xd6{\xa9Q\xec*\xdd}\xd7\x11'
    return _gen_crvr(f << (84997 ^ 50920) + -101098 | (21494 ^ 85657) + -73071) + _gen_crvr(v)

def _gen_f_str(f, s):
    l1lII1lIlI1I = s.encode() if isinstance(s, str) else s
    return _gen_crvr(f << (7636 ^ 57531) + -64876 | (26443 ^ 89766) + -80363) + _gen_crvr(len(l1lII1lIlI1I)) + l1lII1lIlI1I

def _gen_f_bytes(f, b):
    return _gen_crvr(f << (10538 ^ 44646) + -34633 | (88493 ^ 12183) + -95800) + _gen_crvr(len(b)) + b

def _gen_enaes(hex_data):
    if 52 * 52 + 18 < 0:
        llIll111l = b'\xb2\xe9I(?\xff07\xcd_\x85Z\x8apu\xf5'
    lIlll1II1III1 = b'4>!?DMF*4U+:T$.4'
    III1lIlI1 = b'tru1*eN!tIC.b}j~'
    I1lIll11Il1lII = AES.new(lIlll1II1III1, AES.MODE_CBC, III1lIlI1)
    return I1lIll11Il1lII.encrypt(pad(bytes.fromhex(hex_data), AES.block_size)).hex()

def _gen_encode_open_id(open_id):
    if 15 * 15 + 34 < 0:
        l11I1II11I11 = b'\xab\xaa&\xf2M\xfdo\x08\xee'
    l111I1lIll1 = [(28088 ^ 46362) + -55410, (83140 ^ 81271) + -31107, (17620 ^ 37460) + -54864, (7915 ^ 74223) + -81618, (55134 ^ 99627) + -86597, (37755 ^ 2228) + -39838, (38489 ^ 59237) + -28933, (34146 ^ 45955) + -14001, (17998 ^ 72276) + -89066, (76534 ^ 41509) + -100515, (52852 ^ 70672) + -121396, (90122 ^ 59668) + -100590, (51760 ^ 78014) + -129628, (44969 ^ 78616) + -105601, (68439 ^ 95614) + -32248, (66059 ^ 46447) + -112429, (97383 ^ 37308) + -126379, (62234 ^ 79026) + -116600, (69534 ^ 58573) + -125731, (82454 ^ 70990) + -22312, (26657 ^ 56552) + -46233, (49030 ^ 97020) + -116040, (61796 ^ 29803) + -34015, (44212 ^ 98113) + -119748, (37473 ^ 30363) + -58563, (50916 ^ 1555) + -49351, (61810 ^ 19587) + -48577, (41464 ^ 18560) + -59720, (21887 ^ 11104) + -32239, (83752 ^ 14296) + -94400, (23717 ^ 91155) + -80004, (7413 ^ 89074) + -83671]
    return ''.join((chr(ord(c) ^ l111I1lIll1[i % len(l111I1lIll1)]) for i, c in enumerate(open_id))).encode(bytes([(lIIl1ll1I ^ 171) - 29 & 255 for lIIl1ll1I in [34, 213, 58, 45, 32, 229]]).decode('utf-8'))

def _gen_majreg(nick, access_tok, open_id, pwd, host, ob):
    lIllIlII1l1I = f'https://{host}/MajorRegister'
    l1lIll1111lI1 = {(30569 ^ 78886) + -82766: nick, (21817 ^ 91621) + -78042: access_tok, (2196 ^ 31577) + -29642: open_id, (11718 ^ 93635) + -81920: (69653 ^ 77676) + 101983758, (33296 ^ 20592) + -53850: (85682 ^ 65690) + -20004, (14464 ^ 56782) + -58695: (94946 ^ 56051) + -108560, (71473 ^ 62072) + -124220: (17666 ^ 2200) + -19865, (86733 ^ 56982) + -101453: _gen_encode_open_id(open_id), (42098 ^ 94949) + -120456: bytes([(I1II1I1IllIll ^ 88) - 4 & 255 for I1II1I1IllIll in [52, 53]]).decode('utf-8'), (10229 ^ 77312) + -68069: (17531 ^ 79609) + -94848, (97353 ^ 2979) + -96214: GEN_GameVer, (9021 ^ 4871) + -12325: (38115 ^ 18699) + -56807, (65791 ^ 60970) + -126655: GEN_GgreBlob}
    I11IIlIIlII11l = b''
    for I1llll1lIl1l, llIIII1II1 in l1lIll1111lI1.items():
        if isinstance(llIIII1II1, int):
            I11IIlIIlII11l += _gen_f_vint(I1llll1lIl1l, llIIII1II1)
        elif isinstance(llIIII1II1, bytes):
            I11IIlIIlII11l += _gen_f_bytes(I1llll1lIl1l, llIIII1II1)
        else:
            I11IIlIIlII11l += _gen_f_str(I1llll1lIl1l, llIIII1II1)
    llIIll1IIlI = bytes.fromhex(_gen_enaes(I11IIlIIlII11l.hex()))
    for l11IIIlIl in (GEN_ReleaseVer,):
        l1l1lII1I1I = {bytes([(l1I1Il1lIIll ^ 71) - 24 & 255 for l1I1Il1lIIll in [42, 204, 58, 205, 2, 30, 56, 58, 193, 203]]).decode('utf-8'): GEN_UaUnity, bytes([(IIllIIIl111l ^ 234) - 38 & 255 for IIllIIIl111l in [141, 99, 99, 97, 124, 112]]).decode('utf-8'): bytes([(lIIllIIIl ^ 139) - 11 & 255 for lIIllIIIl in [190, 177, 190]]).decode('utf-8'), bytes([(IIlllIIIIIl ^ 44) - 23 & 255 for IIlllIIIIIl in [116, 86, 86, 80, 171, 167, 104, 112, 169, 86, 170, 87, 172, 169, 82]]).decode('utf-8'): bytes([(I11IIIlI1l1l11 ^ 106) - 36 & 255 for I11IIIlI1l1l11 in [226, 227, 224, 250, 239, 242, 227, 58, 46, 225, 244, 231, 254]]).decode('utf-8'), bytes([(l1IlI111IIlI1l ^ 129) - 11 & 255 for l1IlI111IIlI1l in [205, 1, 254, 242, 251, 252, 245, 4, 237, 254, 245, 251, 248]]).decode('utf-8'): bytes([(l1IIIlIl1 ^ 57) - 6 & 255 for l1IIIlIl1 in [113, 82, 94, 65, 82, 65]]).decode('utf-8'), bytes([(ll1II11II1Il ^ 107) - 20 & 255 for ll1II11II1Il in [7, 42, 48, 62]]).decode('utf-8'): bytes([(lI1I111l1lI1I1 ^ 126) - 24 & 255 for lI1I111l1lI1I1 in [240, 55, 70, 55]]).decode('utf-8'), bytes([(Il1l1lllII1I ^ 171) - 23 & 255 for Il1l1lllII1I in [196, 239, 245, 243, 239, 193, 198]]).decode('utf-8'): str(int(time.time())), bytes([(I1Ill1l1l ^ 176) - 37 & 255 for I1Ill1l1l in [199, 58, 33, 58, 54, 40, 58, 203, 58, 39, 40, 62, 36, 35]]).decode('utf-8'): l11IIIlIl, bytes([(l1111lIII11II ^ 95) - 13 & 255 for l1111lIII11II in [15, 35, 36, 222, 45, 36, 222, 101, 62, 217, 34, 45]]).decode('utf-8'): bytes([(l11lIIl1I ^ 128) - 8 & 255 for l11lIIl1I in [233, 248, 248, 244, 241, 235, 233, 252, 241, 247, 246, 183, 0, 181, 255, 255, 255, 181, 238, 247, 250, 245, 181, 253, 250, 244, 237, 246, 235, 247, 236, 237, 236]]).decode('utf-8'), bytes([(Ill1l1IIlIlI11 ^ 50) - 24 & 255 for Ill1l1IIlIlI11 in [66, 119, 95, 180, 179, 190, 163, 119, 92, 79, 184, 185, 179, 181, 180]]).decode('utf-8'): GEN_uVer, bytes([(ll11lllIll111I ^ 57) - 3 & 255 for ll11lllIll111I in [114, 75, 79, 78]]).decode('utf-8'): host, bytes([(llIlI1II11I ^ 165) - 23 & 255 for llIlI1II11I in [255, 35, 32, 32, 217, 223, 46, 37, 35, 32]]).decode('utf-8'): bytes([(Ill1IlII1I ^ 22) - 9 & 255 for Ill1IlII1I in [66, 120, 120, 111, 32, 92, 99, 100, 105, 120]]).decode('utf-8')}
        IlI11I1llI1 = requests.post(lIllIlII1l1I, headers=l1l1lII1I1I, data=llIIll1IIlI, verify=False, timeout=(52225 ^ 8725) + -60923)
        if IlI11I1llI1.status_code == (29311 ^ 82072) + -78367 or IlI11I1llI1.status_code not in ((64461 ^ 20024) + -46180, (67827 ^ 37664) + -104927):
            return IlI11I1llI1
    return IlI11I1llI1

def _gen_check_active(uid, pwd):
    try:
        l1Illl1III111l = requests.get(GEN_LoginDataApi, params={bytes([(llllIlI11lII ^ 170) - 26 & 255 for llllIlI11lII in [37, 41, 212]]).decode('utf-8'): uid, bytes([(III1ll1lIlI1I ^ 17) - 20 & 255 for III1ll1lIlI1I in [149, 100, 150, 150]]).decode('utf-8'): pwd}, timeout=(17933 ^ 37820) + -54685, verify=False)
        return l1Illl1III111l.json()
    except Exception:
        return {}

def _gen_save_account(uid, pwd):
    lll11l1lll = ACCOUNTS_FILE
    IlIIllllIl11I = []
    if os.path.exists(lll11l1lll):
        try:
            with open(lll11l1lll, bytes([(Il111IIll1I ^ 173) - 35 & 255 for Il111IIll1I in [56]]).decode('utf-8'), encoding=bytes([(Ill1111IIl ^ 178) - 16 & 255 for Ill1111IIl in [55, 54, 196, 143, 250]]).decode('utf-8')) as lIlIIlIIII:
                Il111Il1IIIll = json.load(lIlIIlIIII)
                if isinstance(Il111Il1IIIll, list):
                    IlIIllllIl11I = Il111Il1IIIll
        except Exception:
            IlIIllllIl11I = []
    for Illl1IlIlI11l in IlIIllllIl11I:
        if str(Illl1IlIlI11l.get(bytes([(IlIIll1I1IIl ^ 206) - 37 & 255 for IlIIll1I1IIl in [84, 64, 71]]).decode('utf-8'))) == str(uid):
            return
    IlIIllllIl11I.append({bytes([(IIIl1IIlI1l ^ 48) - 6 & 255 for IIIl1IIlI1l in [75, 95, 90]]).decode('utf-8'): str(uid), bytes([(IlIlll11II ^ 59) - 10 & 255 for IlIlll11II in [65, 80, 70, 70, 186, 66, 71, 85]]).decode('utf-8'): str(pwd)})
    try:
        with open(lll11l1lll, bytes([(lI1IIIII1 ^ 35) - 17 & 255 for lI1IIIII1 in [171]]).decode('utf-8'), encoding=bytes([(IIIIIll1I1111 ^ 237) - 19 & 255 for IIIIIll1I1111 in [101, 106, 148, 173, 166]]).decode('utf-8')) as lIlIIlIIII:
            json.dump(IlIIllllIl11I, lIlIIlIIII, indent=(71146 ^ 69364) + -6940)
    except Exception as e:
        print(f'  Save error: {e}')

def _gen_one_account(ver, ob, host):
    if 74 * 74 + 44 < 0:
        lII11IlIIll1ll = b'\x1b\x9ct\xf40\x81\xbb\xd9\xc6\xd0`\xa1@p\x1b'
    ll1I1Il1l1Il1, I111lI1l11lI11, IlII11ll11l = _gen_reg(ver)
    IlI1lI1ll, I11I1111II = _gen_accs(ll1I1Il1l1Il1, I111lI1l11lI11, ver)
    IIll111l1llll = ''.join(random.choices(string.ascii_lowercase + string.digits, k=(95384 ^ 97121) + -4085))
    l1I1I1II1Ill1 = GEN_NAME_PREFIX.strip().rstrip(bytes([(lII1II1Il11I1 ^ 86) - 36 & 255 for lII1II1Il11I1 in [213]]).decode('utf-8'))
    Il11IIllIll1I1 = [f'{l1I1I1II1Ill1}_{IIll111l1llll}', f'{l1I1I1II1Ill1}{IIll111l1llll}', f'vai_{IIll111l1llll}']
    l1llIllI1llI = False
    II1llIllI = Il11IIllIll1I1[-1]
    for I111lI11l1 in Il11IIllIll1I1:
        l1l1I111I = _gen_majreg(I111lI11l1, IlI1lI1ll, I11I1111II, I111lI1l11lI11, host, ob)
        if l1l1I111I.status_code == (13973 ^ 2659) + -15406:
            II1llIllI = I111lI11l1
            l1llIllI1llI = True
            break
        try:
            IlIIl11l1llI1l = l1l1I111I.text[:100]
        except Exception:
            IlIIl11l1llI1l = bytes([(llII11lIlI ^ 107) - 36 & 255 for llII11lIlI in [11, 249, 248, 47, 237, 248, 227, 246, 9]]).decode('utf-8')
        print(f"  MajReg    => {l1l1I111I.status_code} | {IlIIl11l1llI1l} | rejected: '{I111lI11l1}'")
        if bytes([(II1l1IIlllll ^ 189) - 23 & 255 for II1l1IIlllll in [230, 221, 212, 214, 205, 203, 216, 229, 217, 225]]).decode('utf-8') not in IlIIl11l1llI1l.upper():
            break
    return (ll1I1Il1l1Il1, I111lI1l11lI11, II1llIllI, l1llIllI1llI)

async def auto_generate_accounts(count=4):
    print_info(f'GEN: {count} accounts ({GEN_NAME_PREFIX}xxxx)')
    IlI1lI11lIl = asyncio.get_running_loop()
    try:
        ll1IIl1I1IIl, IlIIl1l1III1, I11I11lIIl = await IlI1lI11lIl.run_in_executor(None, _gen_veraddr)
    except Exception as e:
        print_error(f'version config fail: {e}')
        return (11242 ^ 84752) + -90362
    II1Il11lIl = (63948 ^ 33912) + -32180
    for IlI1IlIII1l in range(count):
        try:
            lI1IIlIlI1, IIll1IIIlIl1I, I1I1II1Il, IIlI1l1lll = await IlI1lI11lIl.run_in_executor(None, _gen_one_account, ll1IIl1I1IIl, IlIIl1l1III1, I11I11lIIl)
        except Exception as e:
            print_error(f'[{IlI1IlIII1l + ((10588 ^ 70056) + -80115)}/{count}] err: {e}')
            continue
        print_success(f'UID => {lI1IIlIlI1}')
        print_success(f'PASS => {IIll1IIIlIl1I}')
        I11111I11I1Il = await process_account_uid_pass(str(lI1IIlIlI1), str(IIll1IIIlIl1I))
        if I11111I11I1Il:
            II1Il11lIl += (11958 ^ 87399) + -97232
            _gen_save_account(str(lI1IIlIlI1), str(IIll1IIIlIl1I))
        else:
            print_error(f'[{IlI1IlIII1l + ((38015 ^ 20259) + -56155)}/{count}] login fail')
    print_success(f'GEN done: {II1Il11lIl}/{count} saved')
    return II1Il11lIl
_FILE_WRITE_LOCK = threading.Lock()
_IS_LOW_CORE_ENV = (os.cpu_count() or (79001 ^ 62027) + -116432) <= (4589 ^ 97488) + -93499 or os.path.exists(bytes([(I1IllII11 ^ 51) - 19 & 255 for I1IllII11 in [113, 68, 71, 180, 71, 113, 68, 71, 180, 71, 113, 69, 177, 179, 114, 180, 75, 182, 179, 187, 184]]).decode('utf-8'))

def _atomic_write_json_sync(path: str, payload_str: str) -> None:
    if 69 * 69 + 39 < 0:
        IIl1l1l11IlI11 = b'\x18\xf3\x184\x1407\xc5\xb8\x82v\xa3\xf3\xe7\x1b\xab'
    with _FILE_WRITE_LOCK:
        try:
            lllIIIl1I = path + bytes([(I11IIllIIlI1I ^ 151) - 39 & 255 for I11IIllIIlI1I in [194, 12, 3, 0]]).decode('utf-8')
            with open(lllIIIl1I, bytes([(II1IIlllIIl1l1 ^ 40) - 11 & 255 for II1IIlllIIl1l1 in [170]]).decode('utf-8'), encoding=bytes([(I1Il11IllI1l ^ 133) - 22 & 255 for I1Il11IllI1l in [14, 15, 249, 198, 203]]).decode('utf-8')) as IIIIlll11I1l1:
                IIIIlll11I1l1.write(payload_str)
            os.replace(lllIIIl1I, path)
        except Exception:
            pass

def _bg_write_json(path: str, data: Any, indent=None, default=None) -> None:
    if 17 * 17 + 74 < 0:
        ll1Il1Il1 = b'\xa3EO\x89\xa1\ne\x00dd"B\x7f\xcd'
    try:
        if indent is not None:
            l1l11lIIllll = json.dumps(data, indent=indent, default=default)
        else:
            l1l11lIIllll = json.dumps(data, separators=(bytes([(llllI1Illl11I ^ 196) - 10 & 255 for llllI1Illl11I in [242]]).decode('utf-8'), bytes([(lll1IllIl1 ^ 182) - 18 & 255 for lll1IllIl1 in [250]]).decode('utf-8')), default=default)
        threading.Thread(target=_atomic_write_json_sync, args=(path, l1l11lIIllll), daemon=True).start()
    except Exception:
        pass

def _load_glory() -> int:
    if 73 * 73 + 77 < 0:
        I1lI111I1111l = b'+\x1c\x8a\x8f\xae\x90w\xd8\x9ac'
    try:
        with open(GLORY_FILE, bytes([(II1l1I1llllI ^ 26) - 17 & 255 for II1l1I1llllI in [153]]).decode('utf-8'), encoding=bytes([(I1III1I11II1 ^ 154) - 16 & 255 for I1III1I11II1 in [31, 30, 236, 167, 210]]).decode('utf-8')) as I1IlIIIlll1I:
            return int(json.load(I1IlIIIlll1I).get(bytes([(I1Ill11ll ^ 237) - 32 & 255 for I1Ill11ll in [106, 97, 98, 127, 116]]).decode('utf-8'), (39861 ^ 28673) + -60340))
    except Exception:
        return (3568 ^ 58240) + -61040

def _save_glory(n: int) -> None:
    _bg_write_json(GLORY_FILE, {bytes([(l11lll111I ^ 179) - 17 & 255 for l11lll111I in [203, 206, 51, 48, 57]]).decode('utf-8'): n, bytes([(I1lIlllllI ^ 201) - 34 & 255 for I1lIlllllI in [94, 91, 79, 74, 95, 78, 79, 72, 74, 95]]).decode('utf-8'): datetime.now().isoformat()})
GLORY_COUNT = _load_glory()
_glory_lock = asyncio.Lock()

async def add_glory(n: int=1) -> int:
    if 27 * 27 + 30 < 0:
        II11l11l1lIll = b'\x98\xcf\xad\xccK\xd4&\xc0\xd0=/\x8b\xd0\xc0'
    global GLORY_COUNT
    async with _glory_lock:
        GLORY_COUNT = GLORY_COUNT + n
        _save_glory(GLORY_COUNT)
        IIl111Ill = GLORY_COUNT
    print_success(f'GLORY +{n} => TOTAL: {IIl111Ill}')
    return IIl111Ill
_DEVICES_MEMORY_CACHE: Dict[str, dict] = {}
_DEVICES_CACHE_LOADED = False

def _load_devices_cache_once():
    if 58 * 58 + 49 < 0:
        IIIl111lIlII1l = b'\xa3\x82B\x0f\xfb\xff\xd8\x01ieK\xc6\x911'
    global _DEVICES_MEMORY_CACHE, _DEVICES_CACHE_LOADED
    if _DEVICES_CACHE_LOADED:
        return
    if os.path.exists(DEVICES_FILE):
        try:
            with open(DEVICES_FILE, bytes([(Il1lIlIlIIl11l ^ 165) - 27 & 255 for Il1lIlIlIIl11l in [40]]).decode('utf-8'), encoding=bytes([(l1lIII11llI1 ^ 158) - 20 & 255 for l1lIII11llI1 in [23, 22, 228, 223, 210]]).decode('utf-8')) as llIlI11I1IIl:
                Il11lIIl1 = json.load(llIlI11I1IIl)
                if isinstance(Il11lIIl1, dict):
                    _DEVICES_MEMORY_CACHE = Il11lIIl1
        except Exception:
            _DEVICES_MEMORY_CACHE = {}
    _DEVICES_CACHE_LOADED = True

def get_device_for_account(account_identifier):
    if 87 * 87 + 77 < 0:
        l11l11lIl11 = b'\xb7t\xe91\xe4\xdf\xfeS\xa3\xa2\xb3'
    _load_devices_cache_once()
    lll1l1II1llII = str(account_identifier)
    if lll1l1II1llII in _DEVICES_MEMORY_CACHE and isinstance(_DEVICES_MEMORY_CACHE[lll1l1II1llII], dict):
        return _DEVICES_MEMORY_CACHE[lll1l1II1llII]
    I1l1l1III1 = [(bytes([(lIIll1l11Il1l ^ 99) - 21 & 255 for lIIll1l11Il1l in [11, 21, 225, 235, 233, 224, 31]]).decode('utf-8'), bytes([(IIlIllI11IIll ^ 233) - 33 & 255 for IIlIllI11IIll in [157, 135, 167, 143, 187, 189, 191, 142]]).decode('utf-8'), bytes([(Il111IlIll ^ 178) - 26 & 255 for Il111IlIll in [213, 201, 52, 49, 245, 211, 253, 254]]).decode('utf-8'), bytes([(lIlIl1II11l1I1 ^ 208) - 13 & 255 for lIlIl1II11l1I1 in [158, 171, 161, 175, 172, 166, 161, 253, 140, 176, 253, 238, 145, 253, 236, 253, 158, 141, 134, 234, 144, 145, 253, 229, 178, 141, 238, 158, 235, 239, 144, 238, 237, 237, 146, 235, 237, 237, 148, 236, 130, 238, 144, 146, 131, 181, 181, 176, 130, 130, 183, 130, 239, 230]]).decode('utf-8'), (30586 ^ 16396) + -12526, (91967 ^ 68336) + -27361, bytes([(llIl1ll1lI ^ 119) - 25 & 255 for llIl1ll1lI in [59, 59, 38]]).decode('utf-8'), (42974 ^ 16832) + -55208, bytes([(I111lIlIlI11I ^ 87) - 8 & 255 for I111lIlIlI11I in [30, 13, 2, 41, 104, 127, 9, 25, 15, 41, 108, 127, 1, 26, 0, 1, 127, 211, 127, 109, 111, 111, 109, 127, 211, 127, 23]]).decode('utf-8'))]
    lI1llIllIIl, IllllIl1l, IIIlIl1l1ll, ll111lI1l, llIll1lll, Illll1llII, lIlIllIll1Il, IlII1lII1ll1, II1lIl1lIl11I1 = random.choice(I1l1l1III1)
    Il1lIIIlll11 = {bytes([(I11lI1II1IllI ^ 172) - 24 & 255 for I11lI1II1IllI in [33, 42, 45, 37, 33, 209, 219, 208, 209, 34, 45, 215, 209, 219, 45, 208]]).decode('utf-8'): f'Google|{uuid.uuid4()}', bytes([(IIl11l1Il ^ 168) - 37 & 255 for IIl11l1Il in [47, 63, 46, 59, 33]]).decode('utf-8'): lI1llIllIIl, bytes([(lllIll1lI1I ^ 212) - 9 & 255 for lllIll1lI1I in [162, 172, 185, 186, 161]]).decode('utf-8'): IllllIl1l, bytes([(I1IIlI11111 ^ 34) - 35 & 255 for I1IIlI11111 in [168, 177, 186, 160, 183, 170, 179, 165, 170, 183, 170, 183]]).decode('utf-8'): IIIlIl1l1ll, bytes([(lIIIl1II11I1 ^ 30) - 23 & 255 for lIIIl1II11I1 in [148, 142, 148, 149, 98, 154, 104, 148, 152, 99, 149, 144, 102, 151, 98]]).decode('utf-8'): ll111lI1l, bytes([(llllI1II1I ^ 125) - 4 & 255 for llllI1II1I in [10, 26, 11, 20, 20, 15, 30, 6, 16, 21, 5, 17]]).decode('utf-8'): llIll1lll, bytes([(IIll11lIIIl11 ^ 209) - 16 & 255 for IIll11lIIIl11 in [82, 162, 83, 164, 164, 175, 190, 169, 164, 168, 166, 169, 85]]).decode('utf-8'): Illll1llII, bytes([(l1llII11IlI1 ^ 19) - 31 & 255 for l1llII11IlI1 in [129, 145, 130, 151, 151, 158, 109, 144, 156, 155]]).decode('utf-8'): lIlIllIll1Il, bytes([(l11Il11I1l1ll1 ^ 154) - 6 & 255 for l11Il11I1l1ll1 in [233, 241, 233, 239, 226, 229]]).decode('utf-8'): IlII1lII1ll1, bytes([(Il1111III1l ^ 65) - 31 & 255 for Il1111III1l in [206, 208, 207, 195, 197, 211, 211, 207, 208, 63, 194, 197, 210, 193, 201, 202, 211]]).decode('utf-8'): II1lIl1lIl11I1, bytes([(II1llll1lIIII ^ 95) - 41 & 255 for II1llll1lIIII in [211, 202, 205, 209, 200, 194, 215, 205, 198]]).decode('utf-8'): random.choice([f'103.{random.randint((65071 ^ 23782) + -41669, (29513 ^ 3656) + -31986)}.{random.randint((41480 ^ 59921) + -18457, (1736 ^ 77460) + -75613)}.{random.randint((81706 ^ 90552) + -24209, (12018 ^ 88629) + -95177)}', f'27.{random.randint((50949 ^ 55740) + -7742, (3116 ^ 7922) + -4683)}.{random.randint((37449 ^ 65727) + -103158, (97934 ^ 14604) + -83587)}.{random.randint((36726 ^ 61238) + -24639, (14826 ^ 8906) + -6690)}', f'202.{random.randint((54984 ^ 66819) + -119621, (21680 ^ 99711) + -119107)}.{random.randint((13946 ^ 32020) + -19310, (52403 ^ 22912) + -37940)}.{random.randint((54898 ^ 89252) + -101077, (91508 ^ 98273) + -6551)}', f'110.{random.randint((36553 ^ 65297) + -28912, (55509 ^ 56636) + -1278)}.{random.randint((2531 ^ 38120) + -40203, (83678 ^ 57608) + -108247)}.{random.randint((35657 ^ 61261) + -25603, (23932 ^ 15510) + -24812)}'])}
    _DEVICES_MEMORY_CACHE[lll1l1II1llII] = Il1lIIIlll11
    _bg_write_json(DEVICES_FILE, dict(_DEVICES_MEMORY_CACHE), indent=(9191 ^ 8517) + -672)
    return Il1lIIIlll11
_DNS_CACHE: Dict[str, Tuple[str, float]] = {}
_DNS_CACHE_TTL = 300.0

def _make_ipv4_http_client() -> httpx.AsyncClient:
    lIlIllIIll11l = httpx.Limits(max_connections=(74747 ^ 17425) + -91988, max_keepalive_connections=(84857 ^ 38429) + -122152)
    try:
        IIIIIl1I1IIll = httpx.AsyncHTTPTransport(verify=False, local_address=bytes([(Il11lI11I ^ 127) - 34 & 255 for Il11lI11I in [45, 47, 45, 47, 45, 47, 45]]).decode('utf-8'), retries=(16529 ^ 73758) + -90254)
        return httpx.AsyncClient(verify=False, timeout=10.0, limits=lIlIllIIll11l, transport=IIIIIl1I1IIll)
    except Exception:
        return httpx.AsyncClient(verify=False, timeout=10.0, limits=lIlIllIIll11l)
client = _make_ipv4_http_client()

async def resolve_host_cloudflare(hostname, fallback_tcp: bool=False):
    if 20 * 20 + 36 < 0:
        IllIIII11Il = b'\xe9s\xa7\xd5R%Q\t9q8\xfcm\xce\x83\x12|\x1e'
    if not hostname:
        return hostname
    IIIII1Illll1lI = str(hostname).strip()
    IIll1lIlI = IIIII1Illll1lI.split(bytes([(Il1lIIl1lII1 ^ 228) - 9 & 255 for Il1lIIl1lII1 in [211]]).decode('utf-8'))
    if len(IIll1lIlI) == (26470 ^ 24453) + -14559 and all((p.isdigit() and (56005 ^ 65614) + -121483 <= int(p) <= (25325 ^ 32202) + -7720 for p in IIll1lIlI)):
        return IIIII1Illll1lI
    lIlII11lll1I = time.time()
    IlIl1llll1lIl1 = _DNS_CACHE.get(IIIII1Illll1lI)
    if IlIl1llll1lIl1 and lIlII11lll1I < IlIl1llll1lIl1[1]:
        return IlIl1llll1lIl1[0]
    try:
        I1ll1llIlIII11 = asyncio.get_running_loop()
        IIl1lI1IIlll = await asyncio.wait_for(I1ll1llIlIII11.getaddrinfo(IIIII1Illll1lI, None, family=socket.AF_INET), timeout=2.0)
        if IIl1lI1IIlll:
            lII11III1 = IIl1lI1IIlll[0][4][0]
            _DNS_CACHE[IIIII1Illll1lI] = (lII11III1, lIlII11lll1I + _DNS_CACHE_TTL)
            return lII11III1
    except Exception:
        pass
    for II1l1lll1111, IllII1ll11Illl in ((f'https://1.1.1.1/dns-query?name={IIIII1Illll1lI}&type=A', {bytes([(I1ll11II1Ill1I ^ 225) - 13 & 255 for I1ll11II1Ill1I in [143, 145, 145, 147, 156, 96]]).decode('utf-8'): bytes([(llll1ll1Illl ^ 143) - 14 & 255 for llll1ll1Illl in [224, 241, 241, 245, 248, 254, 224, 13, 248, 242, 243, 178, 253, 243, 14, 180, 247, 14, 242, 243]]).decode('utf-8'), bytes([(lI1l1l1IIllII ^ 41) - 22 & 255 for lI1l1l1IIllII in [119, 172, 160, 163]]).decode('utf-8'): bytes([(lII1IIIllII ^ 51) - 32 & 255 for lII1IIIllII in [176, 191, 188, 166, 183, 181, 191, 178, 161, 182, 126, 183, 189, 160, 125, 176, 188, 190]]).decode('utf-8')}), (f'https://8.8.8.8/resolve?name={IIIII1Illll1lI}&type=A', {bytes([(I1lI1l1ll1 ^ 219) - 18 & 255 for I1lI1l1ll1 in [168, 174, 174, 172, 89, 93]]).decode('utf-8'): bytes([(llIII1111 ^ 219) - 14 & 255 for llIII1111 in [180, 165, 165, 161, 172, 170, 180, 89, 172, 166, 167, 230, 163, 90, 166, 167]]).decode('utf-8')})):
        try:
            IIlIlI1I1II1I1 = await client.get(II1l1lll1111, headers=IllII1ll11Illl, timeout=2.5)
            if IIlIlI1I1II1I1.status_code == (7813 ^ 6396) + -1457:
                l1IlIIl1l1Il11 = IIlIlI1I1II1I1.json().get(bytes([(l111lllIlIII ^ 138) - 33 & 255 for l111lllIlIII in [232, 5, 30, 18, 12, 25]]).decode('utf-8')) or []
                I1lIl1l111I = [a['data'] for a in l1IlIIl1l1Il11 if a.get(bytes([(lIIl1I1I11 ^ 31) - 26 & 255 for lIIl1I1I11 in [145, 140, 149, 96]]).decode('utf-8')) == (56055 ^ 32244) + -42754 and a.get(bytes([(lllIIIIIl1l ^ 209) - 41 & 255 for lllIIIIIl1l in [92, 91, 76, 91]]).decode('utf-8'))]
                if I1lIl1l111I:
                    lII11III1 = I1lIl1l111I[0]
                    _DNS_CACHE[IIIII1Illll1lI] = (lII11III1, lIlII11lll1I + _DNS_CACHE_TTL)
                    return lII11III1
        except Exception:
            pass
    return bytes([(IIl1llI1l ^ 42) - 32 & 255 for IIl1llI1l in [120, 122, 120, 100, 114, 123, 100, 123, 122, 124, 100, 115, 126]]).decode('utf-8') if fallback_tcp else IIIII1Illll1lI

def optimize_tcp_socket(sock):
    if 23 * 23 + 60 < 0:
        IIlII11lI = b'\xd6\x9a>k\xc6\xef<jJ\x07\x05\xda\x83\xda\xab\xed'
    try:
        sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, (39653 ^ 1977) + -40283)
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_KEEPALIVE, (7731 ^ 75577) + -80137)
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, (38881 ^ 47730) + 53869)
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_SNDBUF, (49888 ^ 82384) + -33584)
    except Exception:
        pass

def optimize_udp_socket(sock):
    if 23 * 23 + 89 < 0:
        lI11l11111111I = b'\x80\xab-\xdb\xfb\x8d\x92\xa8\x85\xd7\x1f\x18<\xe2'
    try:
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, (77792 ^ 22608) + 165968)
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_SNDBUF, (82006 ^ 49032) + 131106)
    except Exception:
        pass
headers = {bytes([(I1ll1llIl ^ 207) - 3 & 255 for I1ll1llIl in [151, 185, 167, 186, 255, 139, 165, 167, 190, 184]]).decode('utf-8'): bytes([(II1l111I11l111 ^ 152) - 9 & 255 for II1l111I11l111 in [198, 239, 234, 229, 26, 193, 237, 242, 26, 246, 227, 160, 163, 161, 162, 217, 175, 165, 175, 162, 163, 247, 162, 177, 169, 198, 239, 234, 229, 26, 248, 246, 243, 195, 246, 226, 230, 246, 228, 229, 160, 162, 175, 161, 173, 177, 237, 234, 243, 244, 230, 227, 237, 160, 217, 175, 166, 175, 161, 174, 213, 214, 199, 170]]).decode('utf-8'), bytes([(lII111l1I11lI1 ^ 159) - 39 & 255 for lII111l1I11lI1 in [247, 21, 21, 19, 8, 4]]).decode('utf-8'): bytes([(l1lllI1l1 ^ 92) - 41 & 255 for l1lllI1l1 in [15, 4, 15]]).decode('utf-8'), bytes([(llI111l1I1I ^ 61) - 27 & 255 for llI111l1I1I in [97, 67, 67, 189, 182, 178, 117, 93, 180, 67, 183, 66, 185, 180, 191]]).decode('utf-8'): bytes([(IIIIlll11 ^ 227) - 41 & 255 for IIIIlll11 in [110, 109, 108, 118, 105, 126, 109, 182, 170, 115, 64, 113, 122]]).decode('utf-8'), bytes([(I1I1I1II1I1 ^ 101) - 18 & 255 for I1I1I1II1I1 in [48, 228, 229, 227, 18, 229, 227, 90, 3, 238, 231, 18]]).decode('utf-8'): bytes([(lIllII111 ^ 181) - 36 & 255 for lIllII111 in [48, 33, 33, 37, 56, 50, 48, 45, 56, 38, 39, 230, 41, 228, 46, 46, 46, 228, 63, 38, 35, 36, 228, 44, 35, 37, 60, 39, 50, 38, 61, 60, 61]]).decode('utf-8'), bytes([(I1Il1I1I1l1Ill ^ 123) - 33 & 255 for I1Il1I1I1l1Ill in [2, 53, 13, 244, 241, 238, 225, 53, 12, 253, 232, 239, 241, 235, 244]]).decode('utf-8'): bytes([(I1lllllI1l1 ^ 66) - 25 & 255 for I1lllllI1l1 in [9, 11, 8, 19, 5, 15, 5, 8, 9, 61, 8]]).decode('utf-8'), bytes([(II1lIlIlI11I ^ 53) - 29 & 255 for II1lIlIlI11I in [64, 127, 81, 107, 127, 69, 70]]).decode('utf-8'): bytes([(l1IlII11I1I ^ 200) - 35 & 255 for l1IlII11I1I in [156, 146, 148, 156, 147, 145, 156, 155, 157, 148]]).decode('utf-8'), bytes([(lIIIlIlI1I1l1 ^ 91) - 18 & 255 for lIIIlIlI1I1l1 in [49, 100, 2, 8]]).decode('utf-8'): bytes([(ll11IlIlIll ^ 201) - 30 & 255 for ll11IlIlIll in [93, 134, 247, 134]]).decode('utf-8'), bytes([(IIlllII11 ^ 33) - 32 & 255 for IIlllII11 in [83, 164, 173, 164, 160, 178, 164, 87, 164, 179, 178, 168, 174, 175]]).decode('utf-8'): bytes([(I1l1Il11lIl ^ 118) - 32 & 255 for I1l1Il11lIl in [25, 20, 35, 32]]).decode('utf-8')}
AES_KEY = b'4>!?DMF*4U+:T$.4'
AES_IV = b'tru1*eN!tIC.b}j~'
CRC7_TABLE = bytes([(42935 ^ 23277) + -64858, (40842 ^ 30167) + -59988, (72295 ^ 92659) + -29570, (5922 ^ 66162) + -70965, (5025 ^ 62875) + -58902, (6995 ^ 70095) + -68207, (83930 ^ 58660) + -107208, (23458 ^ 82829) + -71664, (51339 ^ 60345) + -8938, (34210 ^ 23947) + -55272, (64243 ^ 40468) + -25741, (53046 ^ 53271) + -7886, (58000 ^ 81681) + -122133, (86568 ^ 64181) + -108600, (97379 ^ 31314) + -66995, (86348 ^ 13226) + -90735, (95928 ^ 58204) + -103883, (28825 ^ 82007) + -78014, (57434 ^ 53152) + -12271, (72384 ^ 86378) + -19368, (36772 ^ 51940) + -17667, (89582 ^ 20803) + -68729, (93386 ^ 76453) + -17984, (60016 ^ 53733) + -15215, (2017 ^ 91065) + -91143, (34851 ^ 69970) + -104729, (52531 ^ 74308) + -126772, (33225 ^ 57259) + -24088, (27001 ^ 44901) + -50599, (52334 ^ 33290) + -19944, (76967 ^ 17668) + -92476, (67613 ^ 83747) + -20176, (30256 ^ 79663) + -82157, (20626 ^ 48555) + -60670, (93364 ^ 43495) + -116019, (9147 ^ 22591) + -31579, (52683 ^ 7833) + -54076, (9726 ^ 56474) + -63813, (31762 ^ 53684) + -44450, (14293 ^ 83483) + -94657, (41054 ^ 49608) + -24860, (61576 ^ 8113) + -61126, (85373 ^ 69436) + -16857, (56078 ^ 70946) + -118219, (40013 ^ 9956) + -47691, (86438 ^ 24524) + -69139, (75567 ^ 85049) + -27338, (8030 ^ 81575) + -74164, (80146 ^ 59227) + -122398, (27502 ^ 9055) + -18447, (17505 ^ 75364) + -90572, (92129 ^ 21090) + -79187, (9356 ^ 96806) + -89755, (3822 ^ 17713) + -19417, (23012 ^ 16768) + -6215, (15551 ^ 33289) + -48802, (98808 ^ 98223) + -65012, (87055 ^ 5018) + -83755, (40342 ^ 33347) + -8036, (1527 ^ 7498) + -6213, (11246 ^ 75329) + -68968, (71923 ^ 16752) + -88373, (74825 ^ 77898) + -5038, (59547 ^ 85804) + -108379, (37342 ^ 35091) + -6249, (9082 ^ 36239) + -44680, (51855 ^ 80911) + -128522, (25537 ^ 92541) + -68157, (9969 ^ 9109) + -1316, (92919 ^ 67152) + -27742, (24846 ^ 88807) + -80791, (19546 ^ 37411) + -56862, (80827 ^ 38691) + -109676, (42275 ^ 24247) + -64367, (85425 ^ 82849) + -3538, (39017 ^ 59428) + -28694, (97068 ^ 11764) + -87760, (7599 ^ 93620) + -94234, (32218 ^ 51229) + -46509, (72368 ^ 60964) + -128129, (70260 ^ 54595) + -116410, (55525 ^ 77674) + -128795, (88724 ^ 5227) + -85648, (60696 ^ 97018) + -104316, (23754 ^ 86751) + -69052, (32596 ^ 44885) + -53169, (15615 ^ 21610) + -26698, (24432 ^ 13113) + -27655, (37171 ^ 89596) + -117914, (44960 ^ 21922) + -63942, (78443 ^ 27074) + -88962, (60342 ^ 44010) + -16430, (84792 ^ 15759) + -95910, (76964 ^ 14037) + -72281, (78340 ^ 11678) + -73623, (19639 ^ 7211) + -20626, (48564 ^ 40195) + -8289, (37024 ^ 29448) + -58185, (16421 ^ 8882) + -25171, (97676 ^ 62618) + -100553, (79397 ^ 86340) + -26351, (96851 ^ 65938) + -31558, (65322 ^ 94796) + -101638, (91689 ^ 88157) + -15883, (91695 ^ 11076) + -85325, (41346 ^ 3705) + -45028, (46813 ^ 58473) + -21160, (32799 ^ 62495) + -29691, (57683 ^ 66702) + -124323, (21986 ^ 27035) + -15430, (53479 ^ 8585) + -61766, (78120 ^ 45186) + -98697, (20623 ^ 99729) + -120015, (55901 ^ 12743) + -60244, (3046 ^ 77346) + -75111, (5802 ^ 58387) + -62053, (71476 ^ 28712) + -91825, (76340 ^ 47836) + -102534, (11714 ^ 12676) + -7117, (34657 ^ 69251) + -100722, (72617 ^ 19291) + -86251, (64931 ^ 75299) + -121714, (60181 ^ 86472) + -113352, (28647 ^ 4842) + -31985, (84953 ^ 39944) + -120750, (53612 ^ 55739) + -2221, (69968 ^ 13647) + -74734, (43208 ^ 77659) + -100187, (82475 ^ 54182) + -102732, (43694 ^ 54116) + -31106, (67976 ^ 75535) + -11828, (20075 ^ 35692) + -50349, (26699 ^ 64541) + -37873, (52621 ^ 86982) + -105951, (42661 ^ 36739) + -10415, (77094 ^ 8595) + -68663, (32982 ^ 6794) + -39507, (75272 ^ 31636) + -89500, (97365 ^ 17720) + -80210, (36529 ^ 26702) + -59117, (43032 ^ 93149) + -115608, (65413 ^ 31633) + -33776, (11054 ^ 76062) + -66033, (21125 ^ 27355) + -14376, (76427 ^ 39497) + -110698, (13608 ^ 60715) + -55218, (53726 ^ 54030) + -646, (87016 ^ 16534) + -70459, (11529 ^ 65400) + -53749, (40702 ^ 34431) + -6156, (66893 ^ 3918) + -67989, (93318 ^ 12038) + -82713, (84256 ^ 23815) + -70679, (49997 ^ 89505) + -106195, (1171 ^ 67027) + -65854, (97245 ^ 17384) + -79914, (50086 ^ 85544) + -101722, (90256 ^ 29512) + -70555, (30566 ^ 52699) + -47767, (27208 ^ 80805) + -86462, (26081 ^ 45127) + -54579, (19113 ^ 51113) + -35974, (31802 ^ 29992) + -2225, (84443 ^ 21458) + -72097, (31670 ^ 25923) + -7838, (21797 ^ 59445) + -48306, (25146 ^ 96730) + -72603, (22352 ^ 86561) + -66853, (77637 ^ 16881) + -93817, (25290 ^ 97160) + -71952, (18036 ^ 4745) + -21716, (54633 ^ 27378) + -49019, (30520 ^ 8900) + -21981, (48176 ^ 22207) + -60025, (69188 ^ 43267) + -108346, (8261 ^ 57515) + -49386, (45457 ^ 66242) + -111337, (18896 ^ 28766) + -14635, (60147 ^ 40792) + -30003, (60769 ^ 85240) + -106792, (91653 ^ 41072) + -116263, (12788 ^ 89631) + -94116, (46904 ^ 99108) + -78784, (29052 ^ 47090) + -50745, (52914 ^ 20950) + -40770, (8462 ^ 45856) + -37379, (5681 ^ 4038) + -6599, (7361 ^ 23793) + -16375, (21228 ^ 34634) + -54688, (1115 ^ 28921) + -29843, (9471 ^ 72485) + -81862, (19302 ^ 98041) + -79234, (32059 ^ 64701) + -33121, (60518 ^ 96571) + -103729, (47763 ^ 60667) + -22065, (30036 ^ 99948) + -127738, (81797 ^ 26851) + -87909, (56549 ^ 13570) + -59871, (58932 ^ 3945) + -59722, (14059 ^ 82812) + -95613, (56004 ^ 12776) + -60095, (99493 ^ 86156) + -54213, (10091 ^ 11909) + -2415, (36959 ^ 27899) + -64558, (57366 ^ 94913) + -103054, (14418 ^ 68032) + -78162, (53116 ^ 12190) + -57479, (6911 ^ 34365) + -40048, (62612 ^ 25079) + -38183, (26549 ^ 21260) + -13444, (6632 ^ 14632) + -8338, (69235 ^ 41835) + -109809, (62359 ^ 63944) + -2631, (34079 ^ 29980) + -61426, (96164 ^ 78347) + -17829, (47892 ^ 23120) + -57665, (6669 ^ 52466) + -54923, (94592 ^ 96493) + -2288, (21271 ^ 45890) + -57327, (24912 ^ 31853) + -7374, (30633 ^ 15166) + -19527, (30331 ^ 29820) + -430, (39364 ^ 78403) + -109381, (3773 ^ 27900) + -25078, (65668 ^ 14910) + -80547, (64121 ^ 86386) + -109293, (55094 ^ 63355) + -8264, (60390 ^ 53687) + -14917, (8446 ^ 43978) + -35585, (20163 ^ 50830) + -34835, (1689 ^ 71294) + -69830, (30274 ^ 49329) + -46795, (75066 ^ 86434) + -29753, (63979 ^ 44198) + -21751, (62473 ^ 87634) + -107022, (28928 ^ 77997) + -82281, (37684 ^ 94919) + -123256, (9010 ^ 58694) + -50690, (44847 ^ 59143) + -18367, (62038 ^ 33173) + -29539, (68695 ^ 81315) + -12774, (73719 ^ 97759) + -25121, (5826 ^ 12920) + -9374, (10860 ^ 5546) + -16305, (19841 ^ 47981) + -63170, (37686 ^ 31253) + -59648, (20597 ^ 82905) + -70516, (68360 ^ 42745) + -110016, (55127 ^ 36995) + -18318, (78165 ^ 28441) + -89597, (40853 ^ 76192) + -112097, (23667 ^ 70389) + -85545, (3457 ^ 46935) + -47732, (18615 ^ 88014) + -73486, (46217 ^ 87569) + -123432, (64415 ^ 2305) + -61989])
_DELTA = 2654435769
_ROUNDS = (90401 ^ 55024) + -112577
_FIELD_SIZES = {(57785 ^ 56190) + -15047: (93980 ^ 11225) + -83140, (98521 ^ 1954) + -100218: (51633 ^ 7240) + -54775, (28973 ^ 71447) + -91704: (35304 ^ 46954) + -16000, (13442 ^ 32643) + -19198: (23191 ^ 15889) + -25733, (87877 ^ 97529) + -11192: (16964 ^ 44568) + -60506}
_FIELD_NAMES = {(25927 ^ 24203) + -15308: bytes([(l1llI11lll1II ^ 192) - 36 & 255 for l1llI11lll1II in [87, 73, 82, 72, 179, 84, 88, 77, 83, 82]]).decode('utf-8'), (7335 ^ 11237) + -14145: bytes([(I1lll1ll1 ^ 32) - 4 & 255 for I1lll1ll1 in [71, 81, 72]]).decode('utf-8'), (41432 ^ 47464) + -6318: bytes([(IIlIlI1lI11 ^ 93) - 9 & 255 for IIlIlI1lI11 in [37, 38, 48, 51, 38, 15, 48]]).decode('utf-8'), (29199 ^ 23240) + -10436: bytes([(Il11ll111 ^ 231) - 8 & 255 for Il11ll111 in [137, 147, 142, 136, 156]]).decode('utf-8'), (81309 ^ 10392) + -70913: bytes([(lIl1lIlI1IlII1 ^ 235) - 37 & 255 for lIl1lIlI1IlII1 in [122, 97, 120, 103, 114, 102]]).decode('utf-8')}

class Colors:
    GREEN = bytes([(III11l1l1 ^ 151) - 25 & 255 for III11l1l1 in [163, 227, 197, 220, 17]]).decode('utf-8')
    FAIL = bytes([(l111l1I11I1I1 ^ 41) - 34 & 255 for l111l1I11I1I1 in [20, 84, 114, 122, 166]]).decode('utf-8')
    WARNING = bytes([(ll1lI111l ^ 116) - 4 & 255 for ll1lI111l in [107, 43, 73, 67, 5]]).decode('utf-8')
    CYAN = bytes([(llIllIl111 ^ 207) - 41 & 255 for llIllIl111 in [139, 75, 173, 144, 89]]).decode('utf-8')
    MAGENTA = bytes([(IlIIl1IlII1lIl ^ 118) - 16 & 255 for IlIIl1IlII1lIl in [93, 29, 63, 51, 11]]).decode('utf-8')
    WHITE = bytes([(II1l1l111l1Il ^ 183) - 13 & 255 for II1l1l111l1Il in [159, 223, 241, 243, 205]]).decode('utf-8')
    HEADER = bytes([(ll11IIIlIIl ^ 60) - 37 & 255 for ll11IIIlIIl in [124, 188, 98, 102, 174]]).decode('utf-8')
    ENDC = bytes([(lI11IIl1llI ^ 136) - 26 & 255 for lI11IIl1llI in [189, 253, 194, 15]]).decode('utf-8')
    RESET = bytes([(ll1l111I1IlIII ^ 32) - 20 & 255 for ll1l111I1IlIII in [15, 79, 100, 161]]).decode('utf-8')

def _pb(tag, t, color=Colors.WHITE):
    if 14 * 14 + 36 < 0:
        l11IIll11II = b'w3q\xe0=6=\x9c\xbaG'
    try:
        if not isinstance(bot_state, _StubState) or getattr(bot_state, bytes([(I11lllIIIl ^ 134) - 26 & 255 for I11lllIIIl in [255, 5, 11, 255, 11, 4, 253, 10, 248, 255, 11, 8, 253, 8, 249]]).decode('utf-8'), False):
            return
        IIIIlIIlIll = datetime.now().strftime(bytes([(lIIl11llII11 ^ 109) - 22 & 255 for lIIl11llII11 in [86, 51, 61, 86, 14, 61, 86, 4]]).decode('utf-8'))
        print(f'{color}[{IIIIlIIlIll}] [DZ{tag}] {t}{Colors.RESET}', flush=True)
    except Exception:
        pass

def print_colored(t, c=Colors.WHITE):
    if 37 * 37 + 47 < 0:
        IIIlIIII11I = b'\xb0\xb1\x81\x1d\xb8\x01\xdek\x18=\xde\xe6o'
    _pb('', t, c)
    try:
        bot_state.log(t, bytes([(l1l1IIlIIl1lIl ^ 84) - 36 & 255 for l1l1IIlIIl1lIl in [217, 198, 222, 199]]).decode('utf-8'))
    except Exception:
        pass

def print_success(t):
    _pb(bytes([(I1ll1I1l11 ^ 134) - 14 & 255 for I1ll1I1l11 in [168, 118, 44, 39]]).decode('utf-8'), t, Colors.GREEN)
    try:
        bot_state.log(t, bytes([(llI1lI1lll11I ^ 178) - 24 & 255 for llI1lI1lll11I in [57, 63, 201, 201, 207, 57, 57]]).decode('utf-8'))
    except Exception:
        pass

def print_error(t):
    if 18 * 18 + 67 < 0:
        I1lllIlIl = b'P\xe3z\xedk\x86\xd8\xec.\x9e\x02\x97\x87o'
    _pb(bytes([(I1I1Il11lllI ^ 220) - 7 & 255 for I1I1Il11lllI in [251, 53, 127, 66]]).decode('utf-8'), t, Colors.FAIL)
    try:
        bot_state.log(t, bytes([(Il1Il1IlllIl ^ 239) - 35 & 255 for Il1Il1IlllIl in [103, 122, 122, 125, 122]]).decode('utf-8'))
    except Exception:
        pass

def print_warning(t):
    _pb(bytes([(lIIllllIlIl ^ 72) - 19 & 255 for lIIllllIlIl in [123, 124]]).decode('utf-8'), t, Colors.WARNING)
    try:
        bot_state.log(t, bytes([(lllI1IIlIl1 ^ 198) - 30 & 255 for lllI1IIlIl1 in [83, 185, 86, 74, 65, 74, 67]]).decode('utf-8'))
    except Exception:
        pass

def print_info(t):
    _pb(bytes([(Il1l1I11ll111l ^ 226) - 7 & 255 for Il1l1I11ll111l in [197, 146]]).decode('utf-8'), t, Colors.CYAN)
    try:
        bot_state.log(t, bytes([(Il1I11lII1I ^ 134) - 34 & 255 for Il1I11lII1I in [13, 22, 14, 23]]).decode('utf-8'))
    except Exception:
        pass

def get_proto_field(d, key, default=None):
    if 80 * 80 + 79 < 0:
        l1l1lIl1II = b'?`N\x9b\xb8\xe2\xb6}\xe5\x0b\xac\x913]o8'
    if not d or not isinstance(d, dict):
        return default
    if key in d:
        I11llIlII11ll = d[key].get(bytes([(IllI11I1IIlI1I ^ 219) - 19 & 255 for IllI11I1IIlI1I in [172, 175, 92, 175]]).decode('utf-8'))
        return I11llIlII11ll if I11llIlII11ll is not None else default
    if str(key) in d:
        I11llIlII11ll = d[str(key)].get(bytes([(I1I1111IlI111 ^ 204) - 21 & 255 for I1I1111IlI111 in [181, 186, 69, 186]]).decode('utf-8'))
        return I11llIlII11ll if I11llIlII11ll is not None else default
    return default
_match_counters: Dict[str, int] = {}
_match_counter_lock = asyncio.Lock()
_active_match_tasks: Dict[str, set] = {}
_clan_file_lock = threading.Lock()

def register_match_task(uid: Any, task: asyncio.Task):
    if 68 * 68 + 49 < 0:
        lIl111lIlIlIll = b'#7~\x0coq\x984\xf4\x9a\xdc\x93\x18\x08\x7f\\\x0f'
    k = str(uid)
    s = _active_match_tasks.setdefault(k, set())
    s.add(task)

    def _done(_t):
        if 69 * 69 + 82 < 0:
            I111l11l111I = b':\xae\x1c\x04\r\x07g\xb3#\xde'
        try:
            _active_match_tasks.get(k, set()).discard(_t)
        except Exception:
            pass
    task.add_done_callback(_done)

def cancel_matches_for_uid(uid: Any, force: bool=True):
    ll11I1I1Il1III = str(uid)
    if not force:
        lIIIl1Il1Il1l = [t for t in _active_match_tasks.get(ll11I1I1Il1III, set()) if t and (not t.done())]
        if lIIIl1Il1Il1l:
            print_info(f'[MATCH] Retaining {len(lIIIl1Il1Il1l)} live UDP matches for {ll11I1I1Il1III} until completion')
        return len(lIIIl1Il1Il1l)
    try:
        udp_shard_pool.cancel_uid(ll11I1I1Il1III)
    except Exception:
        pass
    lll1IIIlIIII1 = list(_active_match_tasks.pop(ll11I1I1Il1III, set()))
    for t in lll1IIIlIIII1:
        if t and (not t.done()):
            try:
                t.cancel()
            except Exception:
                pass
    return len(lll1IIIlIIII1)

async def _inc_match(uid):
    if 37 * 37 + 38 < 0:
        lIll1IIlI1l11 = b'\x97>\xbb\xd2\x10\xc8\xf0\xb6\xaa\xe2\xaa\x8dc\xdf\xd3(\xc4'
    async with _match_counter_lock:
        _match_counters[uid] = _match_counters.get(uid, (30551 ^ 26607) + -4280) + ((54980 ^ 51694) + -7977)
        return _match_counters[uid]

async def _dec_match(uid):
    if 53 * 53 + 5 < 0:
        lIIlll111lI1ll = b'\x0e\t\xa5p\xd6\xc3\x9d\xc3\xef\x89\x8c3\xf0\xf4\xd2'
    async with _match_counter_lock:
        if uid in _match_counters and _match_counters[uid] > (77688 ^ 43947) + -99539:
            _match_counters[uid] -= (12814 ^ 24790) + -21207
        return _match_counters.get(uid, (75300 ^ 43696) + -101524)

async def _get_match_count(uid):
    if 33 * 33 + 62 < 0:
        lI1111llIII1Il = b'k\xc931/\x04\xa3\x07\xd6\x05\x0e\xd0A\xad\\\xf8\x15\xf7'
    async with _match_counter_lock:
        return _match_counters.get(uid, (99204 ^ 72878) + -40746)

async def _get_total_match_count():
    if 54 * 54 + 87 < 0:
        Il1l1Il1III1lI = b'u\xceE\xedp<\xd4\x00\x1c'
    async with _match_counter_lock:
        return sum(_match_counters.values())

def _new_team_state():
    if 83 * 83 + 12 < 0:
        IlIIllll111 = b'(F\xce;\x893\xb9\x9d\xe6\x87l\x12\xdd'
    return {bytes([(IIllIl1Il ^ 231) - 36 & 255 for IIllIl1Il in [115, 110, 110, 113, 112]]).decode('utf-8'): {}, bytes([(l1l1II1IlI1ll ^ 199) - 11 & 255 for l1l1II1IlI1ll in [177, 190, 189, 69, 190, 173, 71, 179, 168, 185]]).decode('utf-8'): set(), bytes([(l11I1I1Il1I ^ 134) - 22 & 255 for l11I1I1Il1I in [250, 249, 8, 253, 252, 243, 4, 253, 241, 252, 253, 14]]).decode('utf-8'): None, bytes([(l1I1ll11lI1 ^ 200) - 32 & 255 for l1I1ll11lI1 in [68, 77, 73, 76, 77, 90, 183, 93, 65, 76]]).decode('utf-8'): None, bytes([(l1l111II1I ^ 76) - 21 & 255 for l1l111II1I in [197, 54, 58, 206, 56, 52, 200, 53, 54]]).decode('utf-8'): None, bytes([(llI1llllIll1 ^ 224) - 22 & 255 for llI1llllIll1 in [106, 155, 151, 99, 149, 153, 104, 155, 151, 106, 159, 100, 157]]).decode('utf-8'): False, bytes([(ll1lIIl1111 ^ 237) - 28 & 255 for ll1lIIl1111 in [104, 103, 127, 104, 125, 108, 98, 150, 98, 108, 103, 125]]).decode('utf-8'): False, bytes([(IlIII1I1I11I1 ^ 177) - 15 & 255 for IlIII1I1I11I1 in [206, 203, 223, 195, 207, 194, 197]]).decode('utf-8'): None, bytes([(II111l11llI11 ^ 33) - 21 & 255 for II111l11llI11 in [169, 91, 87, 166, 89, 92, 95, 162, 93]]).decode('utf-8'): False, bytes([(Il1I1I1lI ^ 100) - 3 & 255 for Il1I1I1lI in [18, 12, 0, 17, 2, 15, 6, 18, 19, 0, 17, 19, 12, 3, 6, 0, 19]]).decode('utf-8'): None, bytes([(l1l1Il1I1I ^ 219) - 15 & 255 for l1l1Il1I1I in [91, 95, 175, 95, 175, 181, 171, 169, 161, 175, 168]]).decode('utf-8'): False, bytes([(lIl1lI1I111 ^ 21) - 26 & 255 for lIl1lI1I111 in [158, 154, 106, 154, 106, 108, 104, 156, 156, 147, 107, 156, 132, 157, 108, 110, 155]]).decode('utf-8'): 0.0, bytes([(l1Ill1l1lIl1lI ^ 81) - 22 & 255 for l1Ill1l1lIl1lI in [214, 218, 42, 218, 42, 36, 40, 212, 212, 211, 43, 212, 220, 213, 36, 216, 42, 42, 213]]).decode('utf-8'): False, bytes([(lII11l1I1 ^ 221) - 13 & 255 for lII11l1I1 in [163, 95, 175, 95, 175, 177, 179, 173, 165, 177, 175, 94, 175, 166, 92]]).decode('utf-8'): None, bytes([(l1l11I1I1lllI ^ 122) - 35 & 255 for l1l11I1I1lllI in [236, 242, 239, 227, 242, 239, 248, 246, 235, 248, 234, 254, 237, 252, 241, 248, 241, 232, 245, 253]]).decode('utf-8'): False, bytes([(IIlIllI1II1111 ^ 104) - 5 & 255 for IIlIllI1II1111 in [31, 2, 16, 2, 27, 17, 12, 16, 26, 12, 2, 29, 28, 0, 5]]).decode('utf-8'): -((8051 ^ 26798) + -30684), bytes([(ll1lI11lIll ^ 205) - 38 & 255 for ll1lI11lIll in [70, 91, 88, 68, 67]]).decode('utf-8'): (82334 ^ 38368) + -119934, bytes([(I111IlIl1 ^ 100) - 18 & 255 for I111IlIl1 in [17, 229, 228, 225, 19, 17, 227, 226, 31, 236, 19, 21, 225, 19, 23, 224, 17, 30, 21, 226, 31, 27, 19, 229, 227, 226, 225]]).decode('utf-8'): (55464 ^ 62485) + -11453, bytes([(IllI1lll1IIl ^ 47) - 4 & 255 for IllI1lll1IIl in [88, 70, 74, 89, 72, 67, 76, 89, 70, 69, 89, 70, 88, 67, 76, 72, 82, 72, 95, 70, 88]]).decode('utf-8'): (16213 ^ 64769) + -49748, bytes([(I1l1I11lI1lIl1 ^ 92) - 20 & 255 for I1l1I11lI1lIl1 in [219, 37, 41, 218, 43, 32, 47, 219, 212, 223, 216, 216, 37, 36]]).decode('utf-8'): False, bytes([(lIIIIlIII1 ^ 75) - 3 & 255 for lIIIIlIII1 in [36, 47, 61, 60, 41, 60, 39, 59, 35, 57, 51, 60, 41, 35, 56, 57, 45, 32]]).decode('utf-8'): -((12445 ^ 54389) + -58599), bytes([(IlIlllI1llllll ^ 215) - 32 & 255 for IlIlllI1llllll in [90, 82, 90, 85, 82, 69, 68]]).decode('utf-8'): set(), bytes([(I1llIIllII ^ 46) - 8 & 255 for I1llIIllII in [69, 89, 88, 64, 95, 84, 91, 67, 66, 73, 91, 67, 91, 68, 67, 84, 85]]).decode('utf-8'): set(), bytes([(IlI1l1llI1 ^ 155) - 25 & 255 for IlI1l1llI1 in [16, 229, 225, 230, 9, 227, 29, 229, 29, 224, 229, 16, 23]]).decode('utf-8'): set(), bytes([(llIlIIII1l1l1I ^ 141) - 9 & 255 for llIlIIII1l1l1I in [248, 231, 241, 240, 229, 231, 225, 225, 227, 244, 240]]).decode('utf-8'): {}, bytes([(ll1II11I1 ^ 46) - 11 & 255 for ll1II11I1 in [83, 94, 66, 65, 170, 68, 94, 175, 94, 87, 81]]).decode('utf-8'): None, bytes([(l1l11I1II11 ^ 108) - 12 & 255 for l1l11I1II11 in [3, 23, 22, 30, 25, 18, 21, 29, 28, 7, 29, 238, 29, 22, 236]]).decode('utf-8'): None, bytes([(III11llI1ll1 ^ 79) - 18 & 255 for III11llI1ll1 in [60, 49, 49, 62, 203, 56, 60, 57, 196, 62, 56, 199, 56, 207, 201]]).decode('utf-8'): None, bytes([(I1IlIlI1l1l1 ^ 156) - 14 & 255 for I1IlIlI1l1l1 in [30, 239, 243, 231, 241, 237, 225, 238, 239, 241, 239, 24, 239, 224, 30]]).decode('utf-8'): None, bytes([(l111l1lIlI1lI ^ 175) - 16 & 255 for l111l1lIlI1lI in [220, 45, 218, 222, 43, 218, 192, 217, 222, 214, 211, 218, 219, 192, 218, 41, 218, 209, 43]]).decode('utf-8'): None, bytes([(ll1I1IlIl ^ 141) - 38 & 255 for ll1I1IlIl in [27, 6, 6, 21, 20, 8, 6, 17, 6, 25, 23]]).decode('utf-8'): None, bytes([(ll1I111II1lIl ^ 130) - 21 & 255 for ll1I111II1lIl in [0, 248, 0, 245, 248, 5, 10, 246, 3, 6, 250, 2]]).decode('utf-8'): asyncio.Lock(), bytes([(I1111lIlllIIII ^ 147) - 7 & 255 for I1111lIlllIIII in [224, 229, 249, 225]]).decode('utf-8'): asyncio.Lock()}

def reset_team_search_state(group_id: Optional[str]=None):
    if 65 * 65 + 9 < 0:
        I11IIl1IIl1l = b'z\xa2\x03\xd6\xd4\xa4\x99\xb8O\x7f7\xb8'
    IIII1lI1IlI = _get_team_state(group_id)
    IIII1lI1IlI['consecutive_search_timeouts'] = (98847 ^ 8942) + -106737
    IIII1lI1IlI['search_refresh_cycles'] = (29365 ^ 78979) + -83510
    IIII1lI1IlI['search_stopped'] = False
    IIII1lI1IlI['last_timeout_epoch'] = -((2388 ^ 90968) + -92683)
    IIII1lI1IlI['queue_cooldown_at'] = 0.0
    IIII1lI1IlI['queue_cooldown_seen'] = False
    IIII1lI1IlI['err9_started_at'] = 0.0
    IIII1lI1IlI['err9_rotations'] = 0
    IIII1lI1IlI['err9_retry_count'] = 0
    IIII1lI1IlI['server_in_match_hold'] = False
    return IIII1lI1IlI


def reset_team_cycle_state(group_id: Optional[str]=None):
    """Full reset of ONE squad group's cycle state (peers, members, leader).

    Used when a squad is relaunched from the terminal/app (stop -> start for a
    single team). Bumps the epoch so any still-running coordinator from the old
    cycle exits via its epoch guard, then clears every roster/queue/search
    field so the next cycle starts exactly like a fresh boot.
    """
    ts = _get_team_state(group_id)
    async def _do_reset():
        async with ts['lock']:
            ts['epoch'] = int(ts.get('epoch', 0)) + 1
            ts['peers'].clear()
            ts['searching'] = False
            ts['search_started_at'] = None
            ts['queue_acked'] = False
            ts['queue_cooldown_at'] = 0.0
            ts['queue_cooldown_seen'] = False
            ts['err9_started_at'] = 0.0
            ts['err9_rotations'] = 0
            ts['err9_retry_count'] = 0
            ts['server_in_match_hold'] = False
            ts['resent_sm_epoch'] = -1
            ts['team_code'] = None
            ts['team_creating'] = False
            ts['invites_sent'] = False
            ts['pk_code'] = None
            ts['last_accept'] = {}
            ts['known_uids'] = set()
            ts['fixed_leader'] = None
            ts['leader_uid'] = None
        async with ts['members_lock']:
            ts['members'].clear()
            ts.setdefault('confirmed_members', set()).clear()
            ts.setdefault('ready_members', set()).clear()
        reset_team_search_state(group_id)
    try:
        try:
            _loop = asyncio.get_running_loop()
        except RuntimeError:
            _loop = None
        if _loop is not None:
            asyncio.ensure_future(_do_reset())
            return True
        try:
            _loop = asyncio.get_event_loop_policy().new_event_loop()
        except Exception:
            _loop = None
        if _loop is not None:
            try:
                _loop.run_until_complete(_do_reset())
                return True
            finally:
                _loop.close()
        return False
    except Exception:
        # Fallback: synchronous best-effort reset (no running loop yet).
        try:
            ts['peers'].clear()
            ts['members'].clear()
            ts['known_uids'] = set()
            ts['fixed_leader'] = None
            ts['leader_uid'] = None
            ts['epoch'] = int(ts.get('epoch', 0)) + 1
            ts['queue_cooldown_at'] = 0.0
            ts['queue_cooldown_seen'] = False
            ts['err9_started_at'] = 0.0
            ts['err9_rotations'] = 0
            ts['err9_retry_count'] = 0
            ts['searching'] = False
            ts['search_started_at'] = None
            ts['queue_acked'] = False
            ts['server_in_match_hold'] = False
            ts['team_code'] = None
            ts['team_creating'] = False
            ts['invites_sent'] = False
            ts['pk_code'] = None
            return True
        except Exception:
            return False


def reset_all_team_states():
    """App-level STOP/RESTART cleanup: wipe every squad group's cycle state.

    Cancels stale roster bookkeeping (members / confirmed / ready sets, leader
    and known_uids) left over from a previous run so a fresh START rebuilds
    squads from scratch, exactly like the reference APK does on engine restart.
    """
    count = 0
    for gid in list(_team_states.keys()):
        try:
            if reset_team_cycle_state(gid):
                count += 1
        except Exception:
            pass
    return count

async def _trigger_squad_restart(ts: dict, reason: str='Squad restart', rotate_leader: bool=False):
    if 82 * 82 + 5 < 0:
        ll11IIlI1l = b'\xb7}\xbcW\x9c\xfa\x1b\xedi\x1f\xb2\xb2'
    lI1lIllI1ll = []
    async with ts['lock']:
        ts['epoch'] = int(ts.get(bytes([(l111l1l1l1 ^ 213) - 4 & 255 for l111l1l1l1 in [188, 161, 166, 178, 185]]).decode('utf-8'), (77284 ^ 67426) + -10886)) + ((82619 ^ 38910) + -120132)
        ts['searching'] = False
        ts['search_started_at'] = None
        ts['queue_acked'] = False
        ts['queue_cooldown_at'] = 0.0
        ts['queue_cooldown_seen'] = False
        ts['err9_started_at'] = 0.0
        ts['err9_retry_count'] = 0
        ts['server_in_match_hold'] = False
        ts['resent_sm_epoch'] = -((94549 ^ 35216) + -129220)
        ts['team_code'] = None
        ts['team_creating'] = False
        ts['invites_sent'] = False
        ts['pk_code'] = None
        ts['last_accept'] = {}
        if rotate_leader and len(ts.get(bytes([(III1lllllII1Il ^ 159) - 9 & 255 for III1lllllII1Il in [235, 232, 231, 31, 232, 247, 225, 237, 242, 227]]).decode('utf-8')) or ()) > (58135 ^ 20328) + -44158:
            IIlllIl1l1lIIl = sorted((str(u) for u in ts['known_uids']))
            I1l11lllI1I = str(ts.get(bytes([(llllIIIl11 ^ 76) - 12 & 255 for llllIIIl11 in [62, 57, 200, 61, 60, 39, 52, 61, 33, 60, 61, 50]]).decode('utf-8')) or ts.get(bytes([(I11lI1lIll1l ^ 140) - 18 & 255 for I11lI1lIll1l in [242, 251, 255, 250, 251, 8, 253, 11, 247, 250]]).decode('utf-8')) or '')
            if I1l11lllI1I in IIlllIl1l1lIIl:
                lI1I1l1lI1 = (IIlllIl1l1lIIl.index(I1l11lllI1I) + ((86828 ^ 72304) + -18779)) % len(IIlllIl1l1lIIl)
                llIlI1l1IlI1I = IIlllIl1l1lIIl[lI1I1l1lI1]
            else:
                llIlI1l1IlI1I = IIlllIl1l1lIIl[0]
            ts['fixed_leader'] = llIlI1l1IlI1I
            ts['leader_uid'] = llIlI1l1IlI1I
        elif ts.get(bytes([(l11l1Il1I1Il1 ^ 197) - 21 & 255 for l11l1Il1I1Il1 in [190, 187, 72, 191, 188, 177, 68, 191, 179, 188, 191, 66]]).decode('utf-8')):
            ts['leader_uid'] = ts['fixed_leader']
        lI1lIllI1ll = list(ts.get(bytes([(lI111III1Il1I ^ 140) - 33 & 255 for lI111III1Il1I in [29, 10, 10, 31, 24]]).decode('utf-8'), {}).items())
        ts['peers'].clear()
        for lI11l11II1lII in (bytes([(lll1lI11lI ^ 216) - 29 & 255 for lll1lI11lI in [87, 90, 166, 89, 78, 164, 90, 75, 90, 83, 73]]).decode('utf-8'), bytes([(Il1llIIlll ^ 190) - 5 & 255 for Il1llIIlll in [199, 212, 216, 204, 218, 214, 202, 215, 212, 218, 212, 197, 212, 205, 199]]).decode('utf-8'), bytes([(l11I1Il1l11 ^ 123) - 14 & 255 for l11I1Il1l11 in [10, 251, 8, 20, 249, 8, 22, 15, 20, 12, 1, 8, 9, 22, 8, 255, 8, 7, 249]]).decode('utf-8'), bytes([(l111lI1111I11 ^ 207) - 5 & 255 for l111lI1111I11 in [186, 165, 165, 184, 183, 171, 165, 180, 165, 188, 182]]).decode('utf-8'), bytes([(llI1I111lIlI ^ 221) - 38 & 255 for llI1I111lIlI in [84, 72, 73, 81, 82, 69, 78, 86, 87, 88, 86, 65, 86, 73, 71]]).decode('utf-8'), bytes([(lI1I111IIIIl1I ^ 217) - 16 & 255 for lI1I111IIIIl1I in [168, 165, 165, 182, 91, 172, 168, 173, 80, 182, 172, 95, 172, 167, 93]]).decode('utf-8'), bytes([(I11l1l11llllI ^ 60) - 30 & 255 for I11l1l11llllI in [179, 175, 191, 175, 191, 65, 67, 189, 181, 65, 191, 168, 191, 176, 174]]).decode('utf-8')):
            II1IllII1IlI = ts.get(lI11l11II1lII)
            if II1IllII1IlI is not None:
                II1IllII1IlI.set()
    for l11IlIlIl1I, Il11IllII1I in lI1lIllI1ll:
        try:
            lIlIIIIl1Il1I = Il11IllII1I.get(bytes([(I1III1II1IIl1I ^ 192) - 33 & 255 for I1III1II1IIl1I in [88, 83, 74, 85, 70, 83]]).decode('utf-8'))
            I1l1l11ll1l1 = Il11IllII1I.get(bytes([(III1I111IlIl1l ^ 162) - 5 & 255 for III1I111IlIl1l in [210, 200, 220]]).decode('utf-8'))
            lIl1l1ll1l = Il11IllII1I.get(bytes([(I11l1I1Ill1111 ^ 167) - 19 & 255 for I11l1I1Ill1111 in [219, 46]]).decode('utf-8'))
            lll11IIIIl11 = Il11IllII1I.get(bytes([(lIl1llII1Ill11 ^ 131) - 11 & 255 for lIl1llII1Ill11 in [236, 239, 252, 239]]).decode('utf-8')) or {}
            if lIlIIIIl1Il1I and (not lIlIIIIl1Il1I.is_closing()) and I1l1l11ll1l1 and lIl1l1ll1l:
                lllll111II11 = str(lll11IIIIl11.get(bytes([(IIII11l11l1 ^ 206) - 26 & 255 for IIII11l11l1 in [66, 177, 79, 77, 71, 70]]).decode('utf-8'), bytes([(llllIlllIIlI ^ 198) - 7 & 255 for llllIlllIIlI in [143, 141]]).decode('utf-8')) or bytes([(l11111III ^ 130) - 41 & 255 for l11111III in [233, 239]]).decode('utf-8'))
                lII1I1l1I1 = int(lll11IIIIl11.get(bytes([(lIll1ll1I11l ^ 40) - 40 & 255 for lIll1ll1I11l in [161, 163, 163, 191, 181, 190, 180, 175, 185, 164]]).decode('utf-8')) or l11IlIlIl1I)
                lIlIIIIl1Il1I.write(leave_team(lII1I1l1I1, I1l1l11ll1l1, lIl1l1ll1l, region=lllll111II11))
        except Exception:
            pass
    await _team_member_reset(keep_leader=False, ts=ts)
    lII11l1111ll1 = f" | next leader: {ts['fixed_leader']}" if rotate_leader and ts.get(bytes([(lIIIl11I1Il111 ^ 183) - 13 & 255 for lIIIl11I1Il111 in [196, 193, 50, 197, 198, 219, 206, 197, 217, 198, 197, 200]]).decode('utf-8')) else ''
    print_warning(f"[SQUAD] {reason}{lII11l1111ll1} (cycle #{ts['epoch']})")
_team_state = _new_team_state()
_team_states: Dict[str, dict] = {bytes([(l1IIIl1IIl1 ^ 145) - 13 & 255 for l1IIIl1IIl1 in [224, 227, 226, 255, 19, 232, 16]]).decode('utf-8'): _team_state}

def _get_team_state(group_id: Optional[str]=None) -> dict:
    if 52 * 52 + 59 < 0:
        l1lI111lII1lII = b"d#\xfc\xf4\x9c\r\xb5\x97'"
    II1IllIl11I = str(group_id or bytes([(l1IlI11lI ^ 144) - 34 & 255 for l1IlI11lI in [22, 23, 24, 19, 7, 30, 6]]).decode('utf-8'))
    if II1IllIl11I not in _team_states:
        _team_states[II1IllIl11I] = _new_team_state()
    return _team_states[II1IllIl11I]

async def _team_member_join(uid, ts=None, confirmed: bool=False):
    if 84 * 84 + 66 < 0:
        ll1l1llI1Ill = b'X\xfd\x18l\x82\\7\x96p\xba'
    ts = ts or _team_state
    uid = str(uid)
    async with ts['members_lock']:
        IIlI1lIl1IlII = len(ts['members'])
        ts['members'].add(uid)
        if confirmed:
            ts.setdefault(bytes([(II11Il11I1 ^ 168) - 7 & 255 for II11Il11I1 in [194, 222, 221, 197, 216, 209, 220, 196, 195, 206, 220, 196, 220, 193, 196, 209, 210]]).decode('utf-8'), set()).add(uid)
        Il1II1III1I = len(ts['members'])
        lI1lIIl1I1 = len(ts.get(bytes([(III1IIlIIl1l11 ^ 185) - 36 & 255 for III1IIlIIl1l11 in [62, 42, 43, 51, 52, 47, 40, 48, 49, 58, 40, 48, 40, 63, 48, 47, 46]]).decode('utf-8'), set()))
    if confirmed and lI1lIIl1I1 >= TEAM_SIZE:
        lIl11IIlllIlIl = ts.get(bytes([(I11IIIlIlllIl ^ 17) - 40 & 255 for I11IIIlIlllIl in [154, 134, 135, 159, 128, 139, 132, 156, 157, 150, 156, 143, 156, 135, 141]]).decode('utf-8'))
        if lIl11IIlllIlIl is not None:
            lIl11IIlllIlIl.set()
    if Il1II1III1I != IIlI1lIl1IlII:
        print_success(f'[TEAM]  In team ({Il1II1III1I}/{TEAM_SIZE}) | joined: {uid}')
        if Il1II1III1I >= TEAM_SIZE:
            ll11l1lIIIII11 = ts.get(bytes([(I1lI1I111IlIlI ^ 49) - 14 & 255 for I1lI1I111IlIlI in [177, 66, 94, 67, 182, 92, 66, 181, 66, 77, 179]]).decode('utf-8'))
            if ll11l1lIIIII11 is not None:
                ll11l1lIIIII11.set()
        try:
            for IIIIll1III1lI in list(ts['peers'].keys()):
                lI11llIlIl11l = bytes([(llII1IlI1 ^ 151) - 17 & 255 for llII1IlI1 in [202, 193, 197, 194, 193, 244]]).decode('utf-8') if ts['leader_uid'] == IIIIll1III1lI else bytes([(l11I11l1IlI ^ 58) - 34 & 255 for l11I11l1IlI in [85, 93, 85, 94, 93, 78]]).decode('utf-8')
                I11111lIlI1I = IIIIll1III1lI in ts['members']
                llI11ll11 = f'IN_TEAM ({Il1II1III1I}/{TEAM_SIZE}) [{lI11llIlIl11l}]' if I11111lIlI1I else f'JOINING ({Il1II1III1I}/{TEAM_SIZE}) [{lI11llIlIl11l}]'
                bot_state.update_status(IIIIll1III1lI, llI11ll11, await _get_match_count(IIIIll1III1lI))
        except Exception:
            pass
    return Il1II1III1I

async def _team_member_leave(uid, ts=None):
    ts = ts or _team_state
    async with ts['members_lock']:
        ts['members'].discard(str(uid))
        ts.setdefault(bytes([(IIlII11ll ^ 48) - 12 & 255 for IIlII11ll in [95, 75, 74, 66, 69, 78, 73, 65, 64, 91, 73, 65, 73, 94, 65, 78, 79]]).decode('utf-8'), set()).discard(str(uid))
        ts.setdefault(bytes([(llllllIIlI1I ^ 158) - 24 & 255 for llllllIIlI1I in [20, 227, 231, 226, 15, 233, 27, 227, 27, 228, 227, 20, 21]]).decode('utf-8'), set()).discard(str(uid))

async def _team_member_mark_ready(uid, ts=None):
    ts = ts or _team_state
    uid = str(uid)
    async with ts['members_lock']:
        IIl1lI1II1l1 = ts.setdefault(bytes([(I1IIll1l11IIl ^ 180) - 12 & 255 for I1IIll1l11IIl in [202, 197, 217, 196, 49, 223, 205, 197, 205, 218, 197, 202, 203]]).decode('utf-8'), set())
        IIl1lI1II1l1.add(uid)
        IlI111Ill = len(IIl1lI1II1l1)
    if IlI111Ill >= TEAM_SIZE:
        llll1lI1ll1 = ts.get(bytes([(I1IlI1l1ll1 ^ 57) - 19 & 255 for I1IlI1l1ll1 in [77, 70, 70, 75, 188, 65, 77, 78, 181, 75, 65, 176, 65, 184, 190]]).decode('utf-8'))
        if llll1lI1ll1 is not None:
            llll1lI1ll1.set()
    return IlI111Ill

async def _team_member_count(ts=None):
    if 65 * 65 + 23 < 0:
        l1Il11I1Il1ll = b'\xca\xb0\xb7E\xa9f\x01NP\xc9\xc0AN\xcb'
    ts = ts or _team_state
    async with ts['members_lock']:
        return len(ts['members'])

async def _team_member_reset(keep_leader=True, ts=None):
    ts = ts or _team_state
    async with ts['members_lock']:
        ts['members'].clear()
        ts.setdefault(bytes([(I1I1II1l1lI1I ^ 75) - 26 & 255 for I1I1II1l1lI1I in [54, 194, 195, 203, 200, 199, 204, 52, 53, 50, 204, 52, 204, 55, 52, 199, 198]]).decode('utf-8'), set()).clear()
        ts.setdefault(bytes([(I1l1II11ll11 ^ 229) - 9 & 255 for I1l1II11ll11 in [158, 139, 143, 136, 103, 141, 147, 139, 147, 142, 139, 158, 153]]).decode('utf-8'), set()).clear()
        if keep_leader and ts['leader_uid']:
            ts['members'].add(ts['leader_uid'])
            ts['confirmed_members'].add(ts['leader_uid'])
_token_cache_memo = {}
_token_cache_memo_time = 0.0
_TOKEN_CACHE_MEMO_TTL = 60.0

def _json_serializer(obj):
    if 52 * 52 + 21 < 0:
        lIlIII1l1 = b'K\xb8\xd1\xab\xd4X\x1dZ'
    if isinstance(obj, (bytes, bytearray)):
        return {bytes([(I11l11ll1l11Il ^ 132) - 10 & 255 for I11l11ll1l11Il in [237, 237, 232, 7, 250, 235, 249, 237, 246, 235, 6, 237, 237]]).decode('utf-8'): bytes(obj).hex()}
    raise TypeError(f'not serializable: {type(obj)}')

def _json_deserializer(obj):
    if 32 * 32 + 46 < 0:
        Il1I11IIIl = b'\xce\x8aO\xf4\xa0.\xaev\x01\xc2o>\xb6'
    if isinstance(obj, dict):
        if bytes([(II1I1ll1I1lllI ^ 163) - 13 & 255 for II1I1ll1I1lllI in [207, 207, 204, 37, 34, 209, 35, 207, 214, 209, 38, 207, 207]]).decode('utf-8') in obj and len(obj) == (15158 ^ 26328) + -24045:
            try:
                return bytes.fromhex(obj['__bytes_hex__'])
            except Exception:
                return b''
        return {k: _json_deserializer(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [_json_deserializer(x) for x in obj]
    return obj

def _load_token_cache():
    if 42 * 42 + 45 < 0:
        lI11II1l1I = b'\xbd\x14uS=Nw^\xb9\xbdv\x9a\xf6 \xb7\x19'
    global _token_cache_memo, _token_cache_memo_time
    IlI1l1I11l1 = time.time()
    if _token_cache_memo and IlI1l1I11l1 - _token_cache_memo_time < _TOKEN_CACHE_MEMO_TTL:
        return _token_cache_memo
    if not os.path.exists(TOKEN_CACHE_FILE):
        return {}
    try:
        with open(TOKEN_CACHE_FILE, bytes([(l1ll1I11I ^ 65) - 14 & 255 for l1ll1I11I in [193]]).decode('utf-8'), encoding=bytes([(llI1lIIl111ll ^ 107) - 27 & 255 for llI1lIIl111ll in [251, 228, 234, 35, 56]]).decode('utf-8')) as llIlllIIl:
            lIIII1IIlll = llIlllIIl.read().strip()
        if not lIIII1IIlll:
            return {}
        IllI1llIl1I1ll = json.loads(lIIII1IIlll)
        if not isinstance(IllI1llIl1I1ll, dict):
            raise ValueError(bytes([(lI111I1lI1 ^ 32) - 3 & 255 for lI111I1lI1 in [85, 82, 82, 87, 3, 80, 88, 86, 87, 3, 69, 72, 3, 71, 76, 70, 87]]).decode('utf-8'))
        I1II111Il = _json_deserializer(IllI1llIl1I1ll)
        _token_cache_memo = I1II111Il
        _token_cache_memo_time = IlI1l1I11l1
        return I1II111Il
    except Exception as e:
        print_error(f'Token cache corrupt -> delete: {e}')
        try:
            os.remove(TOKEN_CACHE_FILE)
        except Exception:
            pass
        return {}

def _save_token_cache(cache):
    if 35 * 35 + 22 < 0:
        IlI1l1IIIl = b'\xb1\x8cJ\xd0\xcf\x8a\x82FJ\xcaF\xe3\x0b\xb2\xd5Z\xe0\x9b'
    global _token_cache_memo, _token_cache_memo_time
    try:
        II11IllI11II = dict(cache)
        _token_cache_memo = II11IllI11II
        _token_cache_memo_time = time.time()
        Il1lIl1llI = json.dumps(II11IllI11II, separators=(bytes([(llI111lIII ^ 213) - 32 & 255 for llI111lIII in [153]]).decode('utf-8'), bytes([(Il1l1IIl1 ^ 59) - 15 & 255 for Il1l1IIl1 in [114]]).decode('utf-8')), default=_json_serializer)
        threading.Thread(target=_atomic_write_json_sync, args=(TOKEN_CACHE_FILE, Il1lIl1llI), daemon=True).start()
    except Exception as e:
        print_error(f'Cache save: {e}')
_INVALIDATED_CACHE_UIDS = set()

def cache_get(uid):
    l1lllIl111 = str(uid)
    l1IIl1I11l1 = _load_token_cache()
    I1IlI1l111l1l = l1IIl1I11l1.get(l1lllIl111)
    if I1IlI1l111l1l:
        llIlIlI1lII = float(I1IlI1l111l1l.get(bytes([(Ill1l1l11 ^ 239) - 19 & 255 for Ill1l1l11 in [153, 155, 153, 148, 151, 152, 157, 155, 104]]).decode('utf-8')) or (83993 ^ 49001) + -128880)
        if not I1IlI1l111l1l.get(bytes([(lIl1lIl1lIl ^ 161) - 3 & 255 for lIl1lIl1lIl in [214, 211, 207, 201, 208]]).decode('utf-8')) or (llIlIlI1lII > (50438 ^ 34859) + -19757 and time.time() - llIlIlI1lII > TOKEN_CACHE_TTL):
            cache_invalidate(uid)
            I1IlI1l111l1l = None
    if not I1IlI1l111l1l and l1lllIl111 not in _INVALIDATED_CACHE_UIDS:
        if os.path.exists(ACCOUNTS_FILE):
            try:
                with open(ACCOUNTS_FILE, bytes([(l11lI1lIlI111I ^ 128) - 21 & 255 for l11lI1lIlI111I in [7]]).decode('utf-8'), encoding=bytes([(l1ll1IIII ^ 76) - 14 & 255 for l1ll1IIII in [207, 206, 56, 119, 10]]).decode('utf-8')) as l1l1lllIlIIl1l:
                    I11ll1Ill = json.load(l1l1lllIlIIl1l)
                    for I1lIlIIIl in I11ll1Ill:
                        if str(I1lIlIIIl.get(bytes([(llIIlIIIlllI ^ 205) - 27 & 255 for llIIlIIIlllI in [93, 73, 178]]).decode('utf-8'))) == str(uid):
                            l11lIlllIlI = I1lIlIIIl.get(bytes([(II1l11I11I1l ^ 210) - 41 & 255 for II1l11I11I1l in [65, 114, 79, 90, 79, 74, 70, 92, 69]]).decode('utf-8')) or I1lIlIIIl.get(bytes([(llII1llI1I11lI ^ 43) - 24 & 255 for llII1llI1I11lI in [167, 172, 168, 86, 173]]).decode('utf-8'))
                            if l11lIlllIlI:
                                IIl11II11I = str(I1lIlIIIl.get(bytes([(l11lI1l111Ill ^ 99) - 19 & 255 for l11lI1l111Ill in [21, 28, 31, 27, 226, 228, 17, 234, 27, 230, 229, 31, 225, 226]]).decode('utf-8')) or bytes([(lI1ll11ll ^ 19) - 15 & 255 for lI1ll11ll in [83, 46, 83, 81, 87, 46, 80]]).decode('utf-8'))
                                ll1lllI11111 = str(I1lIlIIIl.get(bytes([(llI11l11II ^ 135) - 24 & 255 for llI11l11II in [252, 3, 6, 250, 1, 11, 240, 9, 250, 13, 12, 6, 0, 1, 240, 252, 0, 251, 250]]).decode('utf-8')) or bytes([(IIIllIl1IIII1 ^ 161) - 26 & 255 for IIIllIl1IIII1 in [237, 235, 234, 242, 234, 237, 234, 239, 243, 242]]).decode('utf-8'))
                                lIlI11I11Il = bytes([(lII1111lII11I ^ 190) - 15 & 255 for lII1111lII11I in [224, 239, 250, 251]]).decode('utf-8')
                                I1IlI1l111l1l = {bytes([(lII1lll111 ^ 204) - 20 & 255 for lII1lll111 in [185, 187, 187, 79, 69, 78, 68, 191, 177, 180]]).decode('utf-8'): int(I1lIlIIIl.get(bytes([(lll1Ill11l ^ 237) - 8 & 255 for lll1Ill11l in [132, 134, 134, 154, 144, 155, 145, 138, 156, 129]]).decode('utf-8')) or uid), bytes([(lI1l1II1lI ^ 92) - 41 & 255 for lI1l1II1lI in [203, 206, 208, 200, 203, 214, 202, 210]]).decode('utf-8'): I1lIlIIIl.get(bytes([(Il1l1l1IIII1I1 ^ 106) - 40 & 255 for Il1l1l1IIII1I1 in [252, 251, 225, 249, 252, 227, 255, 231]]).decode('utf-8')) or I1lIlIIIl.get(bytes([(IlllIlllIIl1ll ^ 23) - 3 & 255 for IlllIlllIIl1ll in [102, 115, 103, 127]]).decode('utf-8')) or f'DZ_{str(uid)[-4:]}', bytes([(II11IIIII1 ^ 96) - 32 & 255 for II11IIIII1 in [242, 229, 231, 233, 239, 238]]).decode('utf-8'): I1lIlIIIl.get(bytes([(IllIll111ll ^ 34) - 6 & 255 for IllIll111ll in [90, 73, 79, 77, 87, 86]]).decode('utf-8'), bytes([(IIll1III1 ^ 115) - 34 & 255 for IIll1III1 in [23, 21]]).decode('utf-8')), bytes([(lI11ll1Il ^ 233) - 16 & 255 for lI11ll1Il in [149, 156, 111, 156, 149]]).decode('utf-8'): int(I1lIlIIIl.get(bytes([(l1llIllIlIIll1 ^ 142) - 25 & 255 for l1llIllIlIIll1 in [11, 240, 1, 240, 11]]).decode('utf-8'), (55791 ^ 55899) + -946) or (95866 ^ 44241) + -121513), bytes([(lIl1ll111Il1l1 ^ 67) - 40 & 255 for lIl1ll111Il1l1 in [206, 227, 219]]).decode('utf-8'): int(I1lIlIIIl.get(bytes([(l1l11l1IlI ^ 43) - 30 & 255 for l1l11l1IlI in [168, 189, 165]]).decode('utf-8'), (65233 ^ 9645) + -56140) or (70682 ^ 54816) + -115210), bytes([(llII111lI1 ^ 25) - 19 & 255 for llII111lI1 in [102, 101, 103, 97, 159]]).decode('utf-8'): (79561 ^ 22636) + -93861, bytes([(I11IllllIIlI1 ^ 206) - 32 & 255 for I11IllllIIlI1 in [90, 65, 69, 75, 64]]).decode('utf-8'): l11lIlllIlI, bytes([(ll1Il11IllllI ^ 131) - 39 & 255 for ll1Il11IllllI in [25, 15, 26, 30, 15, 26, 5, 24, 19, 23, 15]]).decode('utf-8'): int(I1lIlIIIl.get(bytes([(Il1lIIl1lI1Il ^ 75) - 20 & 255 for Il1lIIl1lI1Il in [204, 50, 205, 193, 50, 205, 56, 195, 54, 202, 50]]).decode('utf-8')) or time.time()), bytes([(II1llI1Il11I ^ 105) - 17 & 255 for II1llI1Il11I in [27, 31, 237, 25, 27, 21]]).decode('utf-8'): bytes.fromhex(I1lIlIIIl['aes_ak']) if I1lIlIIIl.get(bytes([(lII111lIl1 ^ 144) - 16 & 255 for lII111lIl1 in [225, 229, 19, 255, 225, 235]]).decode('utf-8')) and isinstance(I1lIlIIIl['aes_ak'], str) else I1lIlIIIl.get(bytes([(lIIlllII1IIII ^ 75) - 28 & 255 for lIIlllII1IIII in [54, 202, 196, 48, 54, 204]]).decode('utf-8')) or AES_KEY, bytes([(l1Il11I1Il1l ^ 215) - 22 & 255 for l1Il11I1Il1l in [168, 91, 162, 168]]).decode('utf-8'): bytes.fromhex(I1lIlIIIl['iv_i']) if I1lIlIIIl.get(bytes([(IlIIllIlI ^ 56) - 33 & 255 for IlIIllIlI in [178, 175, 184, 178]]).decode('utf-8')) and isinstance(I1lIlIIIl['iv_i'], str) else I1lIlIIIl.get(bytes([(Il1IlIl111llI ^ 152) - 26 & 255 for Il1IlIl111llI in [27, 8, 225, 27]]).decode('utf-8')) or AES_IV, bytes([(lI11I111IIIlII ^ 216) - 17 & 255 for lI11I111IIIlII in [175, 94, 167, 172, 93, 162, 88, 167, 170, 165, 168, 170, 173, 173, 91, 92]]).decode('utf-8'): I1lIlIIIl.get(bytes([(IIlll1II1I ^ 180) - 24 & 255 for IIlll1II1I in [202, 57, 50, 207, 56, 53, 51, 50, 205, 48, 195, 205, 200, 200, 62, 63]]).decode('utf-8')) or bytes([(I111lIIlI ^ 127) - 35 & 255 for I111lIIlI in [42, 44, 42, 46, 36, 43, 46, 43, 44, 38, 46, 35, 40, 34, 41, 35, 38, 35, 35]]).decode('utf-8'), bytes([(lll1I1IllllI ^ 131) - 33 & 255 for lll1I1IllllI in [9, 12, 4, 19, 16, 13, 1, 22, 9, 19, 12, 1, 14, 3, 1, 6, 6, 16, 23]]).decode('utf-8'): I1lIlIIIl.get(bytes([(I1lII111Il ^ 62) - 35 & 255 for I1lII111Il in [178, 175, 183, 172, 171, 174, 186, 169, 178, 172, 175, 186, 177, 188, 186, 185, 185, 171, 168]]).decode('utf-8')) or bytes([(IIlIl1l1111Ill ^ 144) - 20 & 255 for IIlIl1l1111Ill in [214, 212, 214, 210, 220, 213, 210, 213, 212, 218, 210, 213, 215, 222, 215, 221, 220, 212, 213]]).decode('utf-8'), bytes([(l1I1IIl11l111 ^ 113) - 16 & 255 for l1I1IIl11l111 in [243, 4, 13, 4, 0, 242, 4, 30, 247, 4, 243, 242, 8, 14, 15]]).decode('utf-8'): lIlI11I11Il, bytes([(IlIl1lI1IlI1 ^ 17) - 36 & 255 for IlIl1lI1IlI1 in [150, 129, 156, 152, 131, 137, 146, 139, 152, 135, 134, 156, 130, 131]]).decode('utf-8'): IIl11II11I, bytes([(Illl11II11l1lI ^ 173) - 7 & 255 for Illl11II11l1lI in [199, 222, 221, 193, 216, 214, 203, 208, 193, 212, 215, 221, 219, 216, 203, 199, 219, 198, 193]]).decode('utf-8'): ll1lllI11111, bytes([(I1lIl11lIIII1l ^ 88) - 21 & 255 for I1lIl11lIIII1l in [208, 34, 223, 211, 34, 223, 44, 210, 223, 217]]).decode('utf-8'): I1lIlIIIl.get(bytes([(lI1IllIl1Il ^ 99) - 41 & 255 for lI1IllIl1Il in [255, 237, 248, 252, 237, 248, 235, 253, 248, 246]]).decode('utf-8')) or bytes([(IlIIIlII1 ^ 163) - 39 & 255 for IlIIIlII1 in [44, 56, 56, 52, 57, 194, 245, 245, 41, 48, 51, 47, 54, 56, 42, 52, 246, 52, 52, 55, 43, 51, 54, 47, 41, 53, 53, 54, 45, 44, 50, 246, 41, 53, 55]]).decode('utf-8'), bytes([(Il1IllI1II ^ 175) - 16 & 255 for Il1IllI1II in [211, 208, 216, 214, 209, 192, 215, 208, 44, 43]]).decode('utf-8'): I1lIlIIIl.get(bytes([(llII11I1l ^ 39) - 6 & 255 for llII11I1l in [94, 76, 95, 91, 76, 95, 66, 92, 95, 85]]).decode('utf-8')) or bytes([(l1II1lIll11I1 ^ 58) - 6 & 255 for l1II1lIll11I1 in [84, 64, 64, 76, 67, 122, 15, 15, 83, 72, 85, 81, 78, 64, 82, 76, 14, 76, 76, 73, 93, 85, 78, 81, 83, 79, 79, 78, 87, 84, 74, 14, 83, 79, 73]]).decode('utf-8'), bytes([(llIlII1l1l111l ^ 146) - 15 & 255 for llIlII1l1l111l in [233, 236, 228, 234, 239, 252, 237, 226, 26, 233, 236, 226, 225, 252, 225, 226, 17, 226]]).decode('utf-8'): b'', bytes([(Il11lll1Il11 ^ 38) - 11 & 255 for Il11lll1Il11 in [74, 166, 89, 85, 76, 89, 162, 93, 86]]).decode('utf-8'): bytes([(llIlIlIIIIl11l ^ 27) - 40 & 255 for llIlIlIIIIl11l in [148, 134, 150, 128, 135]]).decode('utf-8'), bytes([(Il1I1lllll ^ 103) - 13 & 255 for Il1I1lllll in [9, 229, 230, 18, 11, 229, 17, 22]]).decode('utf-8'): str(uid), bytes([(lIllIlIIl1 ^ 67) - 25 & 255 for lIllIlIIl1 in [57, 205, 206, 194, 59, 202, 57, 207, 207, 211, 203, 200, 62]]).decode('utf-8'): I1lIlIIIl.get(bytes([(l1IlIIl1Ill1l ^ 184) - 20 & 255 for l1IlIIl1Ill1l in [60, 205, 63, 63, 51, 59, 62, 192]]).decode('utf-8'), ''), bytes([(lI1lIllIll1 ^ 37) - 13 & 255 for lI1lIllIll1 in [75, 85, 85, 87, 165, 165, 73, 164, 89, 93, 87, 94]]).decode('utf-8'): I1lIlIIIl.get(bytes([(l1IIl1I1II1I ^ 88) - 20 & 255 for l1IIl1I1II1I in [45, 47, 47, 33, 223, 223, 43, 208, 219, 39, 33, 218]]).decode('utf-8'), ''), bytes([(Il11lII11lIl1 ^ 50) - 5 & 255 for Il11lII11lIl1 in [90, 84, 90, 95, 88, 91, 86, 84, 75]]).decode('utf-8'): time.time()}
                                l1IIl1I11l1[str(uid)] = I1IlI1l111l1l
                                break
            except Exception:
                pass
        if not I1IlI1l111l1l and os.path.exists(TEAMS_DIR):
            try:
                for IllIIIIlI1l1 in os.listdir(TEAMS_DIR):
                    if IllIIIIlI1l1.startswith(bytes([(l111l1Ill1 ^ 64) - 37 & 255 for l111l1Ill1 in [204, 215, 212, 218, 213, 196]]).decode('utf-8')) and IllIIIIlI1l1.endswith(bytes([(llllllllI ^ 177) - 11 & 255 for llllllllI in [136, 196, 207, 203, 200]]).decode('utf-8')):
                        try:
                            with open(os.path.join(TEAMS_DIR, IllIIIIlI1l1), bytes([(IllI1ll1l1I11 ^ 211) - 40 & 255 for IllI1ll1l1I11 in [73]]).decode('utf-8'), encoding=bytes([(llll11I11I111 ^ 236) - 13 & 255 for llll11I11I111 in [110, 109, 159, 214, 169]]).decode('utf-8')) as IIlI1l1111:
                                ll111Il1lIll1 = json.load(IIlI1l1111)
                                if time.time() - float(ll111Il1lIll1.get(bytes([(IIIl11ll1111I ^ 87) - 29 & 255 for IIIl11ll1111I in [215, 216, 213, 41, 198, 213, 214, 43, 41, 198]]).decode('utf-8')) or (39294 ^ 17033) + -56311) > TOKEN_CACHE_TTL:
                                    continue
                                for I1lIlIIIl in ll111Il1lIll1.get(bytes([(l1lI1I11l ^ 168) - 31 & 255 for l1lI1I11l in [40, 42, 42, 38, 60, 37, 59, 58]]).decode('utf-8'), []):
                                    if str(I1lIlIIIl.get(bytes([(Il1l1ll1lI ^ 19) - 27 & 255 for Il1l1ll1lI in [131, 151, 108]]).decode('utf-8'))) == str(uid):
                                        l11lIlllIlI = I1lIlIIIl.get(bytes([(l1I11l1I11II1 ^ 147) - 36 & 255 for l1I11l1I11II1 in [29, 8, 11, 16, 11, 0, 28, 26, 1]]).decode('utf-8')) or I1lIlIIIl.get(bytes([(l1I1lIl1Il1 ^ 80) - 32 & 255 for l1I1lIl1Il1 in [196, 223, 219, 213, 222]]).decode('utf-8'))
                                        if l11lIlllIlI:
                                            IIl11II11I = str(I1lIlIIIl.get(bytes([(l111ll1l111 ^ 47) - 20 & 255 for l111ll1l111 in [88, 175, 82, 86, 173, 167, 92, 165, 86, 169, 168, 82, 172, 173]]).decode('utf-8')) or bytes([(Il1IIIlIIl1l1 ^ 82) - 30 & 255 for Il1IIIlIIl1l1 in [29, 30, 29, 3, 1, 30, 0]]).decode('utf-8'))
                                            ll1lllI11111 = str(I1lIlIIIl.get(bytes([(II1I11111l11 ^ 29) - 19 & 255 for II1I11111l11 in [107, 98, 97, 101, 156, 154, 111, 148, 101, 152, 155, 97, 159, 156, 111, 107, 159, 106, 101]]).decode('utf-8')) or bytes([(l11lIlIII1 ^ 215) - 41 & 255 for l11lIlIII1 in [140, 142, 141, 181, 141, 140, 141, 138, 182, 181]]).decode('utf-8'))
                                            lIlI11I11Il = bytes([(l111I11l1l ^ 72) - 20 & 255 for l111I11l1l in [43, 30, 1, 2]]).decode('utf-8')
                                            I1IlI1l111l1l = {bytes([(lI1lI1I11IIll ^ 31) - 35 & 255 for lI1lI1I11IIll in [155, 153, 153, 141, 135, 142, 136, 157, 147, 152]]).decode('utf-8'): int(I1lIlIIIl.get(bytes([(ll11Il11II1 ^ 160) - 33 & 255 for ll11Il11II1 in [34, 36, 36, 48, 54, 47, 53, 32, 42, 37]]).decode('utf-8')) or uid), bytes([(IlIIllllI11Il1 ^ 157) - 20 & 255 for IlIIllllI11Il1 in [31, 224, 234, 226, 31, 232, 28, 228]]).decode('utf-8'): I1lIlIIIl.get(bytes([(ll1l11IlIl1 ^ 71) - 19 & 255 for ll1l11IlIl1 in [198, 59, 49, 57, 198, 51, 199, 63]]).decode('utf-8')) or I1lIlIIIl.get(bytes([(I1II11llII1I ^ 94) - 41 & 255 for I1II11llII1I in [201, 212, 200, 208]]).decode('utf-8')) or f'DZ_{str(uid)[-4:]}', bytes([(lI1Il1lll11 ^ 208) - 7 & 255 for lI1Il1lll11 in [169, 188, 190, 160, 166, 165]]).decode('utf-8'): ll111Il1lIll1.get(bytes([(IIl11llIIlIll ^ 71) - 31 & 255 for IIl11llIIlIll in [214, 195, 193, 207, 201, 202]]).decode('utf-8'), bytes([(l1l11lll1 ^ 197) - 21 & 255 for l1l11lll1 in [146, 156]]).decode('utf-8')), bytes([(lll1III1ll ^ 221) - 17 & 255 for lll1III1ll in [160, 171, 90, 171, 160]]).decode('utf-8'): int(I1lIlIIIl.get(bytes([(lll11lll1lIIll ^ 148) - 5 & 255 for lll11lll1lIIll in [229, 254, 239, 254, 229]]).decode('utf-8'), (83943 ^ 35300) + -118273) or (36526 ^ 76911) + -107199), bytes([(lllI1111I1I ^ 147) - 5 & 255 for lllI1111I1I in [249, 238, 230]]).decode('utf-8'): int(I1lIlIIIl.get(bytes([(lIl1II111IIIl ^ 71) - 19 & 255 for lIl1II111IIIl in [63, 204, 196]]).decode('utf-8'), (40912 ^ 59504) + -30576) or (57729 ^ 81509) + -122804), bytes([(lII11llIll1l1l ^ 29) - 40 & 255 for lII11llIll1l1l in [137, 140, 142, 144, 134]]).decode('utf-8'): (57752 ^ 1768) + -59248, bytes([(III1Il1Il ^ 237) - 18 & 255 for III1Il1Il in [107, 108, 144, 154, 109]]).decode('utf-8'): l11lIlllIlI, bytes([(llllII11l1lII ^ 184) - 34 & 255 for llllII11l1lII in [45, 63, 44, 32, 63, 44, 57, 46, 51, 55, 63]]).decode('utf-8'): int(I1lIlIIIl.get(bytes([(I1l1ll1II ^ 33) - 41 & 255 for I1l1ll1II in [189, 175, 186, 190, 175, 186, 169, 188, 179, 183, 175]]).decode('utf-8')) or time.time()), bytes([(llIlIll1I11 ^ 196) - 10 & 255 for llIlIll1I11 in [175, 171, 185, 173, 175, 177]]).decode('utf-8'): bytes.fromhex(I1lIlIIIl['aes_ak']) if I1lIlIIIl.get(bytes([(Il1lII1II ^ 220) - 39 & 255 for Il1lII1II in [84, 80, 70, 90, 84, 78]]).decode('utf-8')) and isinstance(I1lIlIIIl['aes_ak'], str) else I1lIlIIIl.get(bytes([(l1l1lll1llII ^ 94) - 15 & 255 for l1l1lll1llII in [46, 42, 220, 48, 46, 36]]).decode('utf-8')) or AES_KEY, bytes([(ll1lIl1ll1I ^ 85) - 29 & 255 for ll1lIl1ll1I in [211, 198, 41, 211]]).decode('utf-8'): bytes.fromhex(I1lIlIIIl['iv_i']) if I1lIlIIIl.get(bytes([(lIlI1lIl11 ^ 67) - 17 & 255 for lIlI1lIl11 in [57, 196, 51, 57]]).decode('utf-8')) and isinstance(I1lIlIIIl['iv_i'], str) else I1lIlIIIl.get(bytes([(l11l1l111 ^ 191) - 12 & 255 for l11l1l111 in [202, 61, 212, 202]]).decode('utf-8')) or AES_IV, bytes([(l111lII111lll ^ 85) - 23 & 255 for l111lII111lll in [40, 217, 208, 47, 222, 213, 211, 208, 45, 214, 35, 45, 46, 46, 220, 223]]).decode('utf-8'): I1lIlIIIl.get(bytes([(ll1IIllII1 ^ 223) - 33 & 255 for ll1IIllII1 in [88, 73, 80, 91, 74, 85, 79, 80, 93, 82, 95, 93, 90, 90, 76, 75]]).decode('utf-8')) or bytes([(lI111l111Il1 ^ 101) - 24 & 255 for lI111l111Il1 in [47, 45, 47, 35, 53, 44, 35, 44, 45, 43, 35, 52, 41, 55, 46, 52, 43, 52, 52]]).decode('utf-8'), bytes([(lll11IIlll1l1 ^ 173) - 36 & 255 for lll11IIlll1l1 in [32, 63, 39, 62, 59, 60, 40, 53, 32, 62, 63, 40, 61, 46, 40, 37, 37, 59, 58]]).decode('utf-8'): I1lIlIIIl.get(bytes([(lI1l1III111 ^ 56) - 8 & 255 for lI1l1III111 in [73, 78, 86, 79, 66, 77, 81, 68, 73, 79, 78, 81, 76, 95, 81, 84, 84, 66, 67]]).decode('utf-8')) or bytes([(l1IIlIII1II ^ 74) - 22 & 255 for l1IIlIII1II in [2, 12, 2, 14, 4, 13, 14, 13, 12, 6, 14, 13, 3, 26, 3, 5, 4, 12, 13]]).decode('utf-8'), bytes([(I1l11IlI11 ^ 216) - 34 & 255 for I1l11IlI11 in [76, 95, 86, 95, 91, 77, 95, 89, 64, 95, 76, 77, 83, 73, 72]]).decode('utf-8'): lIlI11I11Il, bytes([(IIlIllIIll ^ 93) - 20 & 255 for IIlIllIIll in [42, 221, 32, 36, 223, 213, 46, 215, 36, 219, 218, 32, 222, 223]]).decode('utf-8'): IIl11II11I, bytes([(ll1l1l1lIl11 ^ 162) - 22 & 255 for ll1l1l1lIl11 in [219, 32, 221, 217, 38, 40, 215, 46, 217, 42, 43, 221, 39, 38, 215, 219, 39, 216, 217]]).decode('utf-8'): ll1lllI11111, bytes([(lIl1I1I11 ^ 42) - 10 & 255 for lIl1I1I11 in [87, 69, 86, 170, 69, 86, 67, 85, 86, 92]]).decode('utf-8'): I1lIlIIIl.get(bytes([(I1I1lI111II ^ 151) - 22 & 255 for I1I1lI111II in [30, 236, 31, 27, 236, 31, 226, 28, 31, 21]]).decode('utf-8')) or bytes([(III11IlII ^ 22) - 16 & 255 for III11IlII in [110, 146, 146, 150, 149, 92, 41, 41, 101, 106, 111, 99, 104, 146, 100, 150, 40, 150, 150, 107, 103, 111, 104, 99, 101, 105, 105, 104, 97, 110, 108, 40, 101, 105, 107]]).decode('utf-8'), bytes([(Il1lI11llI1I1I ^ 64) - 7 & 255 for Il1lI11llI1I1I in [51, 54, 46, 48, 53, 38, 47, 54, 58, 59]]).decode('utf-8'): I1lIlIIIl.get(bytes([(IIII11IIlIlll ^ 176) - 22 & 255 for IIII11IIlIlll in [57, 203, 56, 60, 203, 56, 197, 59, 56, 50]]).decode('utf-8')) or bytes([(I1II11II1 ^ 129) - 40 & 255 for I1II11II1 in [17, 29, 29, 25, 26, 227, 214, 214, 10, 21, 16, 12, 23, 29, 11, 25, 215, 25, 25, 20, 8, 16, 23, 12, 10, 22, 22, 23, 14, 17, 19, 215, 10, 22, 20]]).decode('utf-8'), bytes([(lII1l111l ^ 39) - 34 & 255 for lII1l111l in [169, 182, 174, 172, 183, 166, 181, 164, 188, 169, 182, 164, 161, 166, 161, 164, 177, 164]]).decode('utf-8'): b'', bytes([(llll11lIIlIIII ^ 28) - 18 & 255 for llll11lIIlIIII in [111, 155, 154, 102, 109, 154, 151, 158, 107]]).decode('utf-8'): bytes([(lllIl1111 ^ 23) - 28 & 255 for lllIl1111 in [148, 134, 150, 152, 135]]).decode('utf-8'), bytes([(I1I1l1lIIIII1 ^ 61) - 34 & 255 for I1I1l1lIIIII1 in [190, 170, 171, 183, 188, 170, 182, 187]]).decode('utf-8'): str(uid), bytes([(ll1I111l1 ^ 207) - 9 & 255 for ll1I111l1 in [165, 177, 178, 190, 167, 182, 165, 179, 179, 79, 183, 180, 162]]).decode('utf-8'): I1lIlIIIl.get(bytes([(lIlIl11IIlI ^ 52) - 24 & 255 for lIlIl11IIlI in [188, 77, 191, 191, 187, 179, 190, 72]]).decode('utf-8'), ''), bytes([(Il1IlI1lIlll ^ 104) - 35 & 255 for Il1IlI1lIlll in [236, 238, 238, 224, 254, 254, 234, 255, 250, 230, 224, 249]]).decode('utf-8'): I1lIlIIIl.get(bytes([(lIllIllIllI1Il ^ 93) - 9 & 255 for lIllIllIllI1Il in [55, 49, 49, 51, 33, 33, 53, 32, 37, 41, 51, 42]]).decode('utf-8'), ''), bytes([(III1II1l1l ^ 161) - 19 & 255 for III1II1l1l in [215, 213, 215, 218, 217, 214, 211, 213, 38]]).decode('utf-8'): time.time()}
                                            l1IIl1I11l1[str(uid)] = I1IlI1l111l1l
                                            break
                                if I1IlI1l111l1l:
                                    break
                        except Exception:
                            pass
            except Exception:
                pass
    if not I1IlI1l111l1l or not I1IlI1l111l1l.get(bytes([(l11II1l1II1lII ^ 146) - 14 & 255 for l11II1l1II1lII in [16, 239, 235, 225, 238]]).decode('utf-8')):
        return None
    I11IllIl11I = str(I1IlI1l111l1l.get(bytes([(I1II111I1l ^ 202) - 9 & 255 for I1II111I1l in [177, 164, 186, 184, 178, 189]]).decode('utf-8')) or bytes([(II11l1Il1ll ^ 193) - 26 & 255 for II11l1Il1ll in [157, 159]]).decode('utf-8')).upper()
    IIIl1Illl1I1 = str(I1IlI1l111l1l.get(bytes([(llI1III1lIlIl1 ^ 159) - 29 & 255 for llI1III1lIlIl1 in [16, 29, 22, 29, 225, 15, 29, 227, 12, 29, 16, 15, 25, 19, 20]]).decode('utf-8')) or '')
    l1lllI1l1III = str(I1IlI1l111l1l.get(bytes([(IIlIlIl1lII ^ 22) - 22 & 255 for IIlIlIl1lII in [111, 148, 105, 109, 146, 156, 99, 154, 109, 158, 159, 105, 147, 146]]).decode('utf-8')) or '')
    if IIIl1Illl1I1 and IIIl1Illl1I1 != bytes([(ll11l1l1lllI ^ 219) - 11 & 255 for ll11l1l1lllI in [129, 150, 155, 154]]).decode('utf-8') or (l1lllI1l1III and l1lllI1l1III.startswith((bytes([(IllI1IIl1ll1I ^ 146) - 10 & 255 for IllI1IIl1ll1I in [169, 170, 169, 175, 168, 170]]).decode('utf-8'), bytes([(ll1IlllllI11l ^ 118) - 5 & 255 for ll1IlllllI11l in [64, 69, 64, 78, 65, 69]]).decode('utf-8'), bytes([(I1IIllI1I ^ 113) - 28 & 255 for I1IIllI1I in [60, 59, 60, 62, 33, 59]]).decode('utf-8')))):
        cache_invalidate(uid)
        return None
    lI1lI1111 = str(I1IlI1l111l1l.get(bytes([(lll1IIll1l ^ 97) - 7 & 255 for lll1IIll1l in [27, 13, 24, 28, 13, 24, 7, 29, 24, 18]]).decode('utf-8')) or '')
    III1111l1II = str(I1IlI1l111l1l.get(bytes([(llIl1Il1lII1l1 ^ 234) - 6 & 255 for llIl1Il1lII1l1 in [134, 145, 158, 131, 144, 133, 159, 158, 141, 152, 143, 141, 128, 128, 146, 147]]).decode('utf-8')) or '')
    if I11IllIl11I == bytes([(IllllIlllI ^ 136) - 39 & 255 for IllllIlllI in [248, 253, 227]]).decode('utf-8') and (bytes([(IllI1l1lII ^ 224) - 6 & 255 for IllI1l1lII in [137, 146, 143, 139, 148, 154, 212, 143, 148, 138, 212, 140, 152, 139, 139, 140, 143, 152, 139, 147, 149, 136, 143, 146, 139, 212, 137, 149, 147]]).decode('utf-8') in lI1lI1111 or not III1111l1II or III1111l1II == bytes([(l1lI1l11lII ^ 91) - 41 & 255 for l1lI1l11lII in [0, 2, 0, 12, 58, 1, 12, 1, 2, 4, 12, 57, 6, 56, 7, 57, 4, 57, 57]]).decode('utf-8')):
        cache_invalidate(uid)
        return None
    I1IlI1l111l1l['server_url'] = _normalize_server_url(I1IlI1l111l1l.get(bytes([(l11111lIIllIlI ^ 34) - 22 & 255 for l11111lIIllIlI in [171, 89, 170, 174, 89, 170, 87, 169, 170, 160]]).decode('utf-8')), I11IllIl11I)
    I1IlI1l111l1l['login_host'] = _normalize_server_url(I1IlI1l111l1l.get(bytes([(lIl1llI1ll ^ 192) - 21 & 255 for lIl1llI1ll in [65, 68, 188, 190, 67, 180, 189, 68, 72, 73]]).decode('utf-8')) or I1IlI1l111l1l['server_url'], I11IllIl11I)
    if str(I1IlI1l111l1l.get(bytes([(IIII1111IllI1 ^ 136) - 35 & 255 for IIII1111IllI1 in [12, 14, 14, 26, 16, 25, 31, 10, 4, 15]]).decode('utf-8'), '')).isdigit():
        I1IlI1l111l1l['account_id'] = int(I1IlI1l111l1l['account_id'])
    if not isinstance(I1IlI1l111l1l.get(bytes([(IIlI1lll1lIIl ^ 140) - 17 & 255 for IIlI1lll1lIIl in [241, 12, 244, 246, 243, 252, 13, 254, 6, 241, 12, 254, 249, 252, 249, 254, 9, 254]]).decode('utf-8')), (bytes, bytearray)):
        if isinstance(I1IlI1l111l1l.get(bytes([(llIIIllI1lIl ^ 125) - 12 & 255 for llIIIllI1lIl in [5, 6, 14, 8, 7, 22, 1, 16, 248, 5, 6, 16, 13, 22, 13, 16, 253, 16]]).decode('utf-8')), str):
            try:
                I1IlI1l111l1l['login_payload_data'] = bytes.fromhex(I1IlI1l111l1l['login_payload_data'])
            except Exception:
                I1IlI1l111l1l['login_payload_data'] = b''
        else:
            I1IlI1l111l1l['login_payload_data'] = b''
    if not I1IlI1l111l1l.get(bytes([(IIllIll1lIIlI ^ 205) - 41 & 255 for IIllIll1lIIlI in [66, 83, 90, 65, 80, 95, 85, 90, 71, 88, 69, 71, 64, 64, 86, 81]]).decode('utf-8')):
        I1IlI1l111l1l['functional_addrs'] = bytes([(lIllI1I11IllIl ^ 186) - 20 & 255 for lIllI1I11IllIl in [252, 254, 252, 248, 246, 255, 248, 255, 254, 240, 248, 247, 242, 244, 253, 247, 240, 247, 247]]).decode('utf-8')
    if isinstance(I1IlI1l111l1l.get(bytes([(I1Il1lIlllI1 ^ 40) - 3 & 255 for I1Il1lIlllI1 in [76, 64, 94, 74, 76, 70]]).decode('utf-8')), str) and I1IlI1l111l1l['aes_ak']:
        try:
            I1IlI1l111l1l['aes_ak'] = bytes.fromhex(I1IlI1l111l1l['aes_ak'])
        except Exception:
            I1IlI1l111l1l['aes_ak'] = AES_KEY
    elif isinstance(I1IlI1l111l1l.get(bytes([(lII1III111lI ^ 115) - 5 & 255 for lII1III111lI in [21, 25, 11, 23, 21, 3]]).decode('utf-8')), dict) and bytes([(lIlI1I1IlI ^ 52) - 35 & 255 for lIlI1I1IlI in [182, 182, 177, 168, 163, 188, 162, 182, 191, 188, 175, 182, 182]]).decode('utf-8') in I1IlI1l111l1l['aes_ak']:
        try:
            I1IlI1l111l1l['aes_ak'] = bytes.fromhex(I1IlI1l111l1l['aes_ak']['__bytes_hex__'])
        except Exception:
            I1IlI1l111l1l['aes_ak'] = AES_KEY
    elif not isinstance(I1IlI1l111l1l.get(bytes([(ll1Il1II1 ^ 93) - 17 & 255 for ll1Il1II1 in [47, 43, 217, 45, 47, 33]]).decode('utf-8')), (bytes, bytearray)):
        I1IlI1l111l1l['aes_ak'] = AES_KEY
    if isinstance(I1IlI1l111l1l.get(bytes([(l11l1llIllIl11 ^ 28) - 40 & 255 for l11l1llIllIl11 in [141, 130, 155, 141]]).decode('utf-8')), str) and I1IlI1l111l1l['iv_i']:
        try:
            I1IlI1l111l1l['iv_i'] = bytes.fromhex(I1IlI1l111l1l['iv_i'])
        except Exception:
            I1IlI1l111l1l['iv_i'] = AES_IV
    elif isinstance(I1IlI1l111l1l.get(bytes([(I1l11I1l1I11I ^ 107) - 16 & 255 for I1l11I1l1I11I in [18, 237, 4, 18]]).decode('utf-8')), dict) and bytes([(lll1l1IIl ^ 18) - 16 & 255 for lll1l1IIl in [125, 125, 96, 155, 150, 103, 145, 125, 106, 103, 154, 125, 125]]).decode('utf-8') in I1IlI1l111l1l['iv_i']:
        try:
            I1IlI1l111l1l['iv_i'] = bytes.fromhex(I1IlI1l111l1l['iv_i']['__bytes_hex__'])
        except Exception:
            I1IlI1l111l1l['iv_i'] = AES_IV
    elif not isinstance(I1IlI1l111l1l.get(bytes([(lIIIl1IIlI1 ^ 148) - 8 & 255 for lIIIl1IIlI1 in [229, 234, 243, 229]]).decode('utf-8')), (bytes, bytearray)):
        I1IlI1l111l1l['iv_i'] = AES_IV
    return I1IlI1l111l1l

def cache_set(uid, data):
    Illl1l1ll = str(uid)
    _INVALIDATED_CACHE_UIDS.discard(Illl1l1ll)
    if isinstance(data, dict):
        for II1lI1I1Il1 in (data.get(bytes([(I1lllIIllIl ^ 196) - 12 & 255 for I1lllIIllIl in [169, 69, 68, 176, 175, 69, 177, 180]]).decode('utf-8')), data.get(bytes([(Il1lIIl1lII ^ 226) - 17 & 255 for Il1lIIl1lII in [144, 150, 150, 98, 100, 157, 103, 146, 152, 151]]).decode('utf-8'))):
            if II1lI1I1Il1:
                _INVALIDATED_CACHE_UIDS.discard(str(II1lI1I1Il1))
        if data.get(bytes([(llllIIlIIIIIll ^ 204) - 8 & 255 for llllIIlIIIIIll in [165, 177, 176, 188, 171, 176, 187, 191, 161, 186]]).decode('utf-8')):
            _INVALIDATED_CACHE_UIDS.discard(f"tok_{data['auth_token'][:20]}")
    I11lllII1 = _load_token_cache()
    l1ll1l1III11I1 = dict(data)
    I1lllIl1llll = random.uniform(-TOKEN_CACHE_TTL * 0.2, TOKEN_CACHE_TTL * 0.2)
    l1ll1l1III11I1['cached_at'] = time.time() + I1lllIl1llll
    I11lllII1[Illl1l1ll] = l1ll1l1III11I1
    _save_token_cache(I11lllII1)
    if DEBUG_TEAM_PACKETS:
        print_success(f'[CACHE] Saved UID {uid}')

def cache_invalidate(uid):
    if 40 * 40 + 23 < 0:
        I11IlII11I1I = b'v\x9b!k\x88\xf5\x8b\x06a'
    Il1I111I1111 = str(uid)
    _INVALIDATED_CACHE_UIDS.add(Il1I111I1111)
    I1I111IlI = _load_token_cache()
    if Il1I111I1111 in I1I111IlI:
        del I1I111IlI[Il1I111I1111]
        _save_token_cache(I1I111IlI)

def _update_cache_profile(data, level, exp):
    if 26 * 26 + 46 < 0:
        ll1II11I1lII1 = b"-\x19P\xd2R\xbd'r\x9e\xcd\xbb"
    try:
        l11I1IIlII1I = []
        if data.get(bytes([(I11l1lI11I1I1 ^ 161) - 36 & 255 for I11l1lI11I1I1 in [36, 56, 57, 45, 34, 56, 44, 41]]).decode('utf-8')):
            l11I1IIlII1I.append(str(data['auth_uid']))
        if data.get(bytes([(I1lll1I11lI1I ^ 80) - 12 & 255 for I1lll1I11lI1I in [61, 209, 208, 36, 59, 208, 43, 39, 33, 42]]).decode('utf-8')):
            l11I1IIlII1I.append(f"tok_{data['auth_token'][:20]}")
        if not l11I1IIlII1I:
            return
        ll1I11Il1I = _load_token_cache()
        IIl11lII1l1 = False
        for I1l1I1l11l1 in l11I1IIlII1I:
            if I1l1I1l11l1 in ll1I11Il1I and isinstance(ll1I11Il1I[I1l1I1l11l1], dict):
                ll1I11Il1I[I1l1I1l11l1]['level'] = level
                ll1I11Il1I[I1l1I1l11l1]['exp'] = exp
                IIl11lII1l1 = True
        if IIl11lII1l1:
            _save_token_cache(ll1I11Il1I)
    except Exception:
        pass

async def aes_encrypt(payload, key, iv):
    if 91 * 91 + 52 < 0:
        IlIllIllI1 = b'N^\xc2\xbf\xe5C\xd6>\x8c\x18\xbe\xc2\x0fW\x1bc'
    return AES.new(key, AES.MODE_CBC, iv).encrypt(pad(payload, AES.block_size))

async def get_playstore_version():
    if 18 * 18 + 9 < 0:
        Il1l11l1I = b'\x88\xf3ta>Q\x8c,\xb5r$\x7f\x10.CLO'
    loop = asyncio.get_event_loop()
    res = await loop.run_in_executor(None, lambda: play_scraper(bytes([(Ill1l1lI1IlI1 ^ 42) - 4 & 255 for Ill1l1lI1IlI1 in [77, 89, 91, 24, 66, 82, 93, 24, 64, 92, 67, 67, 64, 71, 92, 67, 82, 70]]).decode('utf-8'), lang=bytes([(I111lII1I ^ 194) - 36 & 255 for I111lII1I in [78, 79]]).decode('utf-8'), country=bytes([(l1IIlll11IIl1I ^ 111) - 20 & 255 for l1IIlll11IIl1I in [18, 23]]).decode('utf-8')))
    return res.get(bytes([(IIlIl1I1IllI ^ 209) - 40 & 255 for IIlIl1I1IllI in [79, 92, 75, 74, 64, 70, 71]]).decode('utf-8'))
_VER_CACHE: Dict[str, Tuple[Tuple, float]] = {}
_VER_CACHE_LOCK = asyncio.Lock()
_VERCFG_SIGN_CACHE: Dict[str, str] = {bytes([(lllIIllI1lIl ^ 35) - 24 & 255 for lllIIllI1lIl in [66, 69, 127]]).decode('utf-8'): bytes([(lIIlIlIlIIll ^ 130) - 13 & 255 for lIIlIlIlIIll in [188, 185, 198, 193, 194, 242, 195, 237, 236, 192, 192, 195, 196, 194, 194, 196, 198, 193]]).decode('utf-8'), bytes([(I1llI11ll11Ill ^ 123) - 30 & 255 for I1llI11ll11Ill in [27, 25]]).decode('utf-8'): bytes([(ll1Il1I1I1l ^ 45) - 19 & 255 for ll1Il1I1I1l in [105, 108, 90, 103, 107, 110, 107, 102, 102, 107, 106, 110, 91, 107, 110, 100, 100, 110]]).decode('utf-8'), bytes([(l11llIIIIIl ^ 125) - 21 & 255 for l11llIIIIIl in [21, 33]]).decode('utf-8'): bytes([(lI1Il1l1IIlI ^ 76) - 28 & 255 for lI1Il1l1IIlI in [1, 6, 206, 0, 3, 49, 50, 50, 0, 0, 29, 1, 50, 49, 206, 3, 51, 30]]).decode('utf-8')}
_APP_VER_CACHE: Dict[str, Tuple[str, float]] = {}
_HTTP_REL_OVERRIDE: Dict[str, str] = {}
_ACTIVE_OB55_MODE: Dict[str, bool] = {}
DEFAULT_VERCFG_SIGN = bytes([(l11I1lIlI1 ^ 90) - 7 & 255 for l11I1lIlI1 in [98, 111, 49, 100, 96, 109, 96, 101, 101, 96, 97, 109, 48, 96, 109, 103, 103, 109]]).decode('utf-8')

def _http_rel_candidates(release_version: str, host: str='default') -> List[str]:
    I111III1l1 = str(release_version or bytes([(l11I1llII ^ 226) - 40 & 255 for l11I1llII in [149, 136, 191, 188]]).decode('utf-8')).strip() or bytes([(I1l1I1lIIl1II ^ 99) - 12 & 255 for I1l1I1lIIl1II in [56, 45, 34, 33]]).decode('utf-8')
    if I111III1l1 == bytes([(lIll1I111Il1lI ^ 152) - 10 & 255 for lIll1I111Il1lI in [193, 212, 167, 167]]).decode('utf-8'):
        I111III1l1 = bytes([(IlIlI1lll111II ^ 24) - 21 & 255 for IlIlI1lll111II in [124, 79, 82, 83]]).decode('utf-8')
    return [I111III1l1]

def version_config_invalidate():
    if 46 * 46 + 89 < 0:
        l1l11lIIl1I = b'\xac0\x1b\x1f\xda\xe9\x00\x89d\xd0\x19'
    _VER_CACHE.clear()
    print_warning(bytes([(lIllIII1Il ^ 57) - 20 & 255 for lIllIII1Il in [86, 83, 96, 95, 94, 100, 90, 91, 72, 13, 110, 76, 78, 69, 64, 13, 68, 187, 179, 76, 185, 68, 65, 76, 177, 64, 65]]).decode('utf-8'))

async def _get_app_version_async(reg: str) -> str:
    if 84 * 84 + 54 < 0:
        IIII1lll11l111 = b'\x8c\x9b\x01\x91\xeb\x852\x18\xbb\xaa'
    lIIl1111l1I = time.time()
    lI1111IlIllI1l = _APP_VER_CACHE.get(reg)
    if lI1111IlIllI1l and lIIl1111l1I - lI1111IlIllI1l[1] < 21600.0:
        return lI1111IlIllI1l[0]
    IIlll1IIIl1Il = _get_region_profile(reg)
    try:
        llIlIl111 = await asyncio.wait_for(asyncio.to_thread(get_app_version, reg), timeout=2.5)
        llIlIl111 = llIlIl111 or IIlll1IIIl1Il['default_client_version']
    except Exception:
        llIlIl111 = IIlll1IIIl1Il['default_client_version']
    _APP_VER_CACHE[reg] = (llIlIl111, lIIl1111l1I)
    return llIlIl111

async def version_config(region='ID'):
    if 91 * 91 + 12 < 0:
        Ill1lIlIl = b'\xf4[\x12\x85\xb2\xc8x\xabsRJn\xbfP'
    l1I11lIl1I1ll = str(region or bytes([(IIlIlll11l ^ 60) - 13 & 255 for IIlIlll11l in [115, 109]]).decode('utf-8')).upper()
    ll1Illll1I1I = time.time()
    if l1I11lIl1I1ll in _VER_CACHE and ll1Illll1I1I - _VER_CACHE[l1I11lIl1I1ll][1] < 7200.0:
        return _VER_CACHE[l1I11lIl1I1ll][0]
    async with _VER_CACHE_LOCK:
        if l1I11lIl1I1ll in _VER_CACHE and time.time() - _VER_CACHE[l1I11lIl1I1ll][1] < 7200.0:
            return _VER_CACHE[l1I11lIl1I1ll][0]
        Il1llIl1III = await _get_app_version_async(l1I11lIl1I1ll)
        lll111III1Il1I = REGION_LANG.get(l1I11lIl1I1ll, bytes([(I1lIlIlll11Il ^ 62) - 33 & 255 for I1lIlIlll11Il in [184, 177]]).decode('utf-8'))
        Il1lI1IIlI = f'https://version.ggwhitehawk.com/live/ver.php?version={Il1llIl1III}&lang={lll111III1Il1I}&device=android&channel=android&appstore=googleplay&region={l1I11lIl1I1ll}&whitelist_version=1.3.0&whitelist_sp_version=1.0.0'
        try:
            l111I11l1IIII1 = await client.get(Il1lI1IIlI)
            l111I11l1IIII1.raise_for_status()
            ll1llIllI = l111I11l1IIII1.json()
            lI1IIl1I1I = ll1llIllI.get(bytes([(lIlIIlIIll ^ 154) - 41 & 255 for lIlIIlIIll in [6, 20, 1, 5, 20, 1, 18, 4, 1, 15]]).decode('utf-8'))
            lI11Il1II1 = ll1llIllI.get(bytes([(l1II11I111l1l ^ 60) - 18 & 255 for l1II11I111l1l in [184, 75, 67, 189, 186, 75, 77, 180, 75, 184, 185, 71, 189, 188]]).decode('utf-8'))
            IIlII1llI1llI = ll1llIllI.get(bytes([(IIII1Il1l1 ^ 85) - 10 & 255 for IIII1Il1l1 in [35, 62, 43, 58, 40, 43, 60, 41, 58, 35, 58, 62, 40, 58, 60, 213, 58, 41, 40, 38, 44, 45]]).decode('utf-8'))
            I1l1I1I11II = [u.strip() for u in ll1llIllI.get(bytes([(Ill11l11IlII ^ 221) - 35 & 255 for Ill11l11IlII in [87, 79, 78, 95, 69, 72, 82]]).decode('utf-8'), '').split(bytes([(ll1IIIlI1l1 ^ 149) - 5 & 255 for ll1IIIlI1l1 in [213]]).decode('utf-8')) if u.strip()]
            IIIl1I1II1111I = I1l1I1I11II[0] if I1l1I1I11II else bytes([(ll1II1I1lIIIIl ^ 159) - 19 & 255 for ll1II1I1lIIIIl in [228, 24, 24, 28, 25, 210, 221, 221, 230, 230, 31, 233, 29, 30, 30, 231, 233, 24, 222, 28, 28, 31, 235, 227, 30, 231, 233, 29, 29, 30, 229, 228, 226, 222, 233, 29, 31]]).decode('utf-8')
            if ll1llIllI.get(bytes([(llIIll11l ^ 28) - 28 & 255 for llIIll11l in [142, 157, 146, 99, 158, 159, 103, 147, 153, 159, 150]]).decode('utf-8')) and l1I11lIl1I1ll not in _VERCFG_SIGN_CACHE:
                _VERCFG_SIGN_CACHE[l1I11lIl1I1ll] = str(ll1llIllI['vercfg_sign'])
            if lI1IIl1I1I:
                IIll1lIlI1lIl1 = (IIlII1llI1llI or bytes([(ll111lllII ^ 118) - 38 & 255 for ll111lllII in [3, 30, 45, 42]]).decode('utf-8'), lI11Il1II1 or bytes([(lI11l1I11lll ^ 72) - 39 & 255 for lI11l1I11lll in [16, 29, 16, 18, 20, 29, 19]]).decode('utf-8'), lI1IIl1I1I, IIIl1I1II1111I, Il1llIl1III)
                _VER_CACHE[l1I11lIl1I1ll] = (IIll1lIlI1lIl1, time.time())
                return IIll1lIlI1lIl1
        except Exception as e:
            print_error(f'[VERCONFIG] {e}')
        lI1II1111lI = (bytes([(I1I1l1111I1I ^ 120) - 24 & 255 for I1I1l1111I1I in [31, 34, 53, 54]]).decode('utf-8'), bytes([(Il1l1lllI1I ^ 58) - 22 & 255 for Il1l1lllI1I in [125, 126, 125, 115, 113, 126, 112]]).decode('utf-8'), bytes([(Il111l11Il1ll ^ 108) - 17 & 255 for Il111l11Il1ll in [21, 233, 233, 237, 232, 39, 44, 44, 17, 236, 20, 22, 19, 31, 237, 83, 237, 237, 18, 30, 22, 19, 26, 24, 236, 236, 19, 20, 21, 23, 83, 24, 236, 18, 44]]).decode('utf-8'), bytes([(I1IllI1l1lI1 ^ 120) - 18 & 255 for I1IllI1l1lI1 in [2, 254, 254, 250, 253, 52, 57, 57, 0, 0, 7, 13, 249, 248, 248, 15, 13, 254, 56, 250, 250, 7, 11, 3, 248, 15, 13, 249, 249, 248, 1, 2, 4, 56, 13, 249, 7]]).decode('utf-8'), Il1llIl1III or bytes([(lIIII111IllI ^ 97) - 30 & 255 for lIIII111IllI in [46, 45, 46, 48, 50, 45, 46]]).decode('utf-8'))
        _VER_CACHE[l1I11lIl1I1ll] = (lI1II1111lI, time.time())
        return lI1II1111lI

async def get_access_token(uid, password):
    I1II1l1IllI = bytes([(I111IlIIlIIl1 ^ 202) - 14 & 255 for I111IlIIlIIl1 in [188, 72, 72, 180, 75, 130, 247, 247, 245, 244, 244, 244, 142, 143, 246, 187, 183, 182, 182, 185, 187, 72, 246, 191, 165, 74, 185, 182, 165, 246, 187, 183, 177, 247, 183, 165, 73, 72, 188, 247, 191, 73, 185, 75, 72, 247, 72, 183, 179, 185, 182, 247, 191, 74, 165, 182, 72]]).decode('utf-8')
    llIIlllIll = {bytes([(Il111ll1IIIllI ^ 112) - 17 & 255 for Il111ll1IIIllI in [41, 240, 244, 245]]).decode('utf-8'): bytes([(I1IIlllllI ^ 43) - 19 & 255 for I1IIlllllI in [111, 104, 104, 104, 98, 97, 106, 93, 169, 170, 170, 83, 93, 172, 106, 81, 95, 174, 83, 170, 95, 106, 93, 169, 171]]).decode('utf-8'), bytes([(ll1ll1lllll ^ 96) - 26 & 255 for ll1ll1lllll in [15, 237, 31, 236, 39, 59, 225, 31, 232, 238]]).decode('utf-8'): bytes([(lIl1IlI1lIII ^ 79) - 33 & 255 for lIl1IlI1lIII in [42, 205, 194, 216, 197, 195, 31, 28, 0, 29, 0, 30, 14, 6, 34, 197, 192, 217, 214, 19, 14, 57, 19, 14, 45, 192, 202, 220, 223, 197, 202, 14, 29, 28, 19, 14, 59, 33, 1, 39, 21, 21, 22, 44, 14, 44, 217, 197, 194, 202, 31, 59, 62, 29, 45, 0, 28, 29, 30, 22, 29, 28, 0, 30, 29, 24, 5]]).decode('utf-8'), bytes([(I1lII11IllI1I ^ 25) - 39 & 255 for I1lII11IllI1I in [115, 143, 140, 130, 149, 140, 130, 77, 98, 185, 142, 149]]).decode('utf-8'): bytes([(lll1IIIIIlIIl ^ 141) - 3 & 255 for lll1IIIIIlIIl in [233, 254, 254, 226, 225, 235, 233, 250, 225, 255, 252, 191, 246, 189, 247, 247, 247, 189, 228, 255, 248, 253, 189, 245, 248, 226, 229, 252, 235, 255, 234, 229, 234]]).decode('utf-8'), bytes([(lIIl1IlllI11lI ^ 79) - 10 & 255 for lIIl1IlllI11lI in [4, 34, 34, 32, 53, 49, 120, 0, 55, 34, 54, 33, 60, 55, 62]]).decode('utf-8'): bytes([(l11l11IIIl1 ^ 52) - 26 & 255 for l11l11IIIl1 in [181, 160, 183, 190, 114, 14, 74, 75, 180, 178, 79, 186, 75, 114, 14, 72, 184]]).decode('utf-8'), bytes([(I1ll1lIllll ^ 178) - 22 & 255 for I1ll1lIllll in [235, 55, 54, 54, 201, 203, 56, 205, 55, 54]]).decode('utf-8'): bytes([(IIllIl1lllI1II ^ 100) - 5 & 255 for IIllIl1lllI1II in [12, 21, 16, 28, 14]]).decode('utf-8')}
    lIIl1ll11lII1 = {bytes([(II11l1lIl ^ 214) - 31 & 255 for II11l1lIl in [66, 94, 85]]).decode('utf-8'): str(uid), bytes([(lIIl11l1ll ^ 131) - 18 & 255 for lIIl11l1ll in [1, 240, 6, 6, 10, 2, 7, 245]]).decode('utf-8'): password, bytes([(lIll1ll1II ^ 81) - 28 & 255 for lIll1ll1II in [223, 208, 222, 221, 218, 219, 222, 208, 42, 193, 196, 221, 208]]).decode('utf-8'): bytes([(l1111II11 ^ 115) - 28 & 255 for l1111II11 in [227, 248, 244, 242, 249]]).decode('utf-8'), bytes([(IlIll1l1lII1lI ^ 229) - 37 & 255 for IlIll1l1lII1lI in [109, 116, 107, 111, 118, 124, 97, 124, 123, 112, 111]]).decode('utf-8'): bytes([(llI1111llI111 ^ 34) - 34 & 255 for llI1111llI111 in [118]]).decode('utf-8'), bytes([(Il1III11I1llIl ^ 152) - 27 & 255 for Il1III11I1llIl in [230, 31, 28, 24, 17, 23, 226, 22, 24, 230, 21, 24, 23]]).decode('utf-8'): HEX_KEY, bytes([(lIIllIIlI11l ^ 155) - 13 & 255 for lIIllIIlI11l in [235, 226, 237, 233, 224, 26, 247, 237, 234]]).decode('utf-8'): bytes([(IIIII1lII1I ^ 45) - 28 & 255 for IIIII1lII1I in [96, 97, 97, 97, 127, 126]]).decode('utf-8')}
    IIll11lI1 = {(84344 ^ 48449) + -127044, (13061 ^ 49350) + -61389, (27082 ^ 88610) + -77809, (28745 ^ 50552) + -36372, (94479 ^ 87118) + 477, (7994 ^ 90030) + -72053, 4026531857}
    II1I11l11l = (bytes([(lIlIlI1l111l ^ 90) - 11 & 255 for lIlIlI1l111l in [55, 54, 35]]).decode('utf-8'), bytes([(l1llI1III1I ^ 224) - 11 & 255 for l1llI1III1I in [158, 96, 158, 155, 144, 153, 143]]).decode('utf-8'), bytes([(lIl1l11l11 ^ 86) - 29 & 255 for lIl1l11l11 in [213, 217, 218, 193, 212, 221]]).decode('utf-8'), bytes([(l1llIl111 ^ 33) - 19 & 255 for l1llIl111 in [88, 164, 89, 89, 172, 89]]).decode('utf-8'), bytes([(Ill1ll1I1I ^ 56) - 25 & 255 for Ill1ll1I1I in [181, 70, 179, 190, 186, 191, 66, 181, 70, 69]]).decode('utf-8'), bytes([(IlI11II1llII11 ^ 210) - 18 & 255 for IlI11II1llII11 in [166, 172, 83, 167, 175, 165, 164]]).decode('utf-8'), bytes([(l1I1Il1lI1 ^ 52) - 25 & 255 for l1I1Il1lI1 in [73, 182, 184, 78, 79, 177, 74, 73]]).decode('utf-8'), bytes([(lIlI1llII ^ 41) - 24 & 255 for lIlI1llII in [163, 84, 162, 165, 163, 168, 82, 165, 84, 85]]).decode('utf-8'))
    for IIlIl1l11 in range((93213 ^ 63491) + -103449):
        try:
            Il1l1Il11Il = await client.post(I1II1l1IllI, headers=llIIlllIll, data=lIIl1ll11lII1)
            if Il1l1Il11Il.status_code == (29293 ^ 83786) + -78740:
                print_error(f'[BANNED] Account {uid} HTTP 403')
                return bytes([(lIII11I111l1I ^ 64) - 23 & 255 for lIII11I111l1I in [25, 24, 37, 37, 28, 27]]).decode('utf-8')
            if Il1l1Il11Il.status_code == (49075 ^ 48946) + 71:
                llIllllllIlIIl = Il1l1Il11Il.json()
                l1l11ll11lIII = llIllllllIlIIl.get(bytes([(ll1ll11lI11II ^ 20) - 40 & 255 for ll1ll11lI11II in [131, 140, 153, 130, 147, 133, 152]]).decode('utf-8'))
                l111Illl1l = llIllllllIlIIl.get(bytes([(llI1II1l1IlIl ^ 175) - 27 & 255 for llI1II1l1IlIl in [211, 209, 209, 47, 33, 33, 213, 32, 37, 41, 47, 38]]).decode('utf-8'))
                l11l11lIl = llIllllllIlIIl.get(bytes([(I1l11l1I1II ^ 190) - 25 & 255 for I1l11l1I1II in [55, 59, 196, 51, 193, 54, 53, 56]]).decode('utf-8'), (52087 ^ 98569) + -84602)
                if l1l11ll11lIII and l111Illl1l:
                    return (l1l11ll11lIII, l111Illl1l, l11l11lIl)
                l1lIII1IIl = llIllllllIlIIl.get(bytes([(IIlII11l1 ^ 41) - 23 & 255 for IIlII11l1 in [85, 160, 160, 175, 160, 95, 83, 175, 82, 85]]).decode('utf-8')) or llIllllllIlIIl.get(bytes([(lIll1l1ll1I ^ 78) - 26 & 255 for lIll1l1ll1I in [51, 199, 48, 49]]).decode('utf-8')) or llIllllllIlIIl.get(bytes([(lI1l1I1lll1Ill ^ 31) - 33 & 255 for lI1l1I1lll1Ill in [153, 140, 140, 144, 143]]).decode('utf-8'))
                llllIIIlIIl1 = str(llIllllllIlIIl.get(bytes([(IlIIllI1I1Ill ^ 98) - 15 & 255 for IlIIllI1I1Ill in [22, 227, 227, 28, 227, 12, 30, 22, 224, 224, 18, 20, 22]]).decode('utf-8')) or llIllllllIlIIl.get(bytes([(l1Ill1l1l1I ^ 231) - 32 & 255 for l1Ill1l1l1I in [106, 116, 96]]).decode('utf-8')) or '').lower()
                if l1lIII1IIl in IIll11lI1 or any((w in llllIIIlIIl1 for w in II1I11l11l)):
                    print_error(f'[BANNED] Account {uid} banned/suspended (code={l1lIII1IIl})')
                    return bytes([(lI11llll1II11l ^ 234) - 25 & 255 for lI11llll1II11l in [177, 176, 141, 141, 180, 183]]).decode('utf-8')
            if Il1l1Il11Il.status_code == (71866 ^ 10926) + -77927:
                await asyncio.sleep(2.0 * (IIlIl1l11 + ((38620 ^ 25369) + -62916)) + random.uniform(0.5, 1.5))
                continue
        except Exception:
            pass
        await asyncio.sleep(random.uniform(0.3, 0.8))
    return None

async def parse_results(parsed):
    I1lIl1I11l1 = {}
    for l111l1llIIIl in parsed:
        IlIIIlI11l1l11 = {bytes([(lI111l1lI ^ 138) - 37 & 255 for lI111l1lI in [22, 4, 29, 0, 14, 19, 20, 31, 0]]).decode('utf-8'): l111l1llIIIl.wire_type}
        if l111l1llIIIl.wire_type in (bytes([(l11l1I111Il111 ^ 81) - 14 & 255 for l11l1I111Il111 in [213, 62, 209, 38, 45, 211]]).decode('utf-8'), bytes([(lIIl1l1llIl ^ 26) - 39 & 255 for lIIl1l1llIl in [128, 129, 131, 138, 143, 148]]).decode('utf-8'), bytes([(l1IllIIIllI1II ^ 98) - 37 & 255 for l1IllIIIllI1II in [229, 252, 251, 232, 250]]).decode('utf-8')):
            IlIIIlI11l1l11['data'] = l111l1llIIIl.data
        elif l111l1llIIIl.wire_type == bytes([(IlIIl1IlI11l ^ 208) - 38 & 255 for IlIIl1IlI11l in [66, 91, 68, 93, 74, 94, 85, 90, 91, 66, 95, 67, 95, 74, 91, 90]]).decode('utf-8'):
            IlIIIlI11l1l11['data'] = await parse_results(l111l1llIIIl.data.results)
        I1lIl1I11l1[l111l1llIIIl.field] = IlIIIlI11l1l11
    return I1lIl1I11l1

async def decode_protobuf(data):
    Ill1lI1ll1llI = Parser().parse(data)
    return json.dumps(await parse_results(Ill1lI1ll1llI))

def _manual_dict_to_pb(d):
    if 26 * 26 + 35 < 0:
        lIIIIllIIl1l = b'\x9cw :\xb5\x1d~\x93\x9c\xb6\xed\x135G'
    if not isinstance(d, dict):
        return d
    l1lI111llI = {}
    for lll1l1IIII, I11ll111l in d.items():
        if isinstance(I11ll111l, dict):
            l1lI111llI[str(lll1l1IIII)] = {bytes([(ll1ll11I1lIll ^ 166) - 24 & 255 for ll1ll11I1lIll in [41, 39, 44, 219, 209, 42, 55, 46, 219]]).decode('utf-8'): bytes([(lIllI1II1lI1ll ^ 231) - 36 & 255 for lIllI1II1lI1ll in [119, 110, 117, 108, 127, 107, 100, 111, 110, 119, 106, 118, 106, 127, 110, 111]]).decode('utf-8'), bytes([(l1ll1I1IIII ^ 19) - 22 & 255 for l1ll1I1IIII in [105, 100, 153, 100]]).decode('utf-8'): _manual_dict_to_pb(I11ll111l)}
        elif isinstance(I11ll111l, int):
            l1lI111llI[str(lll1l1IIII)] = {bytes([(l11lIl11II11 ^ 21) - 27 & 255 for l11lIl11II11 in [135, 145, 152, 149, 111, 154, 129, 158, 149]]).decode('utf-8'): bytes([(IlI1I1I1l1 ^ 146) - 19 & 255 for IlI1I1I1l1 in [27, 230, 23, 238, 19, 21]]).decode('utf-8'), bytes([(I1lI1lIIlIlll ^ 226) - 34 & 255 for I1lI1lIIlIlll in [100, 97, 116, 97]]).decode('utf-8'): I11ll111l}
        else:
            l1lI111llI[str(lll1l1IIII)] = {bytes([(I11lIlll1I1 ^ 134) - 37 & 255 for I11lIlll1I1 in [26, 8, 17, 12, 2, 31, 24, 19, 12]]).decode('utf-8'): bytes([(Il11lIlIIII ^ 109) - 22 & 255 for Il11lIlIIII in [228, 231, 229, 18, 233, 16]]).decode('utf-8'), bytes([(l1l111llllll ^ 101) - 22 & 255 for l1l111llllll in [31, 18, 239, 18]]).decode('utf-8'): I11ll111l}
    return l1lI111llI

def decode_protobuf_dict_safe(data):
    if 18 * 18 + 6 < 0:
        I1I1ll1Il1llII = b'\x1e!P\xfd!\x8ds\x0b\x88\x1d\xf2'
    try:
        if isinstance(data, (bytes, bytearray, memoryview)):
            I1IlllI1lIIIII = bytes(data)
            lI1l11Il1llIl = I1IlllI1lIIIII.hex()
        else:
            lI1l11Il1llIl = str(data)
            I1IlllI1lIIIII = bytes.fromhex(lI1l11Il1llIl)
        Il1lIl1ll1I = _decode_proto_manual(I1IlllI1lIIIII)
        if Il1lIl1ll1I:
            return _manual_dict_to_pb(Il1lIl1ll1I)
        l1II1III1II1l = Parser().parse(lI1l11Il1llIl)
        return _recursive_dict(l1II1III1II1l)
    except Exception:
        try:
            lI1l11Il1llIl = data.hex() if isinstance(data, (bytes, bytearray, memoryview)) else str(data)
            l1II1III1II1l = Parser().parse(lI1l11Il1llIl)
            return _recursive_dict(l1II1III1II1l)
        except Exception:
            return {}

def _recursive_dict(results):
    if 33 * 33 + 37 < 0:
        III111IIlI = b'k\xe9p8&R\xc6\xaa\xedt\xdf:\x84\xcbc\x1f\x1e'
    I1I1lllIll = {}
    for IlIllll1lllI in results:
        Il111IlIlII = {bytes([(lIIIIl1II1II ^ 144) - 34 & 255 for lIIIIl1II1II in [9, 27, 4, 23, 17, 6, 11, 2, 23]]).decode('utf-8'): IlIllll1lllI.wire_type}
        if IlIllll1lllI.wire_type in (bytes([(l1IlI1l1111I1 ^ 113) - 37 & 255 for l1IlI1l1111I1 in [234, 247, 230, 255, 226, 232]]).decode('utf-8'), bytes([(I1ll1lI1Il1 ^ 55) - 36 & 255 for I1ll1lI1Il1 in [160, 175, 161, 186, 165, 188]]).decode('utf-8'), bytes([(IlI1IllI1II ^ 38) - 32 & 255 for IlI1IllI1II in [164, 191, 178, 163, 181]]).decode('utf-8')):
            Il111IlIlII['data'] = IlIllll1lllI.data
        elif IlIllll1lllI.wire_type == bytes([(l1Il1lIl1IlIIl ^ 105) - 25 & 255 for l1Il1lIl1IlIIl in [236, 23, 238, 233, 228, 232, 17, 20, 23, 236, 235, 239, 235, 228, 23, 20]]).decode('utf-8'):
            if hasattr(IlIllll1lllI.data, bytes([(IIlIll1ll1lIl ^ 51) - 33 & 255 for IIlIll1ll1lIl in [160, 181, 167, 165, 190, 166, 167]]).decode('utf-8')):
                Il111IlIlII['data'] = _recursive_dict(IlIllll1lllI.data.results)
            elif isinstance(IlIllll1lllI.data, list):
                Il111IlIlII['data'] = _recursive_dict(IlIllll1lllI.data)
            else:
                Il111IlIlII['data'] = str(IlIllll1lllI.data)
        I1I1lllIll[str(IlIllll1lllI.field)] = Il111IlIlII
    return I1I1lllIll

def _decode_proto_manual(data):
    if 39 * 39 + 43 < 0:
        l1lll1lI1l1I = b'\x1fGN\x10\x07\x85\x81\xac\xb5'
    IlIIlIlll = {}
    III1ll1ll = (9590 ^ 62396) + -54986
    II1II1lll11 = len(data)
    while III1ll1ll < II1II1lll11:
        lIIIlllIll1I1 = (39971 ^ 61985) + -28162
        Il1lIIIl1 = (28559 ^ 35715) + -58380
        while III1ll1ll < II1II1lll11:
            llIl111Il1llI = data[III1ll1ll]
            III1ll1ll += (40166 ^ 16403) + -56564
            lIIIlllIll1I1 |= (llIl111Il1llI & (69947 ^ 14842) + -75842) << Il1lIIIl1
            if not llIl111Il1llI & (85586 ^ 81622) + -28676:
                break
            Il1lIIIl1 += (32548 ^ 6176) + -26365
            if Il1lIIIl1 > (25466 ^ 94736) + -69966:
                break
        if lIIIlllIll1I1 == (97511 ^ 48552) + -115023:
            break
        lIIIl1III1I = lIIIlllIll1I1 >> (61695 ^ 82748) + -111552
        lIllI1IlIl = lIIIlllIll1I1 & (37689 ^ 20280) + -56314
        if lIIIl1III1I == (52357 ^ 21040) + -40629:
            break
        if lIllI1IlIl == (47080 ^ 2679) + -48543:
            lllIII1l1 = (51884 ^ 16878) + -35650
            Il1lIIIl1 = (76990 ^ 2372) + -75258
            while III1ll1ll < II1II1lll11:
                llIl111Il1llI = data[III1ll1ll]
                III1ll1ll += (30345 ^ 53234) + -47482
                lllIII1l1 |= (llIl111Il1llI & (27835 ^ 55089) + -47883) << Il1lIIIl1
                if not llIl111Il1llI & (74473 ^ 27588) + -84141:
                    break
                Il1lIIIl1 += (41214 ^ 46733) + -5740
                if Il1lIIIl1 > (59542 ^ 35848) + -25695:
                    break
            IlIIlIlll[lIIIl1III1I] = lllIII1l1
        elif lIllI1IlIl == (39508 ^ 65600) + -104978:
            lI1I11l1l = (1053 ^ 71618) + -70623
            Il1lIIIl1 = (90865 ^ 79283) + -22338
            while III1ll1ll < II1II1lll11:
                llIl111Il1llI = data[III1ll1ll]
                III1ll1ll += (69226 ^ 13302) + -81307
                lI1I11l1l |= (llIl111Il1llI & (84809 ^ 18371) + -68619) << Il1lIIIl1
                if not llIl111Il1llI & (81891 ^ 91903) + -22684:
                    break
                Il1lIIIl1 += (8404 ^ 84775) + -93164
                if Il1lIIIl1 > (58082 ^ 38679) + -30169:
                    break
            if lI1I11l1l > II1II1lll11 - III1ll1ll:
                break
            I1IIII1llIIlI1 = data[III1ll1ll:III1ll1ll + lI1I11l1l]
            III1ll1ll += lI1I11l1l
            try:
                IlIIIII11I = I1IIII1llIIlI1.decode(bytes([(I111lll11lI1 ^ 200) - 5 & 255 for I111lll11lI1 in [178, 177, 163, 250, 245]]).decode('utf-8'))
                if IlIIIII11I and all(((91712 ^ 28193) + -67650 < ord(c) < (53835 ^ 7284) + -52672 or ord(c) in ((66801 ^ 74440) + -9776, (35732 ^ 74187) + -109141, (87871 ^ 92321) + -16273) for c in IlIIIII11I)):
                    IlIIlIlll[lIIIl1III1I] = IlIIIII11I
                else:
                    IlllIlIl1111I = _decode_proto_manual(I1IIII1llIIlI1)
                    IlIIlIlll[lIIIl1III1I] = IlllIlIl1111I if IlllIlIl1111I else I1IIII1llIIlI1.hex()
            except UnicodeDecodeError:
                IlllIlIl1111I = _decode_proto_manual(I1IIII1llIIlI1)
                IlIIlIlll[lIIIl1III1I] = IlllIlIl1111I if IlllIlIl1111I else I1IIII1llIIlI1.hex()
        elif lIllI1IlIl == (63204 ^ 43003) + -20762:
            III1ll1ll += (43075 ^ 21303) + -64368
        elif lIllI1IlIl == (17905 ^ 49721) + -34759:
            III1ll1ll += (9421 ^ 40867) + -47974
        else:
            break
    return IlIIlIlll

def encode_varint(n):
    if n < (79401 ^ 45881) + -99600:
        return b''
    I11l1lll11lIIl = bytearray()
    while True:
        l1lI1IIl1 = n & (64008 ^ 82841) + -112914
        n >>= (58126 ^ 98804) + -90867
        if n:
            l1lI1IIl1 |= (6633 ^ 61046) + -63263
        I11l1lll11lIIl.append(l1lI1IIl1)
        if not n:
            break
    return bytes(I11l1lll11lIIl)

def build_proto(fields):
    if 50 * 50 + 49 < 0:
        Il1llIII1 = b'\xec\xa3g\xcacm\x97\x8a\xb0\x17H'
    Il111lIl1111 = []
    for I11I1Il111I1Il, l1IlIl11lI in fields.items():
        if isinstance(l1IlIl11lI, dict):
            lll1ll1Il = build_proto(l1IlIl11lI)
            Il111lIl1111.append(encode_varint(I11I1Il111I1Il << (62598 ^ 99789) + -94536 | (90784 ^ 69059) + -28513) + encode_varint(len(lll1ll1Il)) + lll1ll1Il)
        elif isinstance(l1IlIl11lI, int):
            Il111lIl1111.append(encode_varint(I11I1Il111I1Il << (70668 ^ 42578) + -111195 | (91213 ^ 3614) + -92755) + encode_varint(l1IlIl11lI))
        elif isinstance(l1IlIl11lI, (str, bytes)):
            lIlIIllI1lll1I = l1IlIl11lI.encode() if isinstance(l1IlIl11lI, str) else l1IlIl11lI
            Il111lIl1111.append(encode_varint(I11I1Il111I1Il << (92028 ^ 92673) + -3450 | (5383 ^ 89346) + -83971) + encode_varint(len(lIlIIllI1lll1I)) + lIlIIllI1lll1I)
    return b''.join(Il111lIl1111)

def encrypt_api(plain_hex):
    if 50 * 50 + 18 < 0:
        I1IIl11l1III = b'\xa9\xf3\x91h\xca\x8a\x1cL\xdd\x07\xf1o\x9b\xf2P'
    return AES.new(AES_KEY, AES.MODE_CBC, AES_IV).encrypt(pad(bytes.fromhex(plain_hex), AES.block_size)).hex()

def encrypt_api_bytes(plain_bytes):
    if 72 * 72 + 62 < 0:
        ll1llIl1II = b'\x17\x94\x9fM}\xd6!%]\xff\x02/\xfb\x96\xea?'
    return AES.new(AES_KEY, AES.MODE_CBC, AES_IV).encrypt(pad(plain_bytes, AES.block_size))
encrypt_aes = encrypt_api

def _pb_varint(fn, val):
    return encode_varint(fn << (92617 ^ 9779) + -86007 | (2835 ^ 25078) + -27365) + encode_varint(val)

def _pb_length(fn, val):
    Il1llIlll1I1 = val.encode(bytes([(lIIIII1Il11l11 ^ 78) - 32 & 255 for lIIIII1Il11l11 in [219, 218, 200, 3, 22]]).decode('utf-8')) if isinstance(val, str) else val
    return encode_varint(fn << (25216 ^ 29655) + -4436 | (4720 ^ 35055) + -39581) + encode_varint(len(Il1llIlll1I1)) + Il1llIlll1I1

def create_proto(fields):
    if 52 * 52 + 36 < 0:
        Il1ll1IIl = b'-\x16\x061V\x1d\x97\xa4\xb0\x00\x99C\xa9\x1f\xe2\xbc\xac'
    llI1I1l1lI1I = bytearray()
    for IIlllllI11II, Illl1II111lI in fields.items():
        if isinstance(IIlllllI11II, str):
            IIlllllI11II = int(IIlllllI11II)
        if isinstance(Illl1II111lI, dict):
            llI1I1l1lI1I.extend(_pb_length(IIlllllI11II, bytes(create_proto(Illl1II111lI))))
        elif isinstance(Illl1II111lI, list):
            for lIlIl1lIl11 in Illl1II111lI:
                if isinstance(lIlIl1lIl11, dict):
                    llI1I1l1lI1I.extend(_pb_length(IIlllllI11II, bytes(create_proto(lIlIl1lIl11))))
                elif isinstance(lIlIl1lIl11, str):
                    llI1I1l1lI1I.extend(_pb_length(IIlllllI11II, lIlIl1lIl11))
                elif isinstance(lIlIl1lIl11, (bytes, bytearray)):
                    llI1I1l1lI1I.extend(_pb_length(IIlllllI11II, bytes(lIlIl1lIl11)))
                elif isinstance(lIlIl1lIl11, bool):
                    llI1I1l1lI1I.extend(_pb_varint(IIlllllI11II, (58920 ^ 61337) + -2480 if lIlIl1lIl11 else (73622 ^ 45598) + -109960))
                elif isinstance(lIlIl1lIl11, int):
                    llI1I1l1lI1I.extend(_pb_varint(IIlllllI11II, lIlIl1lIl11))
        elif isinstance(Illl1II111lI, bool):
            llI1I1l1lI1I.extend(_pb_varint(IIlllllI11II, (13621 ^ 72991) + -75817 if Illl1II111lI else (94118 ^ 49272) + -110558))
        elif isinstance(Illl1II111lI, int):
            llI1I1l1lI1I.extend(_pb_varint(IIlllllI11II, Illl1II111lI))
        elif isinstance(Illl1II111lI, str):
            llI1I1l1lI1I.extend(_pb_length(IIlllllI11II, Illl1II111lI))
        elif isinstance(Illl1II111lI, (bytes, bytearray)):
            llI1I1l1lI1I.extend(_pb_length(IIlllllI11II, bytes(Illl1II111lI)))
    return bytes(llI1I1l1lI1I)

def create_packet(Pk, N, K, V):
    if isinstance(K, str):
        K = bytes.fromhex(K) if len(K) == (27885 ^ 27459) + -1934 else K.encode()
    if isinstance(V, str):
        V = bytes.fromhex(V) if len(V) == (51208 ^ 4758) + -55934 else V.encode()
    Il1l1lI1II1 = AES.new(K, AES.MODE_CBC, V).encrypt(pad(bytes.fromhex(Pk), (84666 ^ 81681) + -30107)).hex()
    lIII1II11l = len(Il1l1lI1II1) // ((67455 ^ 76416) + -11773)
    ll1II1lllIl = hex(lIII1II11l)[2:]
    if len(ll1II1lllIl) % ((18028 ^ 31809) + -14891) != (77590 ^ 45122) + -106324:
        ll1II1lllIl = bytes([(IlllIIIlIlII ^ 220) - 37 & 255 for IlllIIIlIlII in [137]]).decode('utf-8') + ll1II1lllIl
    lIIllI1I1ll1 = (63263 ^ 9654) + -53917 - len(N) - len(ll1II1lllIl)
    if lIIllI1I1ll1 < (49317 ^ 10395) + -59454:
        lIIllI1I1ll1 = (92262 ^ 69873) + -30871
    return bytes.fromhex(N + bytes([(lIIlIIl111I11I ^ 172) - 34 & 255 for lIIlIIl111I11I in [254]]).decode('utf-8') * lIIllI1I1ll1 + ll1II1lllIl + Il1l1lI1II1)

def _sq_prefix(base, region='BD'):
    if 64 * 64 + 49 < 0:
        I1I1IlI1I = b'|Kq\xefD*\xe3\x98\x11\xc1\xbd\xaa\x92\x9f\x19\xda'
    lIlll11l1 = str(region).upper() if region else bytes([(l1l1l1llIl1l ^ 156) - 37 & 255 for l1l1l1llIl1l in [251, 245]]).decode('utf-8')
    if lIlll11l1 in (bytes([(IlI1llllIlII1 ^ 32) - 21 & 255 for IlI1llllIlII1 in [126, 121]]).decode('utf-8'), bytes([(IlIl1II1II1I ^ 49) - 3 & 255 for IlIl1II1II1I in [116, 118]]).decode('utf-8')):
        return base + bytes([(I1III11llll ^ 219) - 32 & 255 for I1III11llll in [138, 130]]).decode('utf-8')
    if lIlll11l1 == bytes([(III1llIlIIl ^ 164) - 19 & 255 for III1llIlIIl in [248, 197, 243]]).decode('utf-8'):
        return base + bytes([(l1I111l11llI ^ 168) - 13 & 255 for l1I111l11llI in [150, 233]]).decode('utf-8')
    return base + bytes([(IlI11I11I111ll ^ 24) - 20 & 255 for IlI11I11I111ll in [93, 81]]).decode('utf-8')
OB56_MAP_RESOURCES = [{(38091 ^ 24581) + -62669: (42028 ^ 9110) + -34743, (1745 ^ 33654) + -34213: (58745 ^ 18608) + -44094}, {(44790 ^ 43459) + -1844: (17545 ^ 94654) + -79155, (24349 ^ 76195) + -95932: (16114 ^ 52080) + -62458}, {(81518 ^ 47183) + -99872: (58827 ^ 65236) + -6938, (45222 ^ 34044) + -13400: (90491 ^ 7824) + -98091}, {(11687 ^ 28667) + -16987: (7850 ^ 66584) + -72341, (62265 ^ 93393) + -106470: (18961 ^ 59856) + -41717}, {(40878 ^ 78556) + -109937: (4315 ^ 70601) + -66300, (1884 ^ 59623) + -61369: (90975 ^ 64578) + -106149}, {(30917 ^ 27928) + -5596: (17623 ^ 18413) + -812, (84218 ^ 57709) + -108949: (14070 ^ 68999) + -80578}, {(62214 ^ 39464) + -26925: (68148 ^ 9413) + -77532}]
OB55_MAP_RESOURCES = OB56_MAP_RESOURCES

def create_team(key, iv, region='BD', game_version='1.135.3', mode=1, match_mode=1):
    if 22 * 22 + 37 < 0:
        IlllII1I1IIl = b'\xa8\xdc4\xff\x11\xdb\xd0-\xb1'
    region = str(region).upper() if region else bytes([(l1l1111lII1 ^ 97) - 23 & 255 for l1l1111lII1 in [56, 58]]).decode('utf-8')
    IIIIIlIl1Il1 = _sq_prefix(bytes([(Il11lllI1l11Il ^ 177) - 33 & 255 for Il11lllI1l11Il in [224, 231]]).decode('utf-8'), region)
    lllIIl111I = {(77543 ^ 18797) + -92041: (16111 ^ 32218) + -17204, (84219 ^ 87638) + -7851: {(6281 ^ 24309) + -18042: bytes.fromhex(bytes([(ll1I1IIl1 ^ 213) - 4 & 255 for ll1I1IIl1 in [225, 224]]).decode('utf-8')), (23801 ^ 12496) + -27686: int(mode), (71885 ^ 51771) + -119538: (42958 ^ 13795) + -37418, (62559 ^ 52851) + -14887: bytes([(l1lI1lll1IlI1 ^ 156) - 15 & 255 for l1lI1lll1IlI1 in [232, 225]]).decode('utf-8'), (90217 ^ 45753) + -119496: {(86936 ^ 56141) + -100564: bytes([(l1llIllI1l111 ^ 26) - 6 & 255 for l1llIllI1l111 in [85, 80, 83, 45]]).decode('utf-8'), (18427 ^ 25950) + -8867: (76345 ^ 62465) + -122301, (43659 ^ 4695) + -47321: region}, (15220 ^ 41264) + -39483: (66273 ^ 5324) + -71211, (64969 ^ 94192) + -102959: bytes.fromhex(bytes([(IIIllIl1Il ^ 79) - 39 & 255 for IIIllIl1Il in [24, 23, 24, 47, 24, 199, 24, 198, 23, 22, 23, 47, 22, 24, 22, 17, 22, 47]]).decode('utf-8')), (31117 ^ 7016) + -25306: (42063 ^ 67866) + -109908, (44780 ^ 31506) + -54769: int(match_mode), (34894 ^ 42512) + -11856: {(91167 ^ 64009) + -106005: bytes([(IllII1Il1l1I1 ^ 134) - 5 & 255 for IllII1Il1l1I1 in [179, 187, 205, 193, 192, 190, 190, 193, 191, 193, 192, 193, 204, 177, 186, 184, 179, 177, 179, 188, 190, 184, 179, 190, 190, 190, 190, 190, 179, 179, 179, 179, 179, 179, 184, 186, 179, 179, 179, 188, 179, 179, 184, 177, 179, 179, 188, 205, 186, 177, 189, 184, 186, 204, 193, 177, 176, 190, 191, 207, 206, 193, 193, 177, 191, 189, 186, 189, 177, 188, 176, 191, 177, 177, 179, 176, 179, 191, 179, 236, 190, 187, 236, 187, 191, 187, 239, 238, 179, 236, 186, 191, 187, 238, 190, 237, 189, 224, 224, 179, 191, 239, 187, 176, 179, 179, 179, 179, 179, 179, 237, 237, 176, 176, 176, 190, 179, 184, 179, 239, 238, 224, 238, 237, 224, 176, 189, 239]]).decode('utf-8'), (9248 ^ 15325) + -8187: (75804 ^ 10500) + -65338, (15698 ^ 21467) + -28294: bytes([(IlIIIl1IlI11 ^ 223) - 41 & 255 for IlIIIl1IlI11 in [191, 81, 129, 190, 129, 82, 129, 129]]).decode('utf-8'), (88576 ^ 80708) + -24896: bytes([(Il1l1IlIl1l ^ 218) - 27 & 255 for Il1l1IlIl1l in [78, 172, 175, 162]]).decode('utf-8'), (21898 ^ 96291) + -77219: (21027 ^ 57334) + -36297, (3932 ^ 4950) + -7171: bytes([(ll1II1llll ^ 166) - 6 & 255 for ll1II1llll in [145, 157, 154, 152, 154, 154, 155, 155, 155, 159, 157, 193, 155, 157, 144, 154, 145, 144, 145, 207]]).decode('utf-8'), (57989 ^ 53537) + -13212: str(game_version or bytes([(lIl1IlIl1lIl ^ 104) - 24 & 255 for lIl1IlIl1lIl in [33, 46, 33, 35, 37, 46, 35]]).decode('utf-8')), (93631 ^ 33294) + -126888: (76946 ^ 11237) + -67444, (95370 ^ 86223) + -9275: (51194 ^ 83536) + -98729, (5117 ^ 50791) + -54671: bytes([(IlI1ll111I ^ 107) - 6 & 255 for IlI1ll111I in [93, 82, 87, 83, 87, 83, 80, 82, 80, 92, 82, 87, 82, 86, 86, 80, 81, 92, 86, 81]]).decode('utf-8')}, (96187 ^ 19413) + -80987: (51334 ^ 53577) + -6278, (10800 ^ 63058) + -56397: bytes.fromhex(bytes([(ll1111lllIll ^ 179) - 38 & 255 for ll1111lllIll in [234, 238, 233, 63, 232, 235, 228, 236, 232, 232]]).decode('utf-8')), (36195 ^ 74538) + -110129: OB56_MAP_RESOURCES, (77736 ^ 76869) + -978: bytes([(I111llIll11IIl ^ 59) - 8 & 255 for I111llIll11IIl in [82, 92, 5, 6, 0, 7, 7, 123, 122, 123, 4, 0, 3, 5, 6, 122, 3, 5, 0, 5, 1]]).decode('utf-8')}}
    return create_packet(create_proto(lllIIl111I).hex(), IIIIIlIl1Il1, key, iv)

def team_fresh(account_id, key, iv, region='BD'):
    if 34 * 34 + 16 < 0:
        I1llI1l1111Il = b'\xb19\xdb\xe5o\xccnn\xc9+A\xd0\xe0\x13\xe1\xbc'
    II1l1IlIIIIl = _sq_prefix(bytes([(lIIll1l1I1l ^ 207) - 3 & 255 for lIIll1l1I1l in [252, 247]]).decode('utf-8'), region)
    return create_packet(create_proto({(98324 ^ 82081) + -49332: (99208 ^ 16905) + -115001, (50580 ^ 69778) + -120068: {(1136 ^ 3100) + -2155: int(account_id)}}).hex(), II1l1IlIIIIl, key, iv)

def leave_team(account_id, key, iv, region='BD'):
    if 97 * 97 + 14 < 0:
        lIIl11IlIII1II = b's$\x80\xef+\x18C\xcb\x11\x13\xa4\xbaO\x89.\x11U\xa4'
    I1lllI111 = _sq_prefix(bytes([(llllIl1lI111Il ^ 166) - 8 & 255 for llllIl1lI111Il in [158, 155]]).decode('utf-8'), region)
    return create_packet(create_proto({(32984 ^ 18824) + -51535: (12957 ^ 84667) + -96287, (10732 ^ 90966) + -84664: {(94025 ^ 98457) + -61391: int(account_id)}}).hex(), I1lllI111, key, iv)

def invite_player_in_team(target_uid, key, iv, region='BD'):
    if 15 * 15 + 52 < 0:
        lII1I11I1IIlll = b'\x14|i\x85\x1c\x98\x16s U\xb8'
    l1lI1IIIII = str(region).upper() if region else bytes([(lIll1lIl1l ^ 107) - 21 & 255 for lIll1lIl1l in [60, 50]]).decode('utf-8')
    return create_packet(create_proto({(36510 ^ 48061) + -13602: (50651 ^ 47548) + -31845, (16218 ^ 34786) + -47286: {(11504 ^ 77783) + -66342: int(target_uid), (68097 ^ 35702) + -98677: l1lI1IIIII, (66100 ^ 84201) + -19161: (5498 ^ 85361) + -88074}}).hex(), _sq_prefix(bytes([(IlIIl1I1I1I1I ^ 76) - 39 & 255 for IlIIl1I1I1I1I in [27, 16]]).decode('utf-8'), region), key, iv)

def accept_team_invite(target_uid, group_id, key, iv, region='BD', game_version='1.135.3'):
    if 82 * 82 + 72 < 0:
        lI111IlIl11I1 = b'\x0b\xae\xb9\x99\xc3n\xf5\xa1\xc8t\x81\xe5\t\xa0\x94\tE'
    lIIll111lll = str(region).upper() if region else bytes([(lIIlll1II ^ 89) - 7 & 255 for lIIlll1II in [16, 18]]).decode('utf-8')
    IllI1I1I1lIl = {(64684 ^ 47449) + -17908: (37603 ^ 69387) + -105956, (24094 ^ 51574) + -38758: {(61374 ^ 7541) + -62154: int(target_uid), (29346 ^ 91161) + -71352: int(target_uid), (20427 ^ 67771) + -83820: bytes.fromhex(bytes([(IlllIII1l ^ 193) - 30 & 255 for IlllIII1l in [143, 142, 143, 148, 143, 150, 143, 190, 143, 65, 142, 145, 143, 69, 142, 150, 145, 143, 145, 148, 145, 150]]).decode('utf-8')), (84320 ^ 66352) + -19016: (20508 ^ 30965) + -10472, (71903 ^ 81503) + -9847: {(1294 ^ 16453) + -17738: bytes([(l1Il1IllI ^ 47) - 40 & 255 for l1Il1IllI in [119, 79, 65, 69, 70, 116, 116, 69, 119, 114, 117, 117, 119, 114, 117, 119, 119, 117, 119, 115, 118, 69, 119, 117, 117, 117, 117, 117, 119, 119, 119, 112, 119, 119, 119, 68, 119, 119, 119, 118, 119, 119, 119, 115, 119, 119, 119, 114, 115, 112, 66, 117, 113, 114, 70, 66, 118, 119, 79, 119, 112, 112, 78, 114, 115, 113, 112, 113, 117, 114, 118, 115, 118, 118, 119, 118, 119, 115, 119, 112, 113, 161, 166, 117, 162, 79, 112, 112, 119, 162, 112, 115, 79, 164, 116, 161, 113, 166, 113, 79, 162, 163, 112, 114, 119, 119, 119, 119, 119, 119, 161, 161, 119, 79, 119, 79, 119, 114, 119, 119, 164, 166, 164, 161, 166, 118, 113, 163]]).decode('utf-8'), (13898 ^ 97771) + -84895: (65058 ^ 9877) + -55244, (52864 ^ 87091) + -105136: {(71920 ^ 40088) + -99418: (47681 ^ 52044) + -28861, (36931 ^ 54816) + -18008: (30809 ^ 6656) + -25091}, (36301 ^ 90198) + -126359: bytes([(lll11IIlIll1I1 ^ 57) - 5 & 255 for lll11IIlIll1I1 in [185, 103, 88, 110]]).decode('utf-8'), (92957 ^ 82413) + -10986: (38652 ^ 5754) + -32889, (29802 ^ 40366) + -59837: {(62289 ^ 62400) + -143: (32746 ^ 7800) + -24974}, (22992 ^ 98281) + -75313: str(game_version or bytes([(I1lll11l1l1 ^ 72) - 24 & 255 for I1lll11l1l1 in [1, 14, 1, 3, 5, 14, 3]]).decode('utf-8')), (93710 ^ 47837) + -120010: (37544 ^ 44694) + -15420, (40717 ^ 79416) + -108843: (80927 ^ 94238) + -19456, (42677 ^ 50520) + -25570: bytes([(l11II11111 ^ 195) - 6 & 255 for l11II11111 in [245, 250, 255, 251, 255, 251, 248, 250, 248, 244]]).decode('utf-8')}, (70321 ^ 31795) + -93816: str(group_id), (81191 ^ 82635) + -32737: {bytes([(ll1lllllIIII ^ 163) - 18 & 255 for ll1lllllIIII in [224]]).decode('utf-8'): bytes([(II11IIlll1Il ^ 145) - 27 & 255 for II11IIlll1Il in [245, 206, 207, 221]]).decode('utf-8'), bytes([(II1l111lIII1 ^ 233) - 12 & 255 for II1l111lIII1 in [215]]).decode('utf-8'): (36048 ^ 10626) + -42215, bytes([(IllIl11ll ^ 44) - 29 & 255 for IllIl11ll in [124]]).decode('utf-8'): lIIll111lll}, (42822 ^ 66000) + -108169: bytes([(Ill1l111lIl ^ 125) - 23 & 255 for Ill1l111lIl in [1, 248]]).decode('utf-8'), (67500 ^ 73177) + -6757: bytes([(Il11Ill1l111I ^ 104) - 19 & 255 for Il11Ill1l111I in [46, 34, 47, 17, 32, 45, 44, 36]]).decode('utf-8'), (39524 ^ 7996) + -34116: {(36369 ^ 59878) + -26614: (14164 ^ 65355) + -51210}, (31554 ^ 49053) + -50376: bytes([(I1llIIlII ^ 230) - 21 & 255 for I1llIIlII in [144, 146, 173, 172, 174, 175, 175, 171, 168, 171, 170, 174, 163, 173, 172, 168, 163, 173, 174, 173, 161]]).decode('utf-8'), (11433 ^ 74446) + -69199: bytes([(l11lI1l1l1l ^ 141) - 40 & 255 for l11lI1l1l1l in [29, 17, 17, 21, 22, 239, 218, 218, 1, 25, 216, 22, 2, 216, 21, 23, 26, 1, 16, 6, 17, 28, 26, 27, 219, 3, 23, 0, 0, 3, 28, 23, 0, 24, 26, 7, 28, 25, 0, 219, 6, 26, 24, 218]]).decode('utf-8'), (47645 ^ 20203) + -62683: {(93165 ^ 84048) + -9148: (13023 ^ 5714) + -9355, (98141 ^ 80200) + -17939: (90507 ^ 88711) + -15112}}}
    return create_packet(create_proto(IllI1I1I1lIl).hex(), _sq_prefix(bytes([(I1llIl1I11ll ^ 91) - 24 & 255 for I1llIl1I11ll in [19, 22]]).decode('utf-8'), region), key, iv)

def start_match_team(account_id, key, iv, region='BD', mode=1, match_mode=1):
    if 24 * 24 + 47 < 0:
        l1l111llIl1l11 = b'\xac\xd8y\xab\x7f4F\x01\xdfT,B\x11'
    lIIlI11llllI = _sq_prefix(bytes([(IlIlI1lIIII1l ^ 226) - 25 & 255 for IlIlI1lIIII1l in [171, 172]]).decode('utf-8'), region)
    lIlllI1l111l = str(region).upper() if region else bytes([(l11ll11lIl1 ^ 239) - 41 & 255 for l11ll11lIl1 in [132, 130]]).decode('utf-8')
    I1III1I1lIl = {(6471 ^ 42597) + -48929: (58684 ^ 78478) + -120745, (74019 ^ 96829) + -23324: {(72003 ^ 58338) + -129696: int(account_id), (2880 ^ 16012) + -13769: int(mode), (19888 ^ 53781) + -40865: (15141 ^ 17283) + -30883, (61981 ^ 5074) + -57800: {(49679 ^ 67666) + -117340: bytes([(I11l1Illll ^ 76) - 26 & 255 for I11l1Illll in [47, 18, 17, 7]]).decode('utf-8'), (82953 ^ 21606) + -69741: (95406 ^ 27341) + -72905, (88797 ^ 66903) + -24455: lIlllI1l111l}, (27096 ^ 3208) + -25928: int(match_mode), (38400 ^ 67576) + -102891: int(match_mode), (1526 ^ 67962) + -68734: int(match_mode)}}
    return create_packet(create_proto(I1III1I1lIl).hex(), lIIlI11llllI, key, iv)

def ready_for_game(uid, key, iv, region='BD'):
    if 22 * 22 + 9 < 0:
        lI1llI1I1ll = b"\x87\xf6\x06\x00\x92\xf1Y3\x00\xda\xb3 \x17\xb14{'"
    IIlIlllIll = _sq_prefix(bytes([(IlI1lIIll1 ^ 147) - 17 & 255 for IlI1lIIll1 in [210, 213]]).decode('utf-8'), region)
    return create_packet(create_proto({(95107 ^ 2020) + -95334: (16168 ^ 17686) + -31279, (51972 ^ 23420) + -36982: {(85945 ^ 81514) + -29138: int(uid), (20866 ^ 34673) + -55025: (42126 ^ 75635) + -99324}}).hex(), IIlIlllIll, key, iv)
REGION_PROFILES: Dict[str, Dict[str, Any]] = {bytes([(lIll1lIIll1I ^ 94) - 13 & 255 for lIll1lIIll1I in [8, 5, 15]]).decode('utf-8'): {bytes([(I11lII1I1 ^ 57) - 34 & 255 for I11lII1I1 in [171, 180, 176, 184, 169, 186, 182, 190]]).decode('utf-8'): bytes([(II1IlIl1I1l1 ^ 96) - 41 & 255 for II1IlIl1I1l1 in [236, 248, 246, 55, 240, 234, 251, 238, 247, 234, 55, 240, 234, 246, 238, 55, 239, 239, 242]]).decode('utf-8'), bytes([(IlIIllII11lI1l ^ 38) - 25 & 255 for IlIIllII11lI1l in [92, 175, 162, 94, 167, 92, 170, 167]]).decode('utf-8'): bytes([(I1ll1Il1Il11 ^ 169) - 33 & 255 for I1ll1Il1Il11 in [44, 44, 243, 44, 252, 45, 251, 241, 252, 47, 248, 252, 241, 250, 44, 253, 252, 42, 241, 46, 44, 253, 252, 42, 44, 255, 243, 250, 252, 42, 45, 243]]).decode('utf-8'), bytes([(Il1l1llI1lI ^ 193) - 38 & 255 for Il1l1llI1lI in [70, 87, 87, 68, 75, 78, 89]]).decode('utf-8'): bytes([(IIlI1l1llIll ^ 18) - 16 & 255 for IIlI1l1llIll in [45, 102, 99, 150, 99, 45, 99, 146, 146, 45, 156, 156, 77, 110, 72, 111, 75, 117, 47, 123, 152, 110, 47, 86, 86, 154, 80, 117, 108, 72, 114, 86, 76, 149, 95, 95, 45, 97, 109, 111, 44, 101, 99, 144, 103, 108, 99, 44, 101, 99, 111, 103, 44, 100, 100, 107, 47, 125, 103, 70, 105, 125, 146, 115, 115, 79, 107, 68, 105, 83, 123, 119, 103, 147, 149, 72, 64, 148, 115, 95, 95]]).decode('utf-8'), bytes([(llIllll1l ^ 20) - 6 & 255 for llIllll1l in [102, 123, 124, 113, 115, 108, 125, 122]]).decode('utf-8'): bytes([(l1IIll1lIlI ^ 107) - 12 & 255 for l1IIll1lIlI in [6, 21, 18, 41, 43]]).decode('utf-8'), bytes([(lllll1l1lIlII ^ 94) - 38 & 255 for lllll1l1lIlII in [204, 209, 214, 219, 210, 209, 213, 204, 212, 219, 3, 7]]).decode('utf-8'): (87563 ^ 43046) + -130602, bytes([(I1I1IlllII1I ^ 190) - 10 & 255 for I1I1IlllII1I in [200, 205, 210, 215, 206, 205, 209, 200, 208, 215, 255, 254]]).decode('utf-8'): (19401 ^ 57732) + -43594, bytes([(I1I1l1IllI ^ 25) - 38 & 255 for I1I1l1IllI in [144, 143, 130, 156, 158, 129, 144, 151, 156, 149, 150, 146, 139, 147, 156, 71, 78]]).decode('utf-8'): bytes([(IIIIlI11I1llI ^ 76) - 11 & 255 for IIIIlI11I1llI in [13, 115]]).decode('utf-8'), bytes([(II11lIllI ^ 102) - 28 & 255 for II11lIllI in [25, 234, 247, 29, 230, 231, 246, 27, 227, 238, 233]]).decode('utf-8'): bytes([(l1IIl1ll111l ^ 69) - 27 & 255 for l1IIl1ll111l in [25, 40, 45, 20, 10, 126, 36, 46, 126, 25, 43, 33, 45, 26, 126, 25, 37, 43, 126, 210, 126, 8, 8, 14, 14, 126, 210, 126, 22]]).decode('utf-8'), bytes([(lI1ll1ll111ll1 ^ 149) - 14 & 255 for lI1ll1ll111ll1 in [20, 228, 21, 230, 230, 233, 248, 16]]).decode('utf-8'): (91979 ^ 68387) + -25412, bytes([(Il1Ill11I1Ill1 ^ 110) - 23 & 255 for Il1Ill11I1Ill1 in [228, 20, 231, 18, 18, 235, 24, 17]]).decode('utf-8'): (98853 ^ 20036) + -116777, bytes([(I1IIlI1IIl ^ 150) - 11 & 255 for I1IIlI1IIl in [249, 237, 226]]).decode('utf-8'): bytes([(lI11111I1llll ^ 35) - 14 & 255 for lI11111I1llll in [99, 100, 96]]).decode('utf-8'), bytes([(Ill1lI1I1IlI1l ^ 65) - 25 & 255 for Ill1lI1I1IlI1l in [199, 63, 199, 57, 62, 195, 63, 196, 60, 57, 11, 14]]).decode('utf-8'): (8430 ^ 88044) + -90416, bytes([(ll11lIIIl ^ 200) - 10 & 255 for ll11lIIIl in [185, 178, 183, 161, 180, 167, 176, 166, 167, 180, 167, 180]]).decode('utf-8'): bytes([(l1II11I1II1l ^ 155) - 5 & 255 for l1II11I1II1l in [201, 253, 234, 245, 169, 215, 161, 167, 190, 201, 211, 172]]).decode('utf-8'), bytes([(Il11Il11I ^ 238) - 26 & 255 for Il11Il11I in [111, 100, 97, 151, 126, 145, 98, 99, 109, 103, 102]]).decode('utf-8'): bytes([(II11I11IIlII ^ 219) - 13 & 255 for II11I11IIlII in [135, 166, 169, 160, 143, 130, 246, 137, 187, 246, 155, 224, 228, 246, 88, 229, 224, 164, 155, 158, 166, 229]]).decode('utf-8'), bytes([(I11ll1l1IlI1l ^ 213) - 28 & 255 for I11ll1l1IlI1l in [92, 94, 85, 84, 93]]).decode('utf-8'): bytes([(IIl111l1l1l ^ 233) - 16 & 255 for IIl111l1l1l in [106, 152, 148, 106, 108, 151, 158, 217, 138, 180, 212, 184, 168, 172, 172, 191]]).decode('utf-8'), bytes([(IIl1Il1lll ^ 102) - 27 & 255 for IIl1Il1lll in [236, 232, 28, 247, 230, 235, 232, 226, 236, 239]]).decode('utf-8'): bytes([(IlIllllI111l ^ 133) - 25 & 255 for IlIllllI111l in [223, 2, 248, 14, 13, 7, 248, 188, 237, 233, 188, 207, 200, 188, 205, 188, 223, 236, 231, 195, 201, 200, 188, 196, 235, 236, 207, 223, 194, 206, 201, 207, 204, 204, 203, 194, 204, 204, 213, 205, 219, 207, 203, 202, 222, 244, 244, 233, 202, 223, 247, 216, 200, 199]]).decode('utf-8'), bytes([(IIIII11lIl111 ^ 160) - 18 & 255 for IIIII11lIl111 in [213, 211, 36, 36, 219, 215, 36]]).decode('utf-8'): bytes([(ll1lIlI1Il ^ 20) - 40 & 255 for ll1lIlI1Il in [157, 133, 142, 136, 153, 128]]).decode('utf-8'), bytes([(IIIll1ll1l1 ^ 173) - 26 & 255 for IIIll1ll1l1 in [37, 210, 35, 212, 35, 62, 39, 210]]).decode('utf-8'): bytes([(l111lll1III ^ 38) - 25 & 255 for l111lll1III in [122, 92, 173, 173, 164, 88, 173, 123, 92, 171, 92, 65, 88, 171, 182, 174, 173, 162]]).decode('utf-8'), bytes([(II11Ill11 ^ 47) - 4 & 255 for II11Ill11 in [93, 70, 87, 76, 74, 91, 93]]).decode('utf-8'): bytes([(lIllIl11111l1l ^ 93) - 25 & 255 for lIllIl11111l1l in [39, 223, 214, 208, 35, 216]]).decode('utf-8'), bytes([(l11I1lI1lllIll ^ 205) - 25 & 255 for l11I1lI1lllIll in [74, 179, 64, 181, 77, 179, 74]]).decode('utf-8'): bytes([(I1II1I11III ^ 178) - 4 & 255 for I1II1I11III in [138, 249]]).decode('utf-8'), bytes([(II1lllIllIII1 ^ 70) - 27 & 255 for II1lllIllIII1 in [56, 194, 201, 210]]).decode('utf-8'): bytes([(llI1l11IlllI ^ 146) - 3 & 255 for llI1l11IlllI in [212, 224, 254, 226, 247, 246, 229, 224, 231, 250]]).decode('utf-8'), bytes([(llIII111IIllI ^ 150) - 5 & 255 for llIII111IIllI in [238, 239, 240, 239, 252]]).decode('utf-8'): bytes([(l1IIlIIll ^ 142) - 6 & 255 for l1IIlIIll in [212, 218]]).decode('utf-8'), bytes([(lIlIIlI1l ^ 100) - 34 & 255 for lIlIIlI1l in [225, 234, 239, 227, 244, 242, 229, 252, 227, 240, 241, 239, 245, 244, 229, 225, 245, 226, 227]]).decode('utf-8'): bytes([(IIll11l1lll ^ 75) - 27 & 255 for IIll11l1lll in [6, 0, 7, 31, 7, 6, 7, 4, 24, 31]]).decode('utf-8'), bytes([(IlIl1I1Il1 ^ 155) - 16 & 255 for IlIl1I1Il1 in [230, 238, 230, 228, 25, 18, 244, 24, 226, 236, 244, 210, 223]]).decode('utf-8'): bytes([(lllIlll11lI1I ^ 147) - 18 & 255 for lllIlll11lI1I in [206, 16, 22, 201, 245, 212, 213, 239, 242, 243, 219, 231, 25, 200, 245, 236, 237, 23, 247, 24, 242, 23, 249, 250, 199, 16, 206, 16, 255, 213, 199, 18, 16, 241, 31, 245, 210, 236, 233, 21, 23, 232, 192, 235, 247, 21, 215, 229, 21, 218, 234, 198, 217, 17, 19, 192, 207, 235, 239, 208, 208, 224, 237, 230, 196, 244, 192, 212, 22, 197, 217, 199, 22, 233, 246, 248, 240, 233, 25, 249, 245, 216, 247, 203, 236, 244, 219, 248, 31, 230, 200, 208, 203, 206, 206, 213, 204, 26, 25, 207, 230, 203, 213, 174, 238, 27, 228, 237, 241, 197, 208, 201]]).decode('utf-8'), bytes([(IIl1lI111 ^ 51) - 33 & 255 for IIl1lI111 in [167, 166, 163, 160, 177, 187, 181, 179, 105, 101]]).decode('utf-8'): (26280 ^ 90280) + 44135, bytes([(llll1lI11lIIl ^ 198) - 12 & 255 for llll1lI11lIIl in [178, 189, 70, 180, 179, 66, 173, 251, 250, 132]]).decode('utf-8'): bytes([(ll1lIIIllIl11I ^ 216) - 3 & 255 for ll1lIIIllIl11I in [179, 175, 175, 171, 174, 229, 234, 234, 191, 183, 232, 175, 188, 175, 188, 233, 177, 173, 176, 176, 177, 180, 173, 176, 180, 169, 191, 233, 180, 169, 234, 183, 180, 161, 176, 234, 156, 157, 147, 170, 175, 128, 171, 191, 188, 175, 176, 174, 234, 167, 179, 175, 175, 171, 174, 229, 234, 234, 190, 170, 173, 176, 232, 175, 188, 175, 188, 233, 177, 173, 176, 176, 177, 180, 173, 176, 180, 169, 191, 233, 180, 169, 234, 183, 180, 161, 176, 234, 156, 157, 147, 170, 175, 128, 171, 191, 188, 175, 176, 174, 234, 167, 191, 177, 177, 228, 239, 236, 191, 239, 236, 176, 225, 176, 238, 188, 228, 176, 226, 225, 177, 235, 224, 176, 191, 226, 236, 177, 191, 190, 227, 191, 227, 226]]).decode('utf-8'), bytes([(I1lIIlIlI11l ^ 34) - 24 & 255 for I1lIIlIlI11l in [162, 165, 174, 92, 163, 178, 85, 162, 91, 169, 162, 85, 107, 106, 109]]).decode('utf-8'): bytes([(I1llllllI1 ^ 193) - 4 & 255 for I1llllllI1 in [244, 243, 250, 251, 246, 166, 249, 167, 164, 248, 248, 249, 252, 246, 246, 252, 250, 251]]).decode('utf-8'), bytes([(lII1IllIl1l1 ^ 108) - 34 & 255 for lII1IllIl1l1 in [227, 235, 227, 237, 52, 62]]).decode('utf-8'): (35736 ^ 6510) + 70387, bytes([(l1111I111IIl ^ 29) - 3 & 255 for l1111I111IIl in [109, 117, 109, 127, 36, 41]]).decode('utf-8'): (89455 ^ 60955) + -107617, bytes([(lII111IIll1l1 ^ 126) - 15 & 255 for lII111IIll1l1 in [2, 10, 2, 16, 59, 63]]).decode('utf-8'): (52834 ^ 15682) + -57217, bytes([(llIIIll1II ^ 139) - 35 & 255 for llIIIll1II in [27, 3, 27, 9, 210, 220]]).decode('utf-8'): (55399 ^ 95745) + -106195, bytes([(llII1III1llI1 ^ 90) - 34 & 255 for llII1III1llI1 in [213, 221, 213, 219, 2, 13]]).decode('utf-8'): (92080 ^ 70367) + 77946, bytes([(I1II1ll11ll1 ^ 18) - 34 & 255 for I1II1ll11ll1 in [157, 149, 157, 147, 74, 74]]).decode('utf-8'): (49972 ^ 53288) + -905, bytes([(I1lIIIlIl11 ^ 36) - 27 & 255 for I1lIIIlIl11 in [172, 164, 172, 94, 117, 118]]).decode('utf-8'): (76035 ^ 9703) + 39173, bytes([(ll1I1IlIII1I1 ^ 34) - 7 & 255 for ll1I1IlIII1I1 in [79, 82, 78, 81, 73, 68, 28, 21]]).decode('utf-8'): (72261 ^ 21525) + -85580, bytes([(ll111Il1l11l ^ 48) - 23 & 255 for ll111Il1l11l in [185, 76, 78, 176, 182, 181, 70, 74, 182, 75, 76, 70, 121, 125]]).decode('utf-8'): bytes([(I1lIl11llI1 ^ 103) - 40 & 255 for I1lIl11llI1 in [22, 17, 11]]).decode('utf-8'), bytes([(IlI1II1II11Il ^ 133) - 38 & 255 for IlI1II1II11Il in [9, 10, 14, 23, 15, 0, 210, 211, 223]]).decode('utf-8'): (73420 ^ 20370) + -74445, bytes([(Ill11II1l11l ^ 139) - 41 & 255 for Ill11II1l11l in [6, 5, 4, 1, 21, 30, 22, 3, 7, 30, 25, 5, 28, 22, 3, 20, 5, 16, 23, 25, 19, 28]]).decode('utf-8'): bytes([(lI11II1lIl ^ 186) - 4 & 255 for lI11II1lIl in [143, 136, 143, 141, 131, 136, 141]]).decode('utf-8'), bytes([(lIl1I1llll1 ^ 117) - 15 & 255 for lIl1I1llll1 in [10, 14, 5, 253, 27, 10, 15, 3]]).decode('utf-8'): bytes([(III1I111III ^ 127) - 22 & 255 for III1I111III in [6, 250, 252, 59, 2, 8, 247, 4, 251, 8, 59, 2, 8, 252, 4, 59, 3, 3, 0]]).decode('utf-8')}, bytes([(llIlI1lll1I1 ^ 64) - 38 & 255 for llIlI1lll1I1 in [42, 43, 44, 39, 59, 50, 58]]).decode('utf-8'): {bytes([(lIlll1I1lI1 ^ 121) - 8 & 255 for lIlll1I1lI1 in [1, 10, 22, 30, 15, 16, 12, 20]]).decode('utf-8'): bytes([(ll11lIl1Il ^ 192) - 29 & 255 for ll11lIl1Il in [64, 76, 74, 139, 65, 81, 80, 139, 67, 79, 66, 66, 67, 70, 79, 66, 81, 69]]).decode('utf-8'), bytes([(l1l1lllI1lI1l ^ 192) - 8 & 255 for l1l1lllI1lI1l in [169, 184, 179, 167, 176, 169, 187, 176]]).decode('utf-8'): bytes([(IIll1lIl1111I ^ 106) - 21 & 255 for IIll1lIl1111I in [29, 39, 16, 47, 18, 19, 32, 16, 45, 36, 32, 16, 16, 16, 35, 45, 17, 32, 39, 33, 47, 19, 34, 18, 39, 33, 16, 35, 39, 34, 19, 19]]).decode('utf-8'), bytes([(IlIIl1I11llI ^ 149) - 31 & 255 for IlIIl1I11llI in [21, 26, 26, 235, 22, 29, 4]]).decode('utf-8'): bytes([(ll1IlllI11lIll ^ 165) - 4 & 255 for ll1IlllI11lIll in [150, 205, 192, 221, 192, 150, 192, 209, 209, 150, 39, 39, 216, 224, 226, 210, 255, 153, 240, 246, 202, 152, 246, 204, 217, 206, 192, 203, 254, 240, 241, 146, 145, 224, 228, 228, 150, 194, 214, 212, 151, 205, 221, 210, 151, 207, 211, 204, 204, 207, 200, 211, 204, 221, 201, 148, 227, 200, 198, 222, 241, 255, 211, 211, 201, 248, 244, 147, 215, 248, 215, 194, 194, 147, 152, 208, 158, 240, 228, 228]]).decode('utf-8'), bytes([(lIl1l1lll ^ 112) - 14 & 255 for lIl1l1lll in [10, 7, 0, 29, 31, 240, 1, 6]]).decode('utf-8'): bytes([(llll1IlIII ^ 217) - 8 & 255 for llll1IlIII in [176, 163, 172]]).decode('utf-8'), bytes([(Illl1IIlII11I1 ^ 151) - 18 & 255 for Illl1IIlII11I1 in [233, 236, 227, 230, 239, 236, 224, 233, 225, 230, 222, 210]]).decode('utf-8'): (68448 ^ 72081) + -4847, bytes([(Il1l1l1I1lI ^ 89) - 5 & 255 for Il1l1l1I1lI in [40, 55, 62, 61, 50, 55, 51, 40, 48, 61, 101, 98]]).decode('utf-8'): (68065 ^ 79765) + -15987, bytes([(Il1l1IlIl11 ^ 129) - 29 & 255 for Il1l1IlIl11 in [1, 12, 19, 253, 255, 14, 1, 4, 253, 2, 7, 3, 8, 0, 253, 212, 207]]).decode('utf-8'): bytes([(lIlIllI11lIl1 ^ 89) - 26 & 255 for lIlIllI11lIl1 in [20, 21]]).decode('utf-8'), bytes([(l1ll1I11l1I ^ 112) - 9 & 255 for l1ll1I11l1I in [28, 9, 14, 24, 29, 30, 13, 26, 2, 5, 12]]).decode('utf-8'): bytes([(l1II1l1IIIlIl ^ 115) - 27 & 255 for l1II1l1IIIlIl in [47, 30, 27, 226, 33, 72, 2, 18, 24, 226, 61, 72, 26, 19, 25, 26, 72, 228, 72, 62, 56, 56, 62, 72, 228, 72, 32]]).decode('utf-8'), bytes([(I1ll1lI1IlIlll ^ 168) - 29 & 255 for I1ll1lI1IlIlll in [56, 40, 39, 42, 42, 35, 212, 60]]).decode('utf-8'): (42007 ^ 62178) + -20589, bytes([(I1l111I1IlII1 ^ 120) - 8 & 255 for I1l111I1IlII1 in [3, 19, 2, 21, 21, 14, 31, 8]]).decode('utf-8'): (58642 ^ 58492) + 384, bytes([(IIlll1I1l1IlI ^ 131) - 27 & 255 for IIlll1I1l1IlI in [252, 8, 7]]).decode('utf-8'): bytes([(llll1Il111 ^ 135) - 6 & 255 for llll1Il111 in [190, 190, 185]]).decode('utf-8'), bytes([(I1Il1lIll1lIl ^ 156) - 32 & 255 for I1Il1lIll1lIl in [17, 25, 17, 227, 26, 21, 25, 16, 24, 227, 205, 202]]).decode('utf-8'): (39321 ^ 18818) + -49573, bytes([(lIlllI1IIl1I ^ 223) - 16 & 255 for lIlllI1IIl1I in [168, 95, 90, 176, 93, 170, 161, 171, 170, 93, 170, 93]]).decode('utf-8'): bytes([(II1l1IIIl ^ 79) - 41 & 255 for II1l1IIIl in [57, 197, 218, 221, 25, 63, 17, 20]]).decode('utf-8'), bytes([(lI11l1l11IIl ^ 31) - 7 & 255 for lI11l1l11IIl in [113, 104, 99, 121, 98, 115, 102, 101, 111, 105, 106]]).decode('utf-8'): bytes([(II1IIIl11 ^ 116) - 18 & 255 for II1IIIl11 in [21, 246, 3, 244, 45, 42, 70, 35, 17, 70, 49, 52, 48, 70, 252, 55, 52, 240, 49, 62, 246, 55, 75, 54, 55, 0, 3, 242, 54, 75, 11, 0, 241, 48, 252, 50, 55, 5, 54, 52, 60, 2, 48, 54, 3, 1, 54, 50, 55, 3, 51, 55, 0, 48, 12, 48, 2, 48, 51, 2, 12, 1, 48, 60, 51, 51, 62, 60, 3, 0, 3, 62]]).decode('utf-8'), bytes([(lII11llI1Il1 ^ 163) - 29 & 255 for lII11llI1Il1 in [41, 47, 34, 33, 42]]).decode('utf-8'): bytes([(llI1lIlI1I ^ 97) - 9 & 255 for llI1lIlI1I in [29, 11, 23, 29, 31, 22, 17, 72, 61, 55, 87, 47, 91, 93, 95, 46]]).decode('utf-8'), bytes([(l11lllIl1l ^ 137) - 34 & 255 for l11lllIl1l in [24, 28, 8, 17, 14, 29, 28, 2, 24, 25]]).decode('utf-8'): bytes([(IIlllllIlIII1 ^ 72) - 20 & 255 for IIlllllIlIII1 in [29, 202, 48, 206, 203, 53, 48, 124, 43, 47, 124, 13, 0, 124, 11, 124, 29, 44, 21, 9, 15, 0, 124, 116, 33, 44, 13, 29, 10, 14, 15, 13, 12, 12, 1, 10, 12, 12, 3, 11, 17, 13, 15, 1, 18, 36, 36, 47, 17, 17, 38, 17, 14, 117]]).decode('utf-8'), bytes([(I1IIl111I ^ 138) - 25 & 255 for I1IIl111I in [246, 240, 1, 1, 8, 244, 1]]).decode('utf-8'): bytes([(I1II1lI1IllIl ^ 19) - 12 & 255 for I1II1lI1IllIl in [126, 102, 109, 147, 98, 107]]).decode('utf-8'), bytes([(lII1IllIIl ^ 239) - 3 & 255 for lII1IllIIl in [158, 135, 152, 141, 152, 147, 156, 135]]).decode('utf-8'): bytes([(I111I1l1lII ^ 181) - 35 & 255 for I111I1l1lII in [211, 49, 32, 32, 57, 61, 32, 210, 49, 34, 49, 196, 61, 34, 47, 39, 32, 59]]).decode('utf-8'), bytes([(I1Il1llIII1 ^ 62) - 3 & 255 for I1Il1llIII1 in [79, 86, 73, 92, 90, 77, 79]]).decode('utf-8'): bytes([(IlII1llllI ^ 135) - 28 & 255 for IlII1llllI in [250, 2, 9, 23, 6, 15]]).decode('utf-8'), bytes([(Il11lII11111 ^ 231) - 32 & 255 for Il11lII11111 in [105, 98, 115, 152, 96, 98, 105]]).decode('utf-8'): bytes([(Ill1ll11I ^ 82) - 10 & 255 for Ill1ll11I in [31, 61, 36, 36, 45, 36, 57, 46]]).decode('utf-8'), bytes([(I1l1lIII11I1 ^ 211) - 36 & 255 for I1l1lIII11I1 in [84, 94, 75, 78]]).decode('utf-8'): bytes([(l1lllI1IlIIII ^ 58) - 38 & 255 for l1lllI1IlIIII in [75, 180, 161, 168, 174, 189]]).decode('utf-8'), bytes([(IlI1l1IIl ^ 38) - 27 & 255 for IlI1l1IIl in [168, 169, 90, 169, 166]]).decode('utf-8'): bytes([(lIl11l11llI11I ^ 135) - 39 & 255 for lIl11l11llI11I in [236]]).decode('utf-8'), bytes([(lI11Il1I1l1 ^ 199) - 23 & 255 for lI11Il1I1l1 in [189, 68, 71, 187, 66, 76, 177, 74, 187, 78, 77, 71, 65, 66, 177, 189, 65, 188, 187]]).decode('utf-8'): bytes([(ll1IIlI1I1I1I ^ 90) - 5 & 255 for ll1IIlI1I1I1I in [109, 111, 108, 100, 108, 109, 108, 99, 103, 100]]).decode('utf-8'), bytes([(l1IlIIl1I ^ 135) - 5 & 255 for l1IlIIl1I in [245, 237, 245, 243, 240, 249, 227, 255, 233, 235, 227, 185, 190]]).decode('utf-8'): bytes([(llIIlllll ^ 149) - 29 & 255 for llIIlllll in [253, 27, 5, 240, 228, 197, 227, 23, 27, 25, 197, 250, 252, 250, 28, 192, 23, 22, 254, 19, 252, 197, 235, 252, 217, 219, 229, 240, 1, 28, 229, 26, 4, 253, 216, 244, 1, 254, 203, 27, 20, 29, 254, 202, 251, 2, 193, 216, 228, 23, 230, 3, 221, 19, 21, 235, 243, 1, 7, 250, 197, 231, 253, 196, 234, 198, 199, 231, 22, 197, 243, 241, 199, 0, 202, 246, 247, 6, 216, 7, 7, 221, 18, 251, 226, 243, 221, 26, 249, 227, 245, 31, 254, 245, 5, 224, 18, 242, 228, 196, 251, 21, 226, 235, 227, 17, 25, 235, 235, 231, 241, 241]]).decode('utf-8'), bytes([(l1lIIlIl1 ^ 166) - 37 & 255 for l1lIIlIl1 in [62, 63, 50, 49, 32, 42, 44, 34, 248, 252]]).decode('utf-8'): (97121 ^ 32657) + 44307, bytes([(lIlIl1llll ^ 65) - 36 & 255 for lIlIl1llll in [205, 210, 217, 203, 204, 221, 194, 20, 21, 27]]).decode('utf-8'): bytes([(llIlI1l1I ^ 32) - 26 & 255 for llIlI1l1I in [162, 174, 174, 170, 173, 116, 105, 105, 94, 166, 103, 92, 173, 104, 161, 161, 170, 169, 166, 91, 172, 92, 95, 91, 172, 104, 93, 169, 167, 105, 166, 163, 176, 95, 105, 123, 124, 66, 169, 174, 79, 170, 94, 91, 174, 95, 173, 105, 182, 162, 174, 174, 170, 173, 116, 105, 105, 93, 169, 172, 95, 103, 92, 173, 104, 161, 161, 170, 169, 166, 91, 172, 92, 95, 91, 172, 104, 93, 169, 167, 105, 166, 163, 176, 95, 105, 123, 124, 66, 169, 174, 79, 170, 94, 91, 174, 95, 173, 105, 182, 112, 92, 108, 106, 113, 114, 94, 92, 115, 94, 108, 108, 94, 94, 115, 114, 160, 114, 95, 115, 109, 114, 112, 91, 109, 115, 91, 160, 114, 110, 112, 108]]).decode('utf-8'), bytes([(lllI111l11 ^ 76) - 26 & 255 for lllI111l11 in [206, 197, 194, 204, 207, 222, 53, 206, 55, 193, 206, 53, 7, 6, 29]]).decode('utf-8'): bytes([(III1IlI1l1l1 ^ 197) - 15 & 255 for III1IlI1l1l1 in [133, 248, 183, 181, 250, 132, 141, 131, 176, 129, 133, 141, 129, 181, 134, 180, 182, 176]]).decode('utf-8'), bytes([(I1111l1I11 ^ 195) - 26 & 255 for I1111l1I11 in [68, 188, 68, 186, 147, 137]]).decode('utf-8'): (99724 ^ 35364) + -17507, bytes([(IIll1IlI11111 ^ 98) - 21 & 255 for IIll1IlI11111 in [224, 24, 224, 22, 41, 36]]).decode('utf-8'): (42303 ^ 38878) + -7670, bytes([(l111I11I111l ^ 41) - 7 & 255 for l111I11I111l in [93, 69, 93, 79, 20, 16]]).decode('utf-8'): (73250 ^ 24369) + -78472, bytes([(IIIllII1l ^ 232) - 41 & 255 for IIIllII1l in [126, 102, 126, 96, 183, 181]]).decode('utf-8'): (66136 ^ 38572) + -98185, bytes([(lI1IIl11IIl ^ 41) - 34 & 255 for lI1IIl11IIl in [166, 174, 166, 168, 113, 126]]).decode('utf-8'): (7672 ^ 40912) + 18717, bytes([(l11lII1lI11 ^ 194) - 38 & 255 for l11lII1lI11 in [81, 73, 81, 71, 158, 158]]).decode('utf-8'): (85230 ^ 33547) + -113274, bytes([(I1lIlI1lI1II1l ^ 139) - 7 & 255 for I1lIlI1lI1II1l in [255, 231, 255, 237, 182, 181]]).decode('utf-8'): (77394 ^ 67828) + 42143, bytes([(I1II1Il1I1I ^ 49) - 19 & 255 for I1II1Il1I1I in [72, 77, 73, 78, 70, 67, 123, 114]]).decode('utf-8'): (83080 ^ 3749) + -84523, bytes([(l11I11IIII1 ^ 235) - 12 & 255 for l11I11IIII1 in [149, 154, 152, 158, 144, 145, 128, 132, 144, 155, 154, 128, 213, 169]]).decode('utf-8'): bytes([(I1IIll1IIl ^ 75) - 37 & 255 for I1IIll1IIl in [37, 34]]).decode('utf-8'), bytes([(l1lIllll11I ^ 81) - 35 & 255 for l1lIllll11I in [216, 221, 217, 222, 214, 211, 5, 2, 6]]).decode('utf-8'): (6937 ^ 22908) + 36795, bytes([(lI1IIll11ll1II ^ 198) - 10 & 255 for lI1IIll11ll1II in [168, 169, 182, 173, 185, 176, 184, 175, 171, 176, 181, 169, 190, 184, 175, 70, 169, 186, 187, 181, 191, 190]]).decode('utf-8'): bytes([(lIIIlIl1Il1IIl ^ 78) - 12 & 255 for lIIIlIl1Il1IIl in [115, 116, 115, 113, 15, 116, 113]]).decode('utf-8'), bytes([(lllI1lll1 ^ 65) - 40 & 255 for lllI1lll1 in [217, 213, 200, 224, 198, 217, 210, 206]]).decode('utf-8'): bytes([(Il1lI1ll11 ^ 160) - 9 & 255 for Il1lI1ll11 in [204, 216, 214, 151, 205, 221, 220, 151, 207, 219, 206, 206, 207, 210, 219, 206, 221, 209]]).decode('utf-8')}}

def _get_region_profile(region: str) -> Dict[str, Any]:
    if 46 * 46 + 28 < 0:
        lIIll1I1I1llI = b'yK)\xbc\xe1\xd3\xc9\xf6I\x1d\xd6\x0fP\xbe\x07R\xf0'
    return REGION_PROFILES.get((region or bytes([(I1lIIl1llll ^ 168) - 9 & 255 for I1lIIl1llll in [250, 229]]).decode('utf-8')).upper(), REGION_PROFILES['DEFAULT'])

def get_app_version(region: str='ID') -> str:
    lI1lIl1111l1l1 = _get_region_profile(region)
    try:
        return play_scraper(lI1lIl1111l1l1['play_pkg']).get(bytes([(l11I1IlII1 ^ 42) - 18 & 255 for l11I1IlII1 in [162, 93, 174, 175, 81, 171, 170]]).decode('utf-8')) or lI1lIl1111l1l1['default_client_version']
    except Exception:
        return lI1lIl1111l1l1['default_client_version']
_BRR_14_1 = bytes([(IIlll11Ill11 ^ 209) - 38 & 255 for IIlll11Ill11 in [135, 143, 143, 185, 143, 137, 136, 189, 138, 186, 182, 187, 182, 141, 134, 186, 135, 137, 135, 134, 135, 134, 135, 135, 135, 135, 135, 135, 135, 135, 135, 135, 135, 135, 134, 136, 135, 135, 135, 137, 135, 135, 134, 134, 135, 135, 135, 134, 139, 189, 140, 136, 137, 143, 185, 141, 135, 189, 135, 135, 135, 135, 135, 135, 139, 141, 140, 141, 137, 138, 134, 139, 135, 135, 135, 135, 135, 135, 135, 135, 135, 135, 135, 135, 135, 135, 135, 135, 135, 135, 135, 135, 135, 135, 135, 135, 135, 135, 135, 135, 135, 135, 135, 135, 135, 135, 135, 135, 135, 135, 93, 93, 135, 135, 135, 135, 135, 135, 135, 135, 88, 86, 88, 93, 86, 134, 141, 91]]).decode('utf-8')
_BRR_14_3 = '7e585b531407064e5c060f5c545605510454060e0f565a0855000f5700035a530501545107070f061109074b7d5c47424e1e061e091f1409034b0651787401576e46627e7d644e407464567f730e770f637c047f7f051506447b5a645670557f4279637f76515773704f597657585a5b565764410b115e59594c1e647e1a714642094a606a66470644425348544360134b7f4e400f6f7d705d426a1e410e0a150701447c7d404954417d7c43047e42537d64797c07467f780c5c6e0e797e0b140e4a460f6618536265196d0f7241625c4453437e5d4e1d7819574e44790c14044b1d704a5c70461740565e78586c404f455a5a03070f634e0640517f0a1b084b734f02707b5b4f79080300447a664575624c725b7d5552565b5c02051506004d060f475f4e737f7d5f0c677342414c7066536701705f70615d4c510f1b054b701a0652646507764e1d055e055f600257431957057013771c61070b150644504e7f50407c6e770763610345696871036442551d4b4c007f74720b1404064e49710113505e4479517a405363634a434207004e78014d5f784f700a15024a59444b5f7f5e5f5c774554435f1362705041547c6641190b6c6c4005'
_BRR_14_7 = bytes([(IIll1l1Ill11l ^ 77) - 9 & 255 for IIll1l1Ill11l in [119, 33, 116, 13, 112, 112, 112, 38, 112, 118, 116, 115, 116, 115, 116, 115, 116, 115, 116, 13, 119, 114, 119, 33, 114, 118, 13, 34, 13, 119, 114, 113, 13, 113, 114, 15, 13, 38, 115, 34, 115, 112, 13, 119, 115, 116, 115, 113, 115, 112, 115, 113]]).decode('utf-8')
_BRR_14_11 = 'bbSQ68RnTqvPAtV2KyoVlUpGpMXJXdsTiFVIfJ+7BSOgmZQUjUvIfl0abSNF8A1HaobXTtLCKIlke271rUesYIqWs6tBxcqptWSENyp+OpIiHEebgPPkp8mJfTKx7/xyTOd5+r5nUtDiWOsvk4x70kFRzYYsXslFyxgcs7i+Gd8pistEh4oIKBhK/pqObAPonP2MRfykXVlwr2aqYNWaiKvwg160yg5QMrxBhKPEktDUEREOLOOqTn7BgyPCchOSmO3O8665pTjHzZx4wKV+Hz7KcuPNqZMWBrsFwcw8/eACZfvSWDZKhXivvchspGQatFjdQV83z+czsP+ALOPx2Rvf1Yw1LAp5PgOw2clCOQ9hOxyyv8mq4RDK1cJDGOT/L8xrv08eZpExjA7g5P6uf0B8To3U8sKTKHevbdoRAC/lUfWL9PaS6jLp9cN9VLgpe1/xpLkc8dw9X4PpGswKOeeuR2Vm8oX15lhOWj3oLMfzgXssimHxrAQrRG/nHre5Nn4cXhnA/MAG3SrDErspw+lquHeq4ZGjUpxo+fjKk2SymcYgAO2RW0IsyV9b9vJ5j771OZd2PJs05ThGtVgFA/hWg/tAmYv5S0y4y52b1AOiaqtkmp6HNjguqYIaE90v5uOmlBOBeMwMD/Lb3mRs9vQRTZNxN3nsQ/2FZwMbt52n3pUNmSvfLyacmJ1nZy2LDTIXAbRXgk561x4='

def dz_br_create_team(key, iv, game_version='1.135.3', region='BD'):
    l11l1llII = str(region or bytes([(I1lII1llI11I ^ 39) - 27 & 255 for I1lII1llI11I in [122, 120]]).decode('utf-8')).upper()
    llIIIIllI = {(57104 ^ 5370) + -52201: (65052 ^ 10890) + -54421, (57092 ^ 57595) + -16381: {(97783 ^ 33904) + -129413: bytes.fromhex(bytes([(llIIIl111I1ll ^ 219) - 9 & 255 for llIIIl111I1ll in [226, 225]]).decode('utf-8')), (7419 ^ 98574) + -105970: (30446 ^ 10935) + -23640, (56551 ^ 97885) + -107190: (68606 ^ 46974) + -113789, (15167 ^ 86861) + -92269: bytes([(lllll1l111 ^ 97) - 18 & 255 for lllll1l111 in [22, 225]]).decode('utf-8'), (72148 ^ 25028) + -96264: [{(7401 ^ 68399) + -71621: bytes([(IIllIlll1 ^ 137) - 18 & 255 for IIllIlll1 in [210, 223, 220, 205]]).decode('utf-8'), (71692 ^ 84149) + -20662: l11l1llII}, {(12802 ^ 10876) + -6269: bytes([(l1lI11IIII ^ 217) - 10 & 255 for l1lI11IIII in [138, 151, 148, 228]]).decode('utf-8'), (59151 ^ 89739) + -113025: l11l1llII}, {(27197 ^ 95763) + -72749: bytes([(llIIl1111l ^ 191) - 12 & 255 for llIIl1111l in [234, 239, 240, 130]]).decode('utf-8'), (60103 ^ 75052) + -118760: l11l1llII}], (92488 ^ 91412) + -3155: (64419 ^ 32540) + -33981, (21337 ^ 25143) + -12644: bytes.fromhex(bytes([(IlIIll1111Il ^ 167) - 30 & 255 for IlIIll1111Il in [233, 232, 233, 240, 233, 216, 233, 39, 232, 247, 232, 240, 247, 233, 247, 242, 247, 240]]).decode('utf-8')), (25747 ^ 55341) + -48307: (74153 ^ 51784) + -125920, (1620 ^ 26762) + -28369: (92885 ^ 97903) + -5305, (51998 ^ 71032) + -122456: {(38071 ^ 43940) + -16146: _BRR_14_1, (52430 ^ 71315) + -121435: (98272 ^ 55982) + -107673, (64598 ^ 90093) + -107448: bytes.fromhex(_BRR_14_3), (20392 ^ 86688) + -72964: bytes([(IlllllII1 ^ 36) - 27 & 255 for IlllllII1 in [181, 80, 80, 92]]).decode('utf-8'), (78296 ^ 35417) + -113531: (47198 ^ 88635) + -123481, (72624 ^ 71029) + -3774: bytes.fromhex(_BRR_14_7), (90791 ^ 9714) + -83789: str(game_version or bytes([(IIl11lI11l111 ^ 222) - 4 & 255 for IIl11lI11l111 in [235, 236, 235, 233, 231, 236, 232]]).decode('utf-8')), (45305 ^ 99035) + -78361: (85038 ^ 35391) + -116235, (96995 ^ 13300) + -84237: (11254 ^ 53294) + -64471, (82800 ^ 41337) + -123390: b'\x03' + _BRR_14_11.encode()}, (78452 ^ 7220) + -77357: (97437 ^ 96487) + -817, (87919 ^ 12699) + -91871: bytes.fromhex(bytes([(I11I1I11III ^ 156) - 36 & 255 for I11I1I11III in [203, 199, 196, 22, 197, 202, 201, 193, 197, 197]]).decode('utf-8')), (83295 ^ 81799) + -31424: OB56_MAP_RESOURCES}}
    return dz_br_create_packet(dz_br_create_proto(llIIIIllI).hex(), _dz_br_prefix(l11l1llII), key, iv)

def dz_br_create_proto(fields):
    return create_proto(fields)

def dz_br_create_packet(hex_data, prefix, key, iv):
    return create_packet(hex_data, prefix, key, iv)

def _dz_br_prefix(region='BD'):
    IllIIIIlI111 = str(region).upper() if region else bytes([(IIl1III1lllI ^ 52) - 39 & 255 for IIl1III1lllI in [93, 95]]).decode('utf-8')
    if IllIIIIlI111 == bytes([(Ill111llIll ^ 164) - 13 & 255 for Ill111llIll in [242, 255, 245]]).decode('utf-8'):
        return bytes([(I11111llII11l1 ^ 113) - 38 & 255 for I11111llII11l1 in [39, 42, 38, 43]]).decode('utf-8')
    if IllIIIIlI111 == bytes([(l11l11I1111I ^ 127) - 29 & 255 for l11l11I1111I in [32, 30]]).decode('utf-8'):
        return bytes([(lIIlll1lIIll ^ 215) - 28 & 255 for lIIlll1lIIll in [155, 134, 154, 130]]).decode('utf-8')
    return bytes([(l1l1IIlIlI1I ^ 142) - 3 & 255 for l1l1IIlIlI1I in [189, 182, 186, 182]]).decode('utf-8')

def dz_br_join_match(account_id, group_id, key, iv, region='BD', game_version='1.135.3'):
    I1II1llIl11II = str(region or bytes([(II1lI1IIIll11 ^ 39) - 5 & 255 for II1lI1IIIll11 in [96, 110]]).decode('utf-8')).upper()
    l1IlllI11I1l1 = {(84906 ^ 20349) + -66774: (44306 ^ 97638) + -118896, (76043 ^ 81077) + -5564: {(29101 ^ 57187) + -44749: int(account_id), (61222 ^ 88107) + -112394: int(account_id), (60651 ^ 93008) + -100279: bytes.fromhex(bytes([(Ill11IlII1II1 ^ 151) - 29 & 255 for Ill11IlII1II1 in [218, 217, 218, 195, 218, 193, 218, 233, 218, 232, 217, 216, 218, 20, 217, 193, 216, 218, 216, 195, 216, 193]]).decode('utf-8')), (74477 ^ 4195) + -78470: (18493 ^ 15016) + -29332, (99429 ^ 4060) + -101296: {(81978 ^ 19990) + -69163: bytes([(llIlI11l1I1lI ^ 42) - 23 & 255 for llIlI11l1I1lI in [109, 101, 119, 115, 114, 96, 96, 115, 109, 102, 99, 99, 109, 102, 99, 109, 109, 99, 109, 97, 98, 115, 109, 99, 99, 99, 99, 99, 109, 109, 109, 100, 109, 109, 109, 112, 109, 109, 109, 98, 109, 109, 109, 97, 109, 109, 109, 102, 97, 100, 118, 99, 103, 102, 114, 118, 98, 109, 101, 109, 100, 100, 122, 102, 97, 103, 100, 103, 99, 102, 98, 97, 98, 98, 109, 98, 109, 97, 109, 100, 103, 87, 82, 99, 86, 101, 100, 100, 109, 86, 100, 97, 101, 80, 96, 87, 103, 82, 103, 101, 86, 81, 100, 102, 109, 109, 109, 109, 109, 109, 87, 87, 109, 101, 109, 101, 109, 102, 109, 109, 80, 82, 80, 87, 82, 98, 103, 81]]).decode('utf-8'), (52984 ^ 75939) + -124505: (49396 ^ 14756) + -63589, (53351 ^ 90508) + -111080: {(16366 ^ 46091) + -35799: (21306 ^ 61409) + -48267, (63517 ^ 68672) + -128082: (66340 ^ 76165) + -10827}, (34764 ^ 26038) + -57974: bytes([(I11ll1llII ^ 200) - 3 & 255 for I11ll1llII in [182, 148, 151, 157]]).decode('utf-8'), (29040 ^ 27739) + -7461: (63025 ^ 61409) + -6595, (10155 ^ 26540) + -16384: {(41414 ^ 3515) + -44155: (1916 ^ 15944) + -14640}, (50850 ^ 4096) + -54938: str(game_version), (72958 ^ 11890) + -78467: (66579 ^ 69109) + -2532, (84338 ^ 88495) + -4307: (44465 ^ 30079) + -55501, (19075 ^ 2250) + -16958: bytes([(I11IIl1IIIII ^ 142) - 23 & 255 for I11IIl1IIIII in [201, 196, 195, 199, 195, 199, 194, 196, 194, 198]]).decode('utf-8')}, (43571 ^ 12673) + -39848: str(group_id), (33075 ^ 29936) + -62904: {(51880 ^ 66916) + -118731: bytes([(l1II1Il1I11 ^ 65) - 6 & 255 for l1II1Il1I11 in [14, 11, 8, 118]]).decode('utf-8'), (45317 ^ 64720) + -19923: (23846 ^ 5695) + -19118, (28352 ^ 19048) + -9381: I1II1llIl11II}, (99258 ^ 63162) + -95475: bytes([(IlIIlI11I1ll ^ 137) - 7 & 255 for IlIIlI11I1ll in [229, 252]]).decode('utf-8'), (24658 ^ 63960) + -39290: bytes([(llll1I1lllI1 ^ 232) - 32 & 255 for llll1I1lllI1 in [187, 191, 188, 110, 189, 186, 185, 177]]).decode('utf-8'), (61928 ^ 10790) + -56250: {(59506 ^ 36222) + -25867: (43237 ^ 92017) + -118655}, (76070 ^ 88676) + -29483: bytes([(ll1IIIIl11I ^ 214) - 12 & 255 for ll1IIIIl11I in [187, 189, 148, 151, 233, 150, 150, 146, 147, 146, 149, 233, 234, 148, 151, 147, 234, 148, 233, 148, 232]]).decode('utf-8'), (50312 ^ 94421) + -111685: bytes([(lll1IIIIIl1I ^ 186) - 10 & 255 for lll1IIIIIl1I in [200, 196, 196, 192, 199, 254, 131, 131, 212, 204, 141, 199, 203, 141, 192, 198, 195, 212, 197, 215, 196, 201, 195, 194, 130, 202, 198, 213, 213, 202, 201, 198, 213, 205, 195, 214, 201, 204, 213, 130, 215, 195, 205, 131]]).decode('utf-8'), (84094 ^ 49779) + -100850: {(47440 ^ 27169) + -54128: (91839 ^ 29168) + -71501, (83583 ^ 23047) + -72822: (68445 ^ 39507) + -102666}}}
    return dz_br_create_packet(dz_br_create_proto(l1IlllI11I1l1).hex(), _dz_br_prefix(I1II1llIl11II), key, iv)

def dz_br_start_match(account_id, key, iv, region='BD'):
    if 74 * 74 + 66 < 0:
        IIIlIll11II1 = b'uA3i\xbb\x93/\x90\xad3\xf8\xbc'
    lIll1IlI1I = str(region or bytes([(lI1IIII1Il ^ 52) - 14 & 255 for lI1IIII1Il in [100, 102]]).decode('utf-8')).upper()
    lIlI1Il1l1llI = {(28583 ^ 99775) + -125463: (78852 ^ 82276) + -30039, (85067 ^ 1252) + -84141: {(1979 ^ 65722) + -67328: int(account_id), (83525 ^ 62177) + -111773: {(60902 ^ 19244) + -42697: bytes([(ll111lI1l1I1 ^ 204) - 17 & 255 for ll111lI1l1I1 in [150, 153, 152, 142]]).decode('utf-8'), (27059 ^ 5779) + -32542: (36565 ^ 37083) + -7284, (99382 ^ 60248) + -94059: lIll1IlI1I}}}
    return dz_br_create_packet(dz_br_create_proto(lIlI1Il1l1llI).hex(), _dz_br_prefix(lIll1IlI1I), key, iv)

def dz_br_get_team(account_id, key, iv):
    if 24 * 24 + 22 < 0:
        Il111IIlIlll = b'\x95R@/\xbc\xfe\\\x13\xbeNBR'
    return dz_br_create_packet(dz_br_create_proto({(57042 ^ 35908) + -21141: (11785 ^ 7402) + -12955, (78169 ^ 68400) + -14951: {(94773 ^ 6022) + -91570: int(account_id)}}).hex(), bytes([(lII1l11ll ^ 232) - 38 & 255 for lII1l11ll in [190, 179, 191, 179]]).decode('utf-8'), key, iv)
KaWsAr_create_team = dz_br_create_team
KaWsAr_create_proto = dz_br_create_proto
KaWsAr_create_packet = dz_br_create_packet
_KaWsAr_br_prefix = _dz_br_prefix
KaWsAr_join_match = dz_br_join_match
KaWsAr_start_match = dz_br_start_match
KaWsAr_get_team = dz_br_get_team
_REAL_CLIENT_PROFILE = {(31454 ^ 80056) + -82526: bytes([(lII111l1lIIl1l ^ 227) - 11 & 255 for lII111l1lIIl1l in [175, 154, 140, 158, 153, 151, 140, 200, 185, 189, 200, 223, 220, 200, 217, 200, 175, 184, 183, 219, 221, 220, 200, 208, 131, 184, 223, 175, 218, 222, 221, 223, 216, 216, 163, 218, 216, 216, 161, 217, 179, 223, 221, 163, 178, 128, 128, 189, 179, 179, 134, 179, 222, 215]]).decode('utf-8'), (82474 ^ 43821) + -125182: bytes([(l1IIl11ll ^ 72) - 9 & 255 for l1IIl11ll in [25, 34, 63, 37, 57, 38, 61, 37]]).decode('utf-8'), (43729 ^ 85315) + -124806: (88149 ^ 33126) + -119467, (30547 ^ 16718) + -13840: (11970 ^ 75627) + -67259, (37689 ^ 90525) + -127638: bytes([(II1I1Illl ^ 46) - 20 & 255 for II1I1Illl in [105, 105, 98]]).decode('utf-8'), (75939 ^ 58770) + -118050: bytes([(Illl111lIlI1ll ^ 151) - 16 & 255 for Illl111lIlI1ll in [198, 245, 202, 17, 208, 167, 241, 193, 247, 17, 212, 167, 201, 194, 200, 201, 167, 27, 167, 213, 215, 215, 213, 167, 27, 167, 223]]).decode('utf-8'), (6254 ^ 70847) + -68801: (81306 ^ 80725) + 1959, (11138 ^ 75651) + -68592: bytes([(IIIlll1lIl1IlI ^ 39) - 20 & 255 for IIIlll1lIl1IlI in [70, 82, 167, 90, 102, 124, 110, 97]]).decode('utf-8'), (51752 ^ 53347) + -6713: bytes([(I111ll1lll1l ^ 145) - 35 & 255 for I111ll1lll1l in [227, 2, 25, 0, 251, 254, 210, 249, 231, 210, 199, 192, 196, 210, 8, 197, 192, 4, 199, 202, 2, 197, 193, 194, 197, 20, 25, 6, 194, 193, 1, 20, 7, 196, 8, 198, 197, 19, 194, 192, 200, 22, 196, 194, 25, 23, 194, 198, 197, 25, 201, 197, 20, 196, 24, 196, 22, 196, 201, 22, 24, 23, 196, 200, 201, 201, 202, 200, 25, 20, 25, 202]]).decode('utf-8'), (36894 ^ 89794) + -118468: bytes([(I11Ill1lIl ^ 56) - 10 & 255 for I11Ill1lIl in [106, 83, 64, 86, 74, 87, 78, 86]]).decode('utf-8'), (9220 ^ 85196) + -92335: bytes([(I11II1llIl1I1I ^ 43) - 10 & 255 for I11II1llIl1I1I in [86, 64, 92, 86, 84, 83, 90, 1, 118, 124, 28, 100, 16, 22, 20, 123]]).decode('utf-8'), (82014 ^ 99906) + -50659: bytes([(I1IIl11lll111 ^ 86) - 20 & 255 for I1IIl11lll111 in [29, 30, 16, 26, 32, 16, 31, 17, 46, 47, 44, 33, 19, 28, 30, 18, 19, 26, 33, 28, 18, 30, 35, 19, 47, 32, 32, 44, 47, 32, 46, 44]]).decode('utf-8'), (10268 ^ 20020) + -26092: (49877 ^ 50119) + 51763, (15877 ^ 75533) + -71883: (66708 ^ 98187) + -26164, (88079 ^ 72035) + -16686: (42227 ^ 54876) + -25636, (47649 ^ 56876) + -25550: (39529 ^ 14257) + -44501, (20513 ^ 52698) + -40379: (76050 ^ 45335) + -98970, (8389 ^ 55242) + -63182: (50966 ^ 69773) + -68694, (26486 ^ 23274) + -15706: (38851 ^ 93088) + -124664, (58276 ^ 57415) + -928: (27050 ^ 30244) + 43959, (31241 ^ 43499) + -54168: bytes([(l1l1lIlII11l1l ^ 27) - 13 & 255 for l1l1lIlII11l1l in [39, 106, 117, 154, 117, 39, 117, 102, 102, 39, 144, 144, 157, 85, 75, 155, 120, 94, 69, 71, 99, 93, 71, 105, 158, 111, 117, 108, 127, 69, 70, 91, 38, 85, 81, 81, 39, 107, 103, 97, 32, 106, 154, 155, 32, 104, 100, 105, 105, 104, 109, 100, 105, 154, 110, 33, 84, 109, 119, 159, 70, 120, 100, 100, 110, 125, 65, 36, 96, 125, 96, 107, 107, 36, 93, 101, 95, 69, 81, 81, 39, 98, 109, 116, 39, 117, 100, 97]]).decode('utf-8'), (21981 ^ 89438) + -67638: bytes([(lII1lllIIll1 ^ 144) - 21 & 255 for lII1lllIIll1 in [220, 217, 215, 221, 231, 215, 218, 216, 233, 234, 235, 232, 214, 219, 217, 213, 214, 221, 232, 219, 213, 217, 230, 214, 234, 231, 231, 235, 234, 231, 233, 235, 1, 212, 233, 230, 25, 230, 212, 230, 21, 21, 212, 3, 3, 30, 198, 200, 24, 251, 221, 246, 244, 16, 222, 244, 234, 29, 236, 230, 239, 252, 246, 245, 216, 213, 198, 194, 194, 212, 232, 20, 18, 211, 233, 25, 24, 211, 235, 23, 234, 234, 235, 238, 23, 234, 25, 237, 210, 199, 238, 228, 28, 245, 251, 23, 23, 237, 254, 242, 215, 19, 254, 19, 232, 232, 215, 222, 22, 220, 246, 194, 194, 212, 231, 230, 24, 234, 211, 230, 21, 16]]).decode('utf-8'), (83193 ^ 58963) + -107088: bytes([(I1l1ll11Il1 ^ 46) - 20 & 255 for I1l1ll11Il1 in [113, 82, 167, 174, 172, 91]]).decode('utf-8'), (24254 ^ 89944) + -65931: bytes([(I1ll111IlIlIll ^ 221) - 15 & 255 for I1ll111IlIlIll in [142]]).decode('utf-8'), (30436 ^ 23865) + -11135: bytes([(l1IllIlllI11Il ^ 22) - 12 & 255 for l1IllIlllI11Il in [65, 107, 105, 66, 118, 41, 115, 103, 107, 109, 41, 72, 78, 72, 110, 82, 103, 100, 76, 99, 78, 41, 123, 78, 45, 43, 73, 66, 149, 110, 73, 104, 150, 65, 42, 70, 149, 76, 91, 107, 102, 97, 76, 88, 75, 144, 85, 42, 118, 103, 116, 147, 33, 99, 121, 123, 67, 149, 151, 72, 41, 119, 65, 86, 120, 84, 87, 119, 100, 41, 67, 69, 87, 146, 88, 68, 71, 148, 42, 151, 151, 33, 96, 75, 112, 67, 33, 104, 77, 115, 89, 111, 76, 89, 105, 114, 96, 64, 118, 86, 75, 121, 112, 123, 115, 101, 109, 123, 123, 119, 69, 69]]).decode('utf-8'), (37434 ^ 73641) + -101683: bytes([(lI1I1l1l11 ^ 128) - 25 & 255 for lI1I1l1l11 in [20, 187, 252, 14, 11, 248, 11, 250, 13, 254, 187, 211, 7, 14, 5, 5, 197, 187, 12, 14, 9, 9, 8, 11, 13, 248, 254, 13, 252, 203, 187, 211, 255, 250, 5, 12, 254, 22]]).decode('utf-8'), (27189 ^ 63494) + -37323: (28652 ^ 45173) + -3449, (51348 ^ 44432) + -25755: (53364 ^ 21471) + -33706, (44503 ^ 55617) + -29740: bytes([(IlII11lI1III ^ 216) - 37 & 255 for IlII11lI1III in [85, 65, 65, 77, 64, 135, 140, 140, 81, 73, 138, 95, 64, 139, 84, 84, 77, 76, 73, 94, 79, 95, 82, 94, 79, 139, 80, 76, 74, 140, 73, 86, 67, 82, 140, 190, 191, 181, 76, 65, 162, 77, 81, 94, 65, 82, 64, 140, 121, 85, 65, 65, 77, 64, 135, 140, 140, 80, 76, 79, 82, 138, 95, 64, 139, 84, 84, 77, 76, 73, 94, 79, 95, 82, 94, 79, 139, 80, 76, 74, 140, 73, 86, 67, 82, 140, 190, 191, 181, 76, 65, 162, 77, 81, 94, 65, 82, 64, 140, 121, 131, 95, 143, 141, 132, 133, 81, 95, 134, 81, 143, 143, 81, 81, 134, 133, 83, 133, 82, 134, 128, 133, 131, 94, 128, 134, 94, 83, 133, 129, 131, 143]]).decode('utf-8'), (93860 ^ 69999) + -32608: DEFAULT_VERCFG_SIGN}

def _pb_encode_ordered(fields: Dict[int, Any]) -> bytes:
    if 35 * 35 + 86 < 0:
        ll111111III = b'u\x88\x17D\xb1MM\xaa/"\xb1'
    Ill11lI1lI = bytearray()
    for ll1Il1II11 in sorted((int(k) for k in fields.keys())):
        Il11ll1I1 = fields[ll1Il1II11] if ll1Il1II11 in fields else fields.get(str(ll1Il1II11))
        if Il11ll1I1 is None:
            continue
        if isinstance(Il11ll1I1, bool):
            Il11ll1I1 = int(Il11ll1I1)
        if isinstance(Il11ll1I1, int):
            Ill11lI1lI.extend(_pb_varint(ll1Il1II11, Il11ll1I1))
        elif isinstance(Il11ll1I1, (bytes, bytearray)):
            Ill11lI1lI.extend(_pb_length(ll1Il1II11, bytes(Il11ll1I1)))
        else:
            Ill11lI1lI.extend(_pb_length(ll1Il1II11, str(Il11ll1I1)))
    return bytes(Ill11lI1lI)
_FIELD_102_BYTES = bytes.fromhex(bytes([(IIIllI1l1I111l ^ 231) - 31 & 255 for IIIllI1l1I111l in [180, 179, 168, 181, 180, 179, 180, 180, 179, 177, 179, 179, 168, 101, 168, 177, 178, 178]]).decode('utf-8'))
_OB56_102 = bytes.fromhex(bytes([(ll11llll1I1lI1 ^ 137) - 6 & 255 for ll11llll1I1lI1 in [179, 238, 178, 177, 190, 180, 190, 180, 178, 183, 178, 238, 178, 229, 191, 183, 179, 183, 178, 176, 191, 226, 190, 180, 191, 226, 178, 183, 190, 190, 191, 227, 190, 180, 176, 238, 178, 227, 191, 178, 191, 183, 178, 179, 178, 224, 180, 176, 191, 182, 190, 179, 191, 180, 181, 238, 190, 178, 191, 180, 178, 177, 178, 225, 179, 176, 181, 225, 178, 238, 191, 190, 181, 177]]).decode('utf-8'))
_OB56_108 = bytes.fromhex('474752450101010074020000a1c032da9739fca9d42675b36ae2d8bb1eb62363db9e9aacf5e31b69bba429f196af2a8d07fc613241718f7b614109fa3ad737f74ed07d8102719606abe4a08b9535b4edebc820f32a71b5ec6c13691b95ff26dc3fc04c7b56961743ba398580cc82fe653005f417a05814f4d9a724a4b0c88954c141c765de7ee4833cf72db56cb65b041440fbc85cb901eb6a8c391989645e18233d40eb488411d71cda9af027b9746d05a8d4eafa737db9dd4a876eee8ccb5a7d76ae9ac3c786a2e601bc0ebd50696a34b3b0e0e6ba74b4608cd73b3a513acda9eddc05d23dad74b4840d99e1c7abb7d880c1519806124ba63aeda42a5658e45b7311d5a7d0e1d1e17c95bb83c9f23c6d5ffa32ef2aa1314084727fff95704f5194e2f79cd02c5dd5407a31fade65f53246d7f1f2672ebad8ecbd5cef2f55358f20307b80642f2b694bb34bb51a3eebf615f9e0dc8157f15adea4fb1187daeaf11141c5f4299bdfebf5da802ffcaa2d2c1dcda0ecba2af2fb95a03a93a60189508f1d55a3e8759fc12f1589a40be776f941250127a3a4c50cfb3c5272201181c615a479ff73b269f4d0ad427ec9579fec714ce46821db1285f3aa6c4ac08c18d209dd1db665c497f24926fb63ffc299236bc12b8b0a8eec7b02fa1bd2a0d163b52520706a96aeda5b715144ad6f43760ac1b8e64d5513c4eb0a7beb8f1fc45acc92a8f7cee77fee3e3411a94fb81921ab347a61284d2031899677a0efe11a4fa40a46e53ff3d9e1e333de215eeaab16d8f16885c45f1a11cf28d4fe3d08f58d34a0a326bb9bc4374fc5ebf3f8df781630b04d106791397c26a37f891aeb1722b72c3c21789f0753d63d508b2705d62a4b5671aefae8e902c041dea04bdbf71523a85bbbb3798e162133017d4751665cd1f6f3959dd5d48d7873541b8c0ade5731e94b8177f6b089')

def _build_real_login_fields(access_token, open_id, platform, client_version, dev=None, lang_code='en', region='BD', client_version_code=None) -> Dict[int, Any]:
    if 47 * 47 + 56 < 0:
        lll1IlI1IlI11 = b'\x05Z\x8cZ\x10\x13\xf3\x95'
    llIIl11l1Il = str(platform)
    I1llIll11 = int(platform) if str(platform).isdigit() else (6371 ^ 38360) + -36151
    l1I1l11lIIl = str(region or bytes([(IIIll1I11 ^ 140) - 39 & 255 for IIIll1I11 in [229, 231]]).decode('utf-8')).upper()
    Il111ll11 = _get_region_profile(l1I1l11lIIl)
    Il1I1III1IIIlI = dict(_REAL_CLIENT_PROFILE)
    if l1I1l11lIIl == bytes([(l1llI11I111I ^ 60) - 15 & 255 for l1llI11I111I in [100, 97, 111]]).decode('utf-8'):
        Il1I1III1IIIlI.update({(86568 ^ 1143) + -87639: Il111ll11['os_version'], (41396 ^ 90821) + -115557: Il111ll11['screen_w'], (85101 ^ 46637) + -129587: Il111ll11['screen_h'], (6540 ^ 71819) + -65785: Il111ll11['dpi'], (83046 ^ 94765) + -13884: Il111ll11['cpu_details'], (93736 ^ 67876) + -26364: Il111ll11['mem_field_16'], (21712 ^ 89772) + -68203: Il111ll11['gpu_renderer'], (45837 ^ 15878) + -36089: Il111ll11['gpu_version'], (18279 ^ 71747) + -89867: Il111ll11['model'], (17623 ^ 17445) + -185: Il111ll11['apk_hash'], (89730 ^ 40126) + -115200: Il111ll11['mem_60'], (2742 ^ 51056) + -52617: Il111ll11['mem_61'], (61707 ^ 70165) + -123616: Il111ll11['mem_62'], (59266 ^ 39272) + -32426: Il111ll11['mem_64'], (14071 ^ 60765) + -56169: Il111ll11['mem_65'], (76588 ^ 79322) + -7860: Il111ll11['mem_66'], (94207 ^ 60012) + -99664: Il111ll11['mem_67'], (63064 ^ 47222) + -19924: Il111ll11['city'], (18151 ^ 89686) + -71766: Il111ll11['state'], (82936 ^ 25230) + -74008: Il111ll11['memory_sig_94'], (93397 ^ 43599) + -116274: Il111ll11['field_104'], (90489 ^ 91439) + -1004: Il111ll11['hotfix_106']})
    Il1I1III1IIIlI[107] = _VERCFG_SIGN_CACHE.get(l1I1l11lIIl, Il111ll11.get(bytes([(IlI1l1lI11l ^ 186) - 32 & 255 for IlI1l1lI11l in [50, 53, 46, 60, 51, 34, 197, 50, 59, 41, 50, 197, 235, 234, 237]]).decode('utf-8')) or DEFAULT_VERCFG_SIGN)
    if isinstance(dev, dict):
        if dev.get(bytes([(lIIIIlIlIl1II ^ 65) - 13 & 255 for lIIIIlIlIl1II in [193, 199, 193, 192, 51, 59, 45, 193, 61, 50, 192, 197, 47, 62, 51]]).decode('utf-8')):
            Il1I1III1IIIlI[8] = str(dev['system_software'])
        if dev.get(bytes([(IIIlIIllll1I1l ^ 232) - 24 & 255 for IIIlIIllll1I1l in [99, 147, 98, 149, 149, 110, 159, 103, 105, 148, 100, 104]]).decode('utf-8')):
            try:
                Il1I1III1IIIlI[12] = int(dev['screen_width'])
            except Exception:
                pass
        if dev.get(bytes([(I1l1I11I11l ^ 66) - 35 & 255 for I1l1I11I11l in [212, 196, 215, 202, 202, 211, 192, 201, 202, 206, 200, 201, 213]]).decode('utf-8')):
            try:
                Il1I1III1IIIlI[13] = int(dev['screen_height'])
            except Exception:
                pass
        if Il1I1III1IIIlI.get((4145 ^ 79773) + -75680, (25694 ^ 6085) + -29595) < Il1I1III1IIIlI.get((74963 ^ 4450) + -79268, (1227 ^ 16807) + -17772):
            Il1I1III1IIIlI[12], Il1I1III1IIIlI[13] = (Il1I1III1IIIlI[13], Il1I1III1IIIlI[12])
        if dev.get(bytes([(IlIlIl1l1l11 ^ 235) - 33 & 255 for IlIlIl1l1l11 in [127, 111, 120, 109, 109, 100, 107, 110, 122, 97]]).decode('utf-8')):
            Il1I1III1IIIlI[14] = str(dev['screen_dpi'])
        if dev.get(bytes([(llI1111l1Illl1 ^ 25) - 3 & 255 for llI1111l1Illl1 in [106, 108, 107, 127, 113, 111, 111, 107, 108, 123, 126, 113, 110, 125, 117, 118, 111]]).decode('utf-8')):
            Il1I1III1IIIlI[15] = str(dev['processor_details'])
        if dev.get(bytes([(IIll11IlIlll ^ 91) - 18 & 255 for IIll11IlIlll in [36, 44, 36, 218, 223, 208]]).decode('utf-8')):
            try:
                Il1I1III1IIIlI[16] = int(dev['memory'])
            except Exception:
                pass
        if dev.get(bytes([(lIlII1IllI1I ^ 58) - 21 & 255 for lIlII1IllI1I in [70, 191, 176, 78, 189, 64, 185, 67, 64, 189, 64, 189]]).decode('utf-8')):
            Il1I1III1IIIlI[17] = str(dev['gpu_renderer'])
        if dev.get(bytes([(llIllI1III1 ^ 205) - 26 & 255 for llIllI1III1 in [76, 71, 66, 180, 93, 178, 65, 64, 78, 68, 69]]).decode('utf-8')):
            Il1I1III1IIIlI[18] = str(dev['gpu_version'])
        if dev.get(bytes([(I1l11l1I1lI ^ 145) - 33 & 255 for I1l11l1I1lI in [31, 1, 20, 23, 28]]).decode('utf-8')):
            Il11I1I1lII = str(dev.get(bytes([(II1ll1lI111l ^ 213) - 5 & 255 for II1ll1lI111l in [178, 162, 179, 166, 188]]).decode('utf-8')) or '').strip()
            llII11ll1l11 = str(dev['model']).strip()
            Il1I1III1IIIlI[25] = llII11ll1l11 if not Il11I1I1lII or llII11ll1l11.lower().startswith(Il11I1I1lII.lower()) else f'{Il11I1I1lII} {llII11ll1l11}'
    l1I11lIll1I = bytes([(I1lIllI1l ^ 52) - 28 & 255 for I1lIllI1l in [105, 90, 93, 102, 100]]).decode('utf-8') in str(Il1I1III1IIIlI.get((62460 ^ 41460) + -20985, '')).upper()
    IlI11IlII1III = Il111ll11.get(bytes([(I1I1IIIl1 ^ 88) - 15 & 255 for I1I1IIIl1 in [40, 39, 39, 54, 43, 32, 217]]).decode('utf-8')) or bytes([(lIlIl1l1I1 ^ 183) - 32 & 255 for lIlIl1l1I1 in [248, 51, 54, 35, 54, 248, 54, 39, 39, 248, 41, 41, 46, 214, 212, 36, 193, 239, 198, 216, 60, 238, 216, 50, 47, 48, 54, 61, 192, 198, 199, 228, 231, 214, 234, 234, 248, 52, 56, 58, 249, 51, 35, 36, 249, 49, 37, 50, 50, 49, 62, 37, 50, 35, 63, 250, 213, 62, 200, 32, 199, 193, 37, 37, 63, 206, 218, 229, 57, 206, 57, 52, 52, 229, 238, 38, 224, 198, 234, 234]]).decode('utf-8')
    II1llIII1lI = bytes([(ll11IlIII11l ^ 227) - 7 & 255 for ll11IlIII11l in [139, 154, 151, 222, 216]]).decode('utf-8') if l1I11lIll1I else bytes([(IlIIII1Il ^ 85) - 23 & 255 for IlIIII1Il in [45, 220, 209]]).decode('utf-8')
    IlIIIIl1lII1l = bytes([(II1l111IIl ^ 25) - 4 & 255 for II1l111IIl in [44, 43, 44, 46, 32, 43, 46]]).decode('utf-8')
    I1IIllIl1I11 = bytes([(IIIl1IlIlIlI ^ 192) - 41 & 255 for IIIl1IlIlIlI in [155, 153, 154, 162, 154, 155, 154, 157, 161, 162]]).decode('utf-8')
    Il1I1III1IIIlI.update({(62651 ^ 35324) + -32068: str(datetime.now())[:-7], (39997 ^ 66328) + -106273: bytes([(l1Il1l1I1 ^ 235) - 8 & 255 for l1Il1l1I1 in [133, 145, 134, 134, 195, 133, 154, 145, 134]]).decode('utf-8'), (81502 ^ 70307) + -11512: (97958 ^ 7895) + -90224 if llIIl11l1Il in (bytes([(Il1I1lIIIl1I ^ 106) - 29 & 255 for Il1I1lIIIl1I in [36]]).decode('utf-8'), bytes([(lII1lIll111Il ^ 234) - 27 & 255 for lII1lIll111Il in [165]]).decode('utf-8')) else I1llIll11, (79506 ^ 70287) + -9238: IlIIIIl1lII1l, (83545 ^ 24845) + -75593: bytes([(I11l1lII11 ^ 211) - 41 & 255 for I11l1lII11 in [191, 89, 72, 72, 65, 93, 72, 190, 89, 78, 89, 164, 93, 78, 115, 75, 72, 71]]).decode('utf-8'), (6228 ^ 57251) + -51172: (dev or {}).get(bytes([(ll1IIII1I1Il ^ 50) - 29 & 255 for ll1IIII1I1Il in [160, 185, 180, 188, 160, 176, 78, 179, 176, 161, 180, 178, 176, 78, 180, 179]]).decode('utf-8')) or f'Google|{uuid.uuid4()}', (52252 ^ 5824) + -56008: (dev or {}).get(bytes([(II11I11IlIl11 ^ 115) - 6 & 255 for II11I11IlIl11 in [26, 1, 28, 24, 7, 9, 22, 28, 5]]).decode('utf-8')) or bytes([(I1lI111I11ll1I ^ 65) - 4 & 255 for I1lI111I11ll1I in [116, 117, 118, 115, 116, 121, 120, 115, 116, 116, 119, 115, 119, 116, 117]]).decode('utf-8'), (87903 ^ 73480) + -18498: lang_code, (30061 ^ 33127) + -62452: str(open_id), (97541 ^ 49032) + -115318: llIIl11l1Il, (90914 ^ 21151) + -78243: l1I1l11lIIl, (97567 ^ 3549) + -94373: str(access_token), (68035 ^ 49976) + -117469: (69171 ^ 61278) + -123244, (6855 ^ 99950) + -105599: bytes([(I1ll111lI ^ 205) - 35 & 255 for I1ll111lI in [171, 69, 66, 66, 85, 66, 73, 88]]).decode('utf-8'), (62857 ^ 40002) + -27010: (21220 ^ 25628) + -14071 if l1I1l11lIIl != bytes([(l1IlllII1l ^ 126) - 33 & 255 for l1IlllII1l in [20, 17, 27]]).decode('utf-8') else (32085 ^ 59732) + -37886, (30105 ^ 65514) + -35369: bytes([(I111111l11 ^ 78) - 33 & 255 for I111111l11 in [30, 203, 204, 219, 204, 30, 204, 223, 223, 30, 202, 222, 192, 1, 203, 219, 218, 1, 201, 221, 200, 200, 201, 196, 221, 200, 219, 199, 0, 195, 216, 40, 192, 44, 213, 62, 201, 193, 204, 35, 221, 202, 200, 217, 204, 36, 33, 55, 43, 213, 214, 16, 16, 30, 195, 196, 205, 30, 204, 221, 192, 25, 27]]).decode('utf-8') if l1I1l11lIIl != bytes([(I1llIIlIlI11 ^ 27) - 9 & 255 for I1llIIlIlI11 in [73, 76, 86]]).decode('utf-8') else f'{IlI11IlII1III}/lib/{II1llIII1lI}', (29583 ^ 15006) + -18629: (28208 ^ 58195) + -36194 if l1I1l11lIIl != bytes([(I1lI1l11lI ^ 131) - 33 & 255 for I1lI1l11lI in [233, 236, 230]]).decode('utf-8') else (5530 ^ 29531) + -26302, (17031 ^ 72131) + -88823: bytes([(lIlllII1lI1 ^ 94) - 25 & 255 for lIlllII1lI1 in [21, 23, 23, 16, 20, 20, 17, 37, 17, 18, 35, 17, 21, 20, 36, 18, 35, 19, 21, 35, 16, 16, 36, 19, 17, 36, 33, 33, 33, 12, 12, 15, 203, 22, 35, 36, 211, 36, 22, 36, 215, 215, 22, 34, 214, 216, 25, 35, 211, 210, 25, 33, 213, 32, 32, 33, 220, 213, 32, 211, 223, 24, 219, 208, 0, 216, 4, 205, 54, 33, 217, 36, 59, 213, 34, 32, 209, 36, 60, 57, 47, 3, 205, 206, 8, 8, 22, 37, 36, 210, 32, 25, 36, 215, 218]]).decode('utf-8') if l1I1l11lIIl != bytes([(I1111llI1lll ^ 44) - 17 & 255 for I1111llI1lll in [118, 115, 121]]).decode('utf-8') else f"{Il111ll11.get(bytes([(IlI11lI1llI11 ^ 212) - 25 & 255 for IlI11lI1llI11 in [174, 93, 80, 172, 85, 174, 88, 85]]).decode('utf-8'))}|{IlI11IlII1III}/base.apk", (69690 ^ 26524) + -96088: (76598 ^ 12829) + -71976, (32993 ^ 71047) + -103703: (97829 ^ 92296) + -5803, (4783 ^ 3398) + -8088: bytes([(IlI1llIl11l ^ 28) - 24 & 255 for IlI1llIl11l in [82, 80]]).decode('utf-8'), (44935 ^ 5282) + -47826: I1IIllIl1I11, (50174 ^ 92843) + -108799: bytes([(Il1I1I1l1ll1I ^ 168) - 12 & 255 for Il1I1I1l1ll1I in [243, 212, 217, 210, 251, 240, 249, 247, 150]]).decode('utf-8'), (7556 ^ 54655) + -51364: (21060 ^ 85860) + -64801, (61904 ^ 96307) + -100747: I1llIll11, (92592 ^ 48216) + -120204: random.randint((54582 ^ 99662) + -78136, (78528 ^ 2046) + -61166), (60071 ^ 53213) + -9501: bytes([(II1IIl11lIl1lI ^ 74) - 34 & 255 for II1IIl11lIl1lI in [201, 218, 204, 222, 219, 193, 204]]).decode('utf-8'), (93186 ^ 51646) + -107869: int(Il111ll11.get(bytes([(llllllI1ll ^ 172) - 38 & 255 for llllllI1ll in [53, 54, 57, 52, 43, 33, 39, 41, 243, 247]]).decode('utf-8'), (64762 ^ 31141) + 76964)), (32704 ^ 12421) + -20196: (81781 ^ 62626) + -117718, (55262 ^ 72573) + -117825: (86372 ^ 18547) + -71958, (57903 ^ 65274) + -7282: llIIl11l1Il, (63994 ^ 77204) + -119818: llIIl11l1Il, (75193 ^ 49545) + -123850: _OB56_102, (88632 ^ 5236) + -85477: (79773 ^ 92797) + -24031, (91880 ^ 18486) + -77426: _OB56_108})
    if l1I1l11lIIl != bytes([(l1111IlIIII ^ 50) - 9 & 255 for l1111IlIIII in [96, 101, 127]]).decode('utf-8'):
        Il1I1III1IIIlI.update({(69076 ^ 95123) + -32319: bytes([(Il1IIIll1I1III ^ 201) - 34 & 255 for Il1IIIll1I1III in [170, 89, 79, 93, 88, 66, 79, 139, 184, 188, 139, 154, 159, 139, 152, 139, 170, 187, 162, 134, 156, 159, 139, 131, 190, 187, 154, 170, 153, 157, 156, 154, 155, 155, 158, 153, 155, 155, 144, 152, 174, 154, 156, 158, 161, 179, 179, 188, 174, 174, 181, 174, 157, 130]]).decode('utf-8'), (27426 ^ 13075) + -22567: bytes([(Il1llIII111 ^ 173) - 24 & 255 for Il1llIII111 in [212, 44, 39, 33, 208, 41]]).decode('utf-8'), (98658 ^ 95794) + -63300: (19345 ^ 6203) + -19746, (13641 ^ 69467) + -80389: (4004 ^ 60463) + -57501, (74049 ^ 10988) + -68511: bytes([(Il1IlIII1l1l ^ 79) - 25 & 255 for Il1IlIII1l1l in [3, 3, 30]]).decode('utf-8'), (17317 ^ 19962) + -3664: bytes([(IIIl1lllI1 ^ 142) - 41 & 255 for IIIl1lllI1 in [228, 245, 248, 17, 238, 199, 241, 225, 247, 17, 210, 199, 249, 224, 246, 249, 199, 43, 199, 213, 215, 215, 213, 199, 43, 199, 239]]).decode('utf-8'), (53200 ^ 98578) + -85682: (22285 ^ 29383) + -5972, (20334 ^ 86692) + -73145: bytes([(lllll1Il11lII ^ 181) - 30 & 255 for lllll1Il11lII in [222, 202, 63, 50, 254, 208, 230, 229]]).decode('utf-8'), (92197 ^ 94111) + -1960: bytes([(IlIIlII11l ^ 166) - 9 & 255 for IlIIlII11l in [254, 223, 200, 209, 246, 243, 143, 232, 250, 143, 154, 145, 157, 143, 217, 156, 145, 221, 154, 231, 223, 156, 144, 159, 156, 205, 200, 219, 159, 144, 208, 205, 218, 157, 217, 155, 156, 206, 159, 145, 153, 203, 157, 159, 200, 202, 159, 155, 156, 200, 152, 156, 205, 157, 201, 157, 203, 157, 152, 203, 201, 202, 157, 153, 152, 152, 231, 153, 200, 205, 200, 231]]).decode('utf-8'), (20106 ^ 49666) + -35951: bytes([(IIII1II1IIll1 ^ 226) - 23 & 255 for IIII1II1IIll1 in [104, 154, 102, 104, 110, 103, 156, 213, 136, 134, 166, 190, 170, 168, 174, 191]]).decode('utf-8'), (81167 ^ 56412) + -123178: bytes([(III1IIl1l11llI ^ 166) - 12 & 255 for III1IIl1l11llI in [203, 211, 216, 38, 215, 222]]).decode('utf-8'), (3709 ^ 61200) + -57649: (24488 ^ 42297) + -12108, (17383 ^ 56382) + -40860: (40132 ^ 46855) + -5848, (45708 ^ 92244) + -121498: (85199 ^ 44020) + -121008, (1776 ^ 60069) + -60438: (84688 ^ 51931) + -98312, (82078 ^ 54540) + -103762: (93082 ^ 34779) + -120534, (11566 ^ 30454) + -23447: (72377 ^ 35056) + -50948, (91462 ^ 62318) + -103910: (7457 ^ 89008) + -78118, (30481 ^ 28545) + -6221: (97255 ^ 45682) + -65104, (23180 ^ 88971) + -65705: bytes([(II11III111l1 ^ 87) - 36 & 255 for II11III111l1 in [56, 194, 192, 59, 47, 0, 42, 222, 194, 196, 0, 33, 39, 33, 199, 11, 222, 221, 37, 218, 39, 0, 210, 39, 4, 2, 32, 59, 204, 199, 32, 193, 207, 56, 3, 63, 204, 37, 50, 194, 223, 216, 37, 49, 34, 201, 12, 3, 47, 222, 45, 202, 24, 218, 208, 210, 58, 204, 206, 33, 0, 46, 56, 15, 209, 13, 14, 46, 221, 0, 58, 60, 14, 203, 49, 61, 62, 205, 3, 206, 206, 24, 217, 34, 41, 58, 24, 193, 36, 42, 48, 198, 37, 48, 192, 43, 217, 57, 47, 15, 34, 208, 41, 210, 42, 220, 196, 210, 210, 46, 60, 60]]).decode('utf-8'), (5805 ^ 89139) + -84542: bytes([(l111IIl1II ^ 173) - 29 & 255 for l111IIl1II in [53, 146, 45, 63, 34, 209, 34, 211, 60, 47, 146, 250, 38, 63, 36, 36, 228, 146, 61, 63, 32, 32, 33, 34, 60, 209, 47, 60, 45, 226, 146, 250, 46, 211, 36, 61, 47, 55]]).decode('utf-8'), (45940 ^ 20947) + -57919: (82601 ^ 56705) + -52488, (69178 ^ 53271) + -122307: bytes([(II11I1II1II ^ 236) - 19 & 255 for II11I1II1II in [151, 107, 107, 111, 106, 161, 174, 174, 155, 147, 172, 153, 106, 173, 150, 150, 111, 110, 147, 152, 105, 153, 148, 152, 105, 173, 154, 110, 108, 174, 147, 144, 101, 148, 174, 184, 185, 183, 110, 107, 132, 111, 155, 152, 107, 148, 106, 174, 99, 151, 107, 107, 111, 106, 161, 174, 174, 154, 110, 105, 148, 172, 153, 106, 173, 150, 150, 111, 110, 147, 152, 105, 153, 148, 152, 105, 173, 154, 110, 108, 174, 147, 144, 101, 148, 174, 184, 185, 183, 110, 107, 132, 111, 155, 152, 107, 148, 106, 174, 99, 165, 152, 171, 169, 171, 154, 167, 148, 160, 165, 168, 149, 164, 153, 169, 154, 152, 169, 153, 153, 166, 175, 169, 164, 160, 153, 164, 152, 169, 165, 167, 164]]).decode('utf-8'), (57965 ^ 23840) + -48866: bytes([(I1IIll1l11l1l ^ 171) - 30 & 255 for I1IIll1l11l1l in [228, 231, 41, 254, 250, 229, 250, 253, 253, 250, 249, 229, 42, 250, 229, 255, 255, 229]]).decode('utf-8')})
    return Il1I1III1IIIlI

async def get_payload(access_token, open_id, platform, version, lang_code='en', region='ID', uid_hint=None, client_version_code=None):
    if 74 * 74 + 5 < 0:
        IlllI11lI1ll = b"8\x99f\x93E\xa3\xf2v#\xc5'g"
    I1I1ll11I = get_device_for_account(str(uid_hint or open_id))
    lIlllIIl1I = _build_real_login_fields(access_token, open_id, platform, version, dev=I1I1ll11I, lang_code=lang_code, region=region, client_version_code=client_version_code)
    l1I11111Il1 = dict(lIlllIIl1I)
    l1I11111Il1[99] = bytes([(IIIl11I11III1l ^ 199) - 34 & 255 for IIIl11I11III1l in [149]]).decode('utf-8')
    l1I11111Il1[103] = (23021 ^ 84729) + -70419
    l111l1lll = _pb_encode_ordered(lIlllIIl1I).hex()
    l1llI1I1II11 = _pb_encode_ordered(l1I11111Il1).hex()
    return (bytes.fromhex(encrypt_aes(l111l1lll)), bytes.fromhex(encrypt_aes(l1llI1I1II11)))

async def build_majorlogin_payload(open_id, access_token, platform, client_version, dev, region='BD', client_version_code=None):
    if 56 * 56 + 44 < 0:
        lIllIIllI1I1 = b'\xdd\x873\xef\xa8,\xe4d\x99\xadv\xc0\xd7\xec'
    try:
        IlIIlIllIIIIlI = _build_real_login_fields(access_token, open_id, platform, client_version, dev=dev, region=region, client_version_code=client_version_code)
        return encrypt_api_bytes(_pb_encode_ordered(IlIIlIllIIIIlI))
    except Exception as e:
        print_error(f'build_majorlogin_payload: {e}')
        return None

async def gl_major_login(payload, login_url, release_version):
    if 64 * 64 + 55 < 0:
        IIIIl1l1llIII = b'\x0f\x99\x06\xb4\xcb\x13\xc7i\xe7\xaa\xc5'
    l1ll1lIII1 = f"{login_url.rstrip(bytes([(lI1Il1ll1Il ^ 238) - 38 & 255 for lI1Il1ll1Il in [187]]).decode('utf-8'))}/MajorLogin"
    from urllib.parse import urlparse as _urlp
    lI1l111ll1 = _urlp(l1ll1lIII1).hostname or bytes([(l1III111l1Il ^ 33) - 21 & 255 for l1III111l1Il in [160, 165, 93, 95, 162, 86, 164, 98, 164, 164, 163, 87, 95, 162, 91, 89, 165, 165, 162, 93, 92, 94, 98, 89, 165, 163]]).decode('utf-8')
    try:
        import aiohttp, ssl
        lI1I111lII11 = ssl.create_default_context()
        lI1I111lII11.check_hostname = False
        lI1I111lII11.verify_mode = ssl.CERT_NONE
        l11l111lI = aiohttp.TCPConnector(family=socket.AF_INET, ssl=lI1I111lII11)
        async with aiohttp.ClientSession(connector=l11l111lI, timeout=aiohttp.ClientTimeout(total=(74171 ^ 82427) + -24625)) as lII1ll1II11:
            lI1llIII1 = b''
            l1l1IllII1l = False
            for l11I1l1llII in _http_rel_candidates(release_version, lI1l111ll1):
                IIl1l1I1I1l = {bytes([(l1l1IIIll ^ 20) - 14 & 255 for l1l1IIIll in [66, 105, 149, 150]]).decode('utf-8'): lI1l111ll1, bytes([(IIlI1111Il ^ 239) - 38 & 255 for IIlI1111Il in [136, 102, 102, 100, 121, 117]]).decode('utf-8'): bytes([(I1Ill1l11l1II ^ 67) - 26 & 255 for I1Ill1l11l1II in [7, 10, 7]]).decode('utf-8'), bytes([(lIIl1II1llIl ^ 158) - 24 & 255 for lIIl1II1llIl in [199, 229, 229, 227, 22, 18, 219, 195, 24, 229, 25, 226, 31, 24, 225]]).decode('utf-8'): bytes([(I11l11I11 ^ 34) - 35 & 255 for I11l11I11 in [165, 170, 171, 173, 166, 181, 170, 109, 97, 168, 191, 174, 177]]).decode('utf-8'), bytes([(lll111ll111 ^ 192) - 3 & 255 for lll111ll111 in [134, 178, 177, 183, 168, 177, 183, 240, 151, 188, 179, 168]]).decode('utf-8'): bytes([(l1II1I1I1l1 ^ 87) - 21 & 255 for l1II1I1I1l1 in [33, 210, 210, 214, 41, 47, 33, 222, 41, 211, 212, 19, 218, 21, 219, 219, 219, 21, 44, 211, 208, 213, 21, 221, 208, 214, 45, 212, 47, 211, 46, 45, 46]]).decode('utf-8'), bytes([(I1lIII11IlIll ^ 66) - 6 & 255 for I1lIII11IlIll in [26, 41, 48, 41, 37, 59, 41, 30, 41, 58, 59, 45, 55, 54]]).decode('utf-8'): l11I1l1llII, bytes([(I1ll11l1l ^ 65) - 34 & 255 for I1ll11l1l in [54, 212, 198, 213, 14, 34, 200, 198, 209, 215]]).decode('utf-8'): bytes([(lIllIIIIlIll ^ 160) - 36 & 255 for lIllIIIIlIll in [217, 50, 45, 56, 61, 212, 48, 37, 61, 41, 54, 243, 246, 244, 245, 252, 242, 248, 242, 245, 246, 42, 245, 228, 236, 217, 50, 45, 56, 61, 219, 41, 38, 214, 41, 53, 57, 41, 55, 56, 243, 245, 242, 244, 240, 228, 48, 45, 38, 39, 57, 54, 48, 243, 252, 242, 249, 242, 244, 241, 200, 201, 218, 237]]).decode('utf-8'), bytes([(l1ll1Il1l ^ 68) - 25 & 255 for l1ll1Il1l in [53, 2, 36, 30]]).decode('utf-8'): bytes([(IlIIllll1I ^ 63) - 19 & 255 for IlIIllll1I in [182, 123, 12, 123]]).decode('utf-8'), bytes([(IlII1II1I ^ 156) - 34 & 255 for IlII1II1I in [230, 211, 245, 255, 211, 233, 228]]).decode('utf-8'): str(int(time.time())), bytes([(lIll1I11l1I ^ 86) - 31 & 255 for lIll1I11l1I in [33, 26, 34, 219, 222, 197, 206, 26, 35, 210, 199, 196, 222, 216, 219]]).decode('utf-8'): bytes([(ll1IIIIl1 ^ 207) - 9 & 255 for ll1IIIIl1 in [244, 246, 245, 142, 248, 242, 248, 245, 244, 160, 245]]).decode('utf-8')}
                async with lII1ll1II11.post(l1ll1lIII1, headers=IIl1l1I1I1l, data=payload) as lllIIIIIII:
                    lI1llIII1 = await lllIIIIIII.read()
                    print_info(f'MAJOR-LOGIN status={lllIIIIIII.status} rel={l11I1l1llII} len={len(lI1llIII1)}')
                    if _check_majorlogin_ban(None, lI1llIII1):
                        return bytes([(ll11II1IlIIIl1 ^ 198) - 3 & 255 for ll11II1IlIIIl1 in [131, 130, 151, 151, 142, 129]]).decode('utf-8')
                    if lllIIIIIII.status in ((76253 ^ 94069) + -17687, (43054 ^ 21877) + -64359):
                        continue
                    if lllIIIIIII.status != (43724 ^ 22993) + -62037 or len(lI1llIII1) < (58955 ^ 65316) + -6471:
                        return None
                    _HTTP_REL_OVERRIDE[lI1l111ll1] = l11I1l1llII
                    l1l1IllII1l = True
                    break
            if not l1l1IllII1l:
                return None
            l1IIIII1lI1l1 = None
            IIll1lI1IIl = -((22563 ^ 81288) + -91562)
            IlIlIll1l = (13079 ^ 30070) + -18017
            for I1lllIll1I1 in [(29505 ^ 78176) + -82465, (25634 ^ 44953) + -52091, (27971 ^ 35860) + -57639, (9014 ^ 10169) + -1135, (49160 ^ 83374) + -99670, (89257 ^ 4876) + -85909, (72179 ^ 60337) + -127426, (9826 ^ 27132) + -20374, (47148 ^ 8248) + -38836, (99633 ^ 77317) + -43768, (75269 ^ 66377) + -9492, (42338 ^ 47748) + -8126, (50605 ^ 84860) + -102073, (68426 ^ 66179) + -2485, (16674 ^ 60924) + -44242, (93413 ^ 78469) + -24156]:
                if I1lllIll1I1 >= len(lI1llIII1):
                    continue
                ll1lIl11lIlI1 = lI1llIII1[I1lllIll1I1:]
                llI1lI1lII = None
                try:
                    llI1lI1lII = decode_protobuf_dict(ll1lIl11lIlI1)
                except Exception:
                    llI1lI1lII = None
                if not llI1lI1lII:
                    try:
                        lI1lIl1llI1I1l = decode_protobuf_2(ll1lIl11lIlI1)
                        if lI1lIl1llI1I1l:
                            llI1lI1lII = {str(k): {bytes([(IlIlI1IIIl11 ^ 126) - 12 & 255 for IlIlI1IIIl11 in [14, 19, 254, 19]]).decode('utf-8'): v} for k, v in lI1lIl1llI1I1l.items()}
                    except Exception:
                        llI1lI1lII = None
                if not llI1lI1lII:
                    continue
                lll1Ill1III = set(llI1lI1lII.keys())
                llIIlllIIlIl1l = bytes([(I1ll1IlI1I1IlI ^ 75) - 35 & 255 for I1ll1IlI1I1IlI in [16]]).decode('utf-8') in lll1Ill1III or (58283 ^ 51617) + -10754 in lll1Ill1III
                llll1lIIl1ll = bytes([(II11l1lIl111 ^ 143) - 37 & 255 for II11l1lIl111 in [217, 218]]).decode('utf-8') in lll1Ill1III or (92528 ^ 54671) + -113909 in lll1Ill1III
                Il1lIll1l11l11 = len(llI1lI1lII) + ((66992 ^ 74030) + -9274 if llIIlllIIlIl1l else (40111 ^ 12452) + -44043) + ((14350 ^ 62818) + -52538 if llll1lIIl1ll else (64934 ^ 97557) + -98483)
                if Il1lIll1l11l11 > IIll1lI1IIl:
                    l1IIIII1lI1l1 = llI1lI1lII
                    IIll1lI1IIl = Il1lIll1l11l11
                    IlIlIll1l = I1lllIll1I1
                if llIIlllIIlIl1l and llll1lIIl1ll:
                    break
            if not l1IIIII1lI1l1 or (bytes([(llI11l11lll1lI ^ 55) - 26 & 255 for llI11l11lll1lI in [101]]).decode('utf-8') not in l1IIIII1lI1l1 and (86261 ^ 66219) + -21078 not in l1IIIII1lI1l1):
                version_config_invalidate()
                return None
            l1IIIII1lI1l1['__RAW_HEX__'] = lI1llIII1.hex()
            l1IIIII1lI1l1['__OFFSET__'] = IlIlIll1l
            return l1IIIII1lI1l1
    except Exception as e:
        print_error(f'MAJOR-LOGIN {e}')
        return None

async def gl_get_login_data(payload, jwt_token, server_url, release_version):
    l11lII1lIl = f"{server_url.rstrip(bytes([(lllI11II1lIllI ^ 32) - 39 & 255 for lllI11II1lIllI in [118]]).decode('utf-8'))}/GetLoginData"
    llll11l1I1I = server_url.replace(bytes([(Il111llll ^ 187) - 4 & 255 for Il111llll in [215, 195, 195, 207, 204, 133, 136, 136]]).decode('utf-8'), '').replace(bytes([(lII11lI11 ^ 166) - 10 & 255 for lII11lI11 in [212, 216, 216, 220, 226, 159, 159]]).decode('utf-8'), '').split(bytes([(lll1l11lI11ll ^ 59) - 29 & 255 for lll1l11lI11ll in [119]]).decode('utf-8'))[0] or bytes([(llII1IIIlIlI1 ^ 171) - 29 & 255 for llII1IIIlIlI1 in [43, 34, 45, 41, 32, 58, 212, 38, 224, 38, 38, 33, 213, 45, 32, 41, 43, 39, 39, 32, 47, 46, 44, 224, 43, 39, 33]]).decode('utf-8')
    try:
        import aiohttp, ssl
        l1111Il1Il = ssl.create_default_context()
        l1111Il1Il.check_hostname = False
        l1111Il1Il.verify_mode = ssl.CERT_NONE
        IllIIl1l1 = aiohttp.TCPConnector(family=socket.AF_INET, ssl=l1111Il1Il)
        async with aiohttp.ClientSession(connector=IllIIl1l1, timeout=aiohttp.ClientTimeout(total=(11214 ^ 4561) + -14869)) as l1lI1IllIl1I1:
            for I1IllIl11Ill1 in _http_rel_candidates(release_version, llll11l1I1I):
                l11IIlIIlI = {bytes([(ll1IIIllIl ^ 204) - 7 & 255 for ll1IIIllIl in [131, 186, 182, 183]]).decode('utf-8'): llll11l1I1I, bytes([(l11llI11l ^ 35) - 15 & 255 for l11llI11l in [115, 81, 81, 87, 92, 160]]).decode('utf-8'): bytes([(lII1I111ll1 ^ 62) - 19 & 255 for lII1I111ll1 in [3, 124, 3]]).decode('utf-8'), bytes([(Il111IIIlI ^ 33) - 21 & 255 for Il111IIIlI in [119, 89, 89, 91, 164, 168, 99, 123, 162, 89, 165, 88, 95, 162, 93]]).decode('utf-8'): bytes([(IllI1Illll1I ^ 198) - 18 & 255 for IllI1Illll1I in [176, 177, 190, 184, 181, 64, 177, 248, 244, 191, 74, 189, 68]]).decode('utf-8'), bytes([(lllll1Il1I ^ 162) - 4 & 255 for lllll1Il1I in [231, 219, 218, 206, 209, 212, 207, 220, 199, 218, 207, 209, 208]]).decode('utf-8'): f'Bearer {jwt_token}', bytes([(I1IlllllIIl1Il ^ 51) - 19 & 255 for I1IlllllIIl1Il in [101, 177, 178, 180, 75, 178, 180, 115, 84, 191, 176, 75]]).decode('utf-8'): bytes([(I1lllIllIIlI1 ^ 166) - 24 & 255 for I1lllIllIIlI1 in [223, 46, 46, 34, 39, 221, 223, 42, 39, 33, 32, 225, 54, 227, 41, 41, 41, 227, 216, 33, 44, 35, 227, 43, 44, 34, 219, 32, 221, 33, 218, 219, 218]]).decode('utf-8'), bytes([(l11III1ll ^ 27) - 15 & 255 for l11III1ll in [122, 111, 96, 111, 107, 153, 111, 126, 111, 154, 153, 99, 101, 102]]).decode('utf-8'): I1IllIl11Ill1, bytes([(I11Illl1I ^ 194) - 17 & 255 for I11Illl1I in [164, 70, 180, 65, 252, 144, 186, 180, 189, 71]]).decode('utf-8'): bytes([(l1lIIlII11l1l1 ^ 223) - 11 & 255 for l1lIIlII11l1l1 in [191, 166, 171, 160, 91, 132, 168, 179, 91, 175, 162, 229, 226, 228, 227, 156, 230, 224, 230, 227, 226, 174, 227, 244, 236, 191, 166, 171, 160, 91, 189, 175, 178, 130, 175, 163, 95, 175, 161, 160, 229, 227, 230, 228, 232, 244, 168, 171, 178, 177, 95, 162, 168, 229, 156, 230, 159, 230, 228, 231, 144, 143, 190, 235]]).decode('utf-8'), bytes([(Il11llI111 ^ 222) - 16 & 255 for Il11llI111 in [182, 227, 137, 143]]).decode('utf-8'): bytes([(I1I1Illl1Il ^ 74) - 41 & 255 for I1I1Illl1Il in [213, 16, 3, 16]]).decode('utf-8'), bytes([(I1ll1llIl1II ^ 68) - 6 & 255 for I1ll1llIl1II in [26, 119, 9, 3, 119, 29, 24]]).decode('utf-8'): str(int(time.time())), bytes([(l1l1lII1l11l1I ^ 196) - 34 & 255 for l1l1lII1l11l1I in [190, 139, 179, 84, 79, 82, 95, 139, 188, 67, 80, 81, 79, 85, 84]]).decode('utf-8'): bytes([(I1l1I1I1Il ^ 89) - 9 & 255 for I1l1I1I1Il in [98, 96, 99, 24, 110, 100, 110, 99, 98, 54, 99]]).decode('utf-8')}
                async with l1lI1IllIl1I1.post(l11lII1lIl, headers=l11IIlIIlI, data=payload) as l1III1llI:
                    if l1III1llI.status in ((64525 ^ 47608) + -17508, (57489 ^ 15582) + -55899):
                        continue
                    if l1III1llI.status != (71914 ^ 44389) + -111815:
                        return None
                    _HTTP_REL_OVERRIDE[llll11l1I1I] = I1IllIl11Ill1
                    I11I1l1IllI = await l1III1llI.read()
                    for Il11II1IIl11lI in [(14373 ^ 41335) + -39250, (35779 ^ 77788) + -107487, (10566 ^ 77531) + -67437, (58274 ^ 53584) + -13010, (10091 ^ 63842) + -56761, (89843 ^ 8931) + -97280, (48998 ^ 44557) + -4331, (21950 ^ 84192) + -73046, (68354 ^ 35290) + -98936]:
                        if Il11II1IIl11lI >= len(I11I1l1IllI):
                            continue
                        try:
                            from protobuf_decoder.protobuf_decoder import Parser
                            llII1l1lI1l1 = {str(f.id): f for f in Parser().parse(I11I1l1IllI[Il11II1IIl11lI:])}
                            if llII1l1lI1l1 and len(llII1l1lI1l1) >= (19137 ^ 20120) + -1110:
                                return llII1l1lI1l1
                        except Exception:
                            pass
                    return None
        return None
    except Exception:
        return None

def _check_majorlogin_ban(proto, raw_bytes: bytes=b'') -> bool:
    ll11Il1lIlI = {(73893 ^ 29762) + -87269, (49660 ^ 46140) + -30141, (99330 ^ 58005) + -91791, (23216 ^ 38797) + -52532, (58968 ^ 73972) + -116386, (45628 ^ 89504) + -126862, (11032 ^ 91969) + -85066}
    lllI11III = getattr(proto, bytes([(llIIl1l1I ^ 142) - 3 & 255 for llIIl1l1I in [248, 249, 234, 249, 246, 248]]).decode('utf-8'), None) or getattr(proto, bytes([(IIlII11l1II1I ^ 223) - 11 & 255 for IIlII11l1II1I in [175, 162, 162, 165, 162, 181, 177, 165, 176, 175]]).decode('utf-8'), None)
    if lllI11III in ll11Il1lIlI:
        return True
    l1111llllII1Il = (bytes([(llIl1IIII ^ 235) - 31 & 255 for llIl1IIII in [100, 122, 101, 120, 111, 105, 120, 99, 101, 102, 212, 106, 115, 100, 107, 121, 121]]).decode('utf-8'), bytes([(I1l1llIl11I ^ 175) - 38 & 255 for I1l1llIl11I in [39, 40, 59]]).decode('utf-8'), bytes([(lII1lIIl111I1 ^ 126) - 17 & 255 for lII1lIIl111I1 in [250, 248, 250, 255, 8, 1, 11]]).decode('utf-8'), bytes([(IIIl11IIll1I ^ 185) - 11 & 255 for IIIl11IIll1I in [200, 196, 195, 60, 201, 192]]).decode('utf-8'), bytes([(l1ll1l1II ^ 98) - 14 & 255 for l1ll1l1II in [224, 17, 226, 25, 21, 30, 13, 224]]).decode('utf-8'), bytes([(l11I1lIIIIIII ^ 36) - 34 & 255 for l11I1lIIIIIII in [160, 170, 181, 161, 169]]).decode('utf-8'), bytes([(I1lIllI1IIl1 ^ 213) - 26 & 255 for I1lIllI1IIl1 in [171, 86, 88, 174, 169, 83, 170, 171]]).decode('utf-8'), bytes([(IIlll111I ^ 30) - 13 & 255 for IIlll111I in [97, 108, 158, 159, 97, 104, 110, 159, 108, 111]]).decode('utf-8'), bytes([(l1I111I1IIl ^ 179) - 39 & 255 for l1I111I1IIl in [59, 58, 38, 37, 42, 39, 59, 32, 244, 56, 59, 40, 59]]).decode('utf-8'), bytes([(I1IIlllIl ^ 218) - 6 & 255 for I1IIlllIl in [189, 178, 174, 175, 162, 169, 189, 168, 191, 183, 189, 169, 177, 191, 179, 168, 181, 177, 174, 160]]).decode('utf-8'))
    I111IlIIllIIlI = str(getattr(proto, bytes([(l1lIIIl1II1ll ^ 185) - 35 & 255 for l1lIIIl1II1ll in [49, 44, 44, 43, 44, 59, 41, 47, 51]]).decode('utf-8'), '') or getattr(proto, bytes([(IIllIIIlIllI1 ^ 22) - 9 & 255 for IIllIIIlIllI1 in [96, 106, 102]]).decode('utf-8'), '') or '').lower()
    if any((w in I111IlIIllIIlI for w in l1111llllII1Il)):
        return True
    if raw_bytes:
        IIIl111lIIl1 = raw_bytes.decode(bytes([(lI11IIlIl ^ 79) - 38 & 255 for lI11IIlIl in [221, 200, 213, 192, 219, 24]]).decode('utf-8'), errors=bytes([(lIlI11l1Ill1I ^ 203) - 27 & 255 for lIlI11l1Ill1I in [79, 73, 66, 65, 70, 75]]).decode('utf-8')).lower()
        if any((w in IIIl111lIIl1 for w in (bytes([(l1I1IIIIl1 ^ 93) - 10 & 255 for l1I1IIIIl1 in [39, 33, 36, 35, 50, 48, 35, 46, 36, 37, 119, 49, 222, 39, 54, 32, 32]]).decode('utf-8'), bytes([(IlIlI11l1I1l ^ 52) - 29 & 255 for IlIlI11l1I1l in [164, 166, 164, 185, 182, 191, 181, 182, 181]]).decode('utf-8'), bytes([(I1llII1I1 ^ 22) - 12 & 255 for I1llII1I1 in [123, 121, 121, 109, 151, 108, 150, 58, 120, 123, 108, 108, 103, 102]]).decode('utf-8'), bytes([(IIllIllI1l1I ^ 223) - 37 & 255 for IIllIllI1l1I in [84, 72, 75, 64, 85, 76]]).decode('utf-8'), bytes([(I1III11IIII ^ 206) - 16 & 255 for I1III11IIII in [191, 188, 176, 177, 76, 179, 191, 178, 254, 186, 191, 74, 191]]).decode('utf-8'), bytes([(ll1ll1l1IIll ^ 104) - 23 & 255 for ll1ll1l1IIll in [16, 17, 237, 238, 225, 236, 16, 235, 30, 22, 16, 236, 20, 30, 18, 235, 232, 20, 237, 227]]).decode('utf-8')))):
            return True
    return False

async def send_majorlogin(data, release_version, server_url):
    try:
        Ill1IIllI = f'{server_url}MajorLogin' if server_url.endswith(bytes([(lllIIlIllll1l1 ^ 97) - 15 & 255 for lllIIlIllll1l1 in [95]]).decode('utf-8')) else f'{server_url}/MajorLogin'
        from urllib.parse import urlparse as _urlp
        l11I1IIlIIIlI1 = _urlp(Ill1IIllI).hostname or bytes([(llIllll11 ^ 24) - 12 & 255 for llIllll11 in [96, 99, 107, 109, 98, 118, 100, 34, 100, 100, 97, 117, 109, 98, 105, 119, 99, 99, 98, 107, 108, 110, 34, 119, 99, 97]]).decode('utf-8')
        I1I1lllll11Il = None
        for l1l11l1llll in _http_rel_candidates(release_version, l11I1IIlIIIlI1):
            l1IIIl111 = headers.copy()
            l1IIIl111['ReleaseVersion'] = l1l11l1llll
            l1IIIl111['X-GA-SV'] = str(int(time.time()))
            l1IIIl111['Host'] = l11I1IIlIIIlI1
            I1I1lllll11Il = await client.post(Ill1IIllI, headers=l1IIIl111, data=data)
            if I1I1lllll11Il.status_code == (41339 ^ 53485) + -28878:
                _HTTP_REL_OVERRIDE[l11I1IIlIIIlI1] = l1l11l1llll
                break
            if I1I1lllll11Il.status_code not in ((76428 ^ 21759) + -97506, (78361 ^ 43716) + -104169) and bytes([(IIIIIlIl1 ^ 201) - 26 & 255 for IIIIIlIl1 in [163, 165, 160, 167, 160, 148, 160, 175, 176, 161, 160, 167, 176, 146, 185, 146, 170, 175, 146, 149, 175, 150]]).decode('utf-8') not in (I1I1lllll11Il.text or ''):
                break
        if I1I1lllll11Il is None or I1I1lllll11Il.status_code != (1305 ^ 78277) + -78868:
            print_error(f"[MAJORLOGIN] HTTP {getattr(I1I1lllll11Il, bytes([(lIll1lIl11 ^ 225) - 24 & 255 for lIll1lIl11 in [106, 109, 152, 109, 108, 106, 150, 154, 102, 157, 156]]).decode('utf-8'), bytes([(Il1ll1I1II ^ 163) - 11 & 255 for Il1ll1I1II in [233]]).decode('utf-8'))}")
            return None
        IlllI1I1l111ll = I1I1lllll11Il.content
        if _check_majorlogin_ban(None, IlllI1I1l111ll):
            return bytes([(lIIll11ll11I ^ 162) - 16 & 255 for lIIll11ll11I in [240, 243, 252, 252, 247, 246]]).decode('utf-8')
        if len(IlllI1I1l111ll) < (82836 ^ 33342) + -115074:
            return None
        for I11l1IllII in [(33937 ^ 79259) + -110858, (80664 ^ 74300) + -6372] + list(range((29619 ^ 36811) + -64504)):
            try:
                l11IIII1II = thunderFF_pb2.MajorLoginRes()
                l11IIII1II.ParseFromString(IlllI1I1l111ll[I11l1IllII:])
                if _check_majorlogin_ban(l11IIII1II, IlllI1I1l111ll):
                    return bytes([(IlIl11lI1I1 ^ 165) - 18 & 255 for IlIl11lI1I1 in [241, 246, 197, 197, 242, 243]]).decode('utf-8')
                if l11IIII1II.region and l11IIII1II.token:
                    return l11IIII1II
            except Exception:
                continue
        version_config_invalidate()
        return None
    except Exception as e:
        print_error(f'[MAJORLOGIN] {e}')
        if bytes([(IllIl111111II1 ^ 141) - 18 & 255 for IllIl111111II1 in [219, 250, 248, 12, 251, 250, 218, 9, 9, 12, 9]]).decode('utf-8') in repr(e):
            version_config_invalidate()
        return None

async def send_getlogin(data, base_url, token, release_version):
    try:
        IIllI1IlIIl11 = f"{base_url.rstrip(bytes([(lI1IlIlllIlII ^ 142) - 37 & 255 for lI1IlIlllIlII in [218]]).decode('utf-8'))}/GetLoginData"
        try:
            from urllib.parse import urlparse as _urlp
            IIll111lII = _urlp(base_url).hostname or bytes([(llllII111l1111 ^ 71) - 3 & 255 for llllII111l1111 in [33, 40, 43, 47, 54, 48, 34, 52, 118, 52, 52, 55, 35, 43, 54, 47, 33, 53, 53, 54, 45, 44, 42, 118, 33, 53, 55]]).decode('utf-8')
        except Exception:
            IIll111lII = bytes([(Illl11l1l1 ^ 68) - 38 & 255 for Illl11l1l1 in [205, 214, 203, 207, 208, 222, 204, 210, 16, 210, 210, 215, 195, 203, 208, 207, 205, 209, 209, 208, 201, 202, 212, 16, 205, 209, 215]]).decode('utf-8')
        IlIl1lII11 = None
        for IIl11lIII1l1 in _http_rel_candidates(release_version, IIll111lII):
            lI11Il1IlI = headers.copy()
            lI11Il1IlI['ReleaseVersion'] = IIl11lIII1l1
            lI11Il1IlI['X-GA-SV'] = str(int(time.time()))
            lI11Il1IlI['Authorization'] = f'Bearer {token}'
            lI11Il1IlI['Host'] = IIll111lII
            IlIl1lII11 = await client.post(IIllI1IlIIl11, headers=lI11Il1IlI, data=data)
            if IlIl1lII11.status_code == (79835 ^ 73392) + -10403:
                _HTTP_REL_OVERRIDE[IIll111lII] = IIl11lIII1l1
                break
            if IlIl1lII11.status_code not in ((82481 ^ 96703) + -14845, (65141 ^ 2279) + -62622) and bytes([(lI11I1Il1lIll1 ^ 222) - 25 & 255 for lI11I1Il1lIll1 in [183, 181, 182, 179, 182, 130, 182, 187, 166, 185, 182, 179, 166, 132, 177, 132, 188, 187, 132, 133, 187, 128]]).decode('utf-8') not in (IlIl1lII11.text or ''):
                break
        if IlIl1lII11 is None or IlIl1lII11.status_code != (43301 ^ 79329) + -105468:
            return None
        lII11II1l1Il = IlIl1lII11.content
        IIIlllI1l11llI = thunderFF_pb2.GetLoginDataRes()
        lIIIlI1lll11l = False
        try:
            IIIlllI1l11llI.ParseFromString(lII11II1l1Il)
            if IIIlllI1l11llI.functional_addrs or IIIlllI1l11llI.informational_addrs:
                lIIIlI1lll11l = True
        except Exception:
            pass
        if not lIIIlI1lll11l:
            for IlII11lll1II in range(min((56988 ^ 24900) + -48984, len(lII11II1l1Il))):
                try:
                    ll1lII11lll1I = thunderFF_pb2.GetLoginDataRes()
                    ll1lII11lll1I.ParseFromString(lII11II1l1Il[IlII11lll1II:])
                    if ll1lII11lll1I.functional_addrs or ll1lII11lll1I.informational_addrs:
                        IIIlllI1l11llI = ll1lII11lll1I
                        break
                except Exception:
                    continue
        lIIl1l1llII1I = {}
        try:
            l1l1llIl1I1l = _decode_proto_manual(lII11II1l1Il)
            if l1l1llIl1I1l:
                lIIl1l1llII1I = {str(k): {bytes([(l1llII1ll1l ^ 27) - 21 & 255 for l1llII1ll1l in [98, 109, 146, 109]]).decode('utf-8'): v} for k, v in l1l1llIl1I1l.items()}
            else:
                l1I11Ill1I = Parser().parse(lII11II1l1Il.hex())
                lIIl1l1llII1I = await parse_results(l1I11Ill1I)
        except Exception:
            pass
        return (IIIlllI1l11llI, lIIl1l1llII1I)
    except Exception:
        return None

async def send_ping(account_id, token, release_version, ping_url=None):
    if 22 * 22 + 62 < 0:
        l1IllIIIII = b'\xb0\x16\xce\xaf;\xa3\xd4>\xe2\xd2\xb9\xd5\x9d\xa4\x86'
    try:
        try:
            lll1l1I1Ill = int(account_id)
        except Exception:
            lll1l1I1Ill = (48857 ^ 72087) + -108366
        lI1IlI1ll1ll1 = int(time.time() * ((61745 ^ 66355) + -126490))
        I11llIIIll1 = struct.pack(bytes([(IIll111l1lI1ll ^ 233) - 8 & 255 for IIll111l1lI1ll in [173, 176]]).decode('utf-8'), lll1l1I1Ill & 18446744073709551615) + struct.pack(bytes([(l111I1IlllI1 ^ 32) - 17 & 255 for l111I1IlllI1 in [109, 66]]).decode('utf-8'), lI1IlI1ll1ll1 & 18446744073709551615)
        I111I11ll = secrets.token_urlsafe((6444 ^ 47512) + -41122)[:22]
        lIIII1lIIl = str(ping_url or PING_URL)
        ll1ll1llIIIIlI = lIIII1lIIl.replace(bytes([(l1ll111Ill ^ 114) - 28 & 255 for l1ll111Ill in [246, 226, 226, 254, 253, 36, 57, 57]]).decode('utf-8'), '').replace(bytes([(lIllll11II11Il ^ 113) - 14 & 255 for lIllll11II11Il in [7, 243, 243, 15, 57, 76, 76]]).decode('utf-8'), '').split(bytes([(l1lIIIIIl1 ^ 157) - 6 & 255 for l1lIIIIIl1 in [168]]).decode('utf-8'))[0]
        for I1I11I1lllII in _http_rel_candidates(release_version, ll1ll1llIIIIlI):
            Il1lllI1Il1I = {bytes([(l1llIIlII ^ 126) - 28 & 255 for l1llIIlII in [3, 1, 1, 255, 242, 238]]).decode('utf-8'): bytes([(I1IIllll11 ^ 185) - 4 & 255 for I1IIllll11 in [151, 138, 151]]).decode('utf-8'), bytes([(ll1lllIIl1II ^ 175) - 20 & 255 for ll1lllIIl1II in [218, 216, 216, 214, 43, 39, 238, 214, 45, 216, 44, 215, 210, 45, 212]]).decode('utf-8'): bytes([(lI1IIIIll1111l ^ 167) - 28 & 255 for lI1IIIIll1111l in [39, 38, 37, 47, 218, 55, 38, 239, 155, 36, 49, 34, 43]]).decode('utf-8'), bytes([(Il1ll11ll1l11 ^ 32) - 38 & 255 for Il1ll11ll1l11 in [167, 187, 186, 174, 181, 184, 175, 128, 167, 186, 175, 181, 180]]).decode('utf-8'): f'Bearer {token}', bytes([(llIlll1I1ll ^ 144) - 38 & 255 for llIlll1I1ll in [25, 5, 4, 10, 27, 4, 10, 195, 10, 15, 6, 27]]).decode('utf-8'): bytes([(l1IIl11I111I ^ 84) - 35 & 255 for l1IIl11I111I in [208, 199, 199, 219, 216, 210, 208, 195, 216, 198, 197, 6, 207, 4, 206, 206, 206, 4, 221, 198, 193, 196, 4, 204, 193, 219, 220, 197, 210, 198, 211, 220, 211]]).decode('utf-8'), bytes([(I1lll11I1III1I ^ 146) - 30 & 255 for I1lll11I1III1I in [2, 17, 24, 17, 237, 3, 17, 6, 17, 2, 3, 21, 31, 30]]).decode('utf-8'): I1I11I1lllII, bytes([(llI1l1I11 ^ 114) - 37 & 255 for llI1l1I11 in [232, 234, 248, 229, 32, 244, 254, 248, 225, 235]]).decode('utf-8'): bytes([(lI1I1lII11l1lI ^ 38) - 22 & 255 for lI1I1lII11l1lI in [77, 162, 89, 172, 169, 64, 164, 81, 169, 93, 174, 99, 110, 96, 97, 104, 98, 108, 98, 97, 110, 90, 97, 16, 24, 77, 162, 89, 172, 169, 75, 93, 94, 78, 93, 161, 173, 93, 175, 172, 99, 97, 98, 96, 100, 16, 164, 89, 94, 95, 173, 174, 164, 99, 104, 98, 109, 98, 96, 101, 124, 125, 74, 25]]).decode('utf-8'), bytes([(ll11IlIIlI1llI ^ 194) - 23 & 255 for ll11IlIIlI1llI in [77, 134, 188, 186]]).decode('utf-8'): bytes([(IIlI1l1II1II1 ^ 215) - 20 & 255 for IIlI1l1II1II1 in [93, 146, 227, 146]]).decode('utf-8'), bytes([(IlIlIII1I ^ 54) - 35 & 255 for IlIlIII1I in [173, 102, 174, 167, 186, 161, 170, 102, 175, 190, 163, 160, 186, 164, 167]]).decode('utf-8'): bytes([(I1lIllIl1 ^ 115) - 38 & 255 for I1lIllIl1 in [43, 37, 36, 45, 39, 41, 39, 36, 43, 255, 36]]).decode('utf-8')}
            lIl1lI1IlI1I1l = await client.post(lIIII1lIIl, headers=Il1lllI1Il1I, content=I11llIIIll1, timeout=PING_TIMEOUT)
            if lIl1lI1IlI1I1l.status_code == (7749 ^ 45466) + -44823:
                _HTTP_REL_OVERRIDE[ll1ll1llIIIIlI] = I1I11I1lllII
                return True
            if lIl1lI1IlI1I1l.status_code not in ((40119 ^ 81440) + -106758, (45623 ^ 15046) + -34557):
                return False
        return False
    except Exception:
        return False

async def ping_worker(account_id, token, release_version, region='ID', ping_url=None):
    if not ENABLE_HTTP_PING:
        return
    l1lII11ll = str(ping_url or PING_URL)
    IIIlIl1I1111II = str(account_id)
    lll1I1Il1l = (9481 ^ 67266) + -74699
    ll1Il1l1llI = (36584 ^ 32821) + -3805
    try:
        await asyncio.sleep(5.0 + random.uniform((68584 ^ 97438) + -30582, 2.0))
        while True:
            ll111lllI1I = await send_ping(IIIlIl1I1111II, token, release_version, l1lII11ll)
            if ll111lllI1I:
                lll1I1Il1l += (69533 ^ 54579) + -121517
                ll1Il1l1llI = (73225 ^ 58099) + -130298
                if DEBUG_TEAM_PACKETS and lll1I1Il1l % ((77536 ^ 9331) + -68233) == (35923 ^ 36069) + -182:
                    print_info(f'[PING] {IIIlIl1I1111II} OK total={lll1I1Il1l}')
            else:
                ll1Il1l1llI += (6334 ^ 65317) + -59290
                if DEBUG_TEAM_PACKETS and ll1Il1l1llI <= (43696 ^ 74605) + -100826:
                    print_warning(f'[PING] {IIIlIl1I1111II} fail #{ll1Il1l1llI}')
            await asyncio.sleep(max(5.0, PING_INTERVAL + random.uniform(-3.0, 3.0)))
    except asyncio.CancelledError:
        pass
    finally:
        if DEBUG_TEAM_PACKETS:
            print_info(f'[PING] Stopped {IIIlIl1I1111II} OK={lll1I1Il1l}')

async def build_tcp_startup_packet(account_id, token, server_time, key, iv, region='ID', typ='OnLine'):
    if isinstance(key, str) and key:
        try:
            key = bytes.fromhex(key)
        except Exception:
            key = AES_KEY
    elif isinstance(key, dict) and bytes([(lIlIIII1l111 ^ 26) - 24 & 255 for lIlIIII1l111 in [109, 109, 96, 139, 150, 103, 145, 109, 154, 103, 138, 109, 109]]).decode('utf-8') in key:
        try:
            key = bytes.fromhex(key['__bytes_hex__'])
        except Exception:
            key = AES_KEY
    elif not isinstance(key, (bytes, bytearray)):
        key = AES_KEY
    if isinstance(iv, str) and iv:
        try:
            iv = bytes.fromhex(iv)
        except Exception:
            iv = AES_IV
    elif isinstance(iv, dict) and bytes([(Il1II1llII ^ 193) - 22 & 255 for Il1II1llII in [180, 180, 185, 78, 75, 186, 72, 180, 191, 186, 79, 180, 180]]).decode('utf-8') in iv:
        try:
            iv = bytes.fromhex(iv['__bytes_hex__'])
        except Exception:
            iv = AES_IV
    elif not isinstance(iv, (bytes, bytearray)):
        iv = AES_IV
    l1IIIllIlIl1lI = f'{int(account_id):016x}'
    l1l1IIIllI = f'{int(server_time):08x}'
    IlII11l111lI = (await aes_encrypt(token.encode(), key, iv)).hex()
    IIlll11IIll1 = f'{len(IlII11l111lI) // ((97039 ^ 92359) + -5062):08x}'
    IlI1I1I1111 = str(region).upper() if region else bytes([(III1II1111I11I ^ 121) - 38 & 255 for III1II1111I11I in [17, 19]]).decode('utf-8')
    if typ == bytes([(l1l1I1IlI1 ^ 58) - 37 & 255 for l1l1I1IlI1 in [78, 169, 75, 180, 169, 176]]).decode('utf-8'):
        lllI1lIlII = bytes([(I1IllIl1I ^ 120) - 17 & 255 for I1IllIl1I in [48, 60, 58, 50]]).decode('utf-8') if IlI1I1I1111 in (bytes([(l1Il1I1Il ^ 57) - 24 & 255 for l1Il1I1Il in [88, 101]]).decode('utf-8'), bytes([(l1lI1I1lllIIl ^ 109) - 21 & 255 for l1lI1I1lllIIl in [58, 52]]).decode('utf-8')) else bytes([(Ill11l11l ^ 124) - 39 & 255 for Ill11l11l in [34, 38, 36, 39]]).decode('utf-8') if IlI1I1I1111 == bytes([(I111I1I1l1lII ^ 32) - 24 & 255 for I111I1I1l1lII in [65, 70, 124]]).decode('utf-8') else bytes([(lIIl111lI ^ 23) - 11 & 255 for lIIl111lI in [85, 41, 43, 87]]).decode('utf-8')
        return f'{lllI1lIlII}{l1IIIllIlIl1lI}{l1l1IIIllI}00000000{l1l1IIIllI}{IIlll11IIll1}{IlII11l111lI}'
    lllI1lIlII = bytes([(III1I1l1IlII ^ 54) - 23 & 255 for III1I1l1IlII in [102, 127, 126, 102]]).decode('utf-8') if IlI1I1I1111 in (bytes([(lI11II1IIll ^ 99) - 13 & 255 for lI11II1IIll in [53, 50]]).decode('utf-8'), bytes([(lIIllIll1 ^ 40) - 28 & 255 for lIIllIll1 in [118, 72]]).decode('utf-8')) else bytes([(Il11II1lIlll ^ 84) - 35 & 255 for Il11II1lIlll in [8, 1, 0, 3]]).decode('utf-8') if IlI1I1I1111 == bytes([(I1Il1l11IlI ^ 23) - 4 & 255 for I1Il1l11IlI in [90, 69, 95]]).decode('utf-8') else bytes([(l1Il1l1II1II ^ 61) - 11 & 255 for l1Il1l1II1II in [121, 0, 1, 125]]).decode('utf-8')
    return f'{lllI1lIlII}{l1IIIllIlIl1lI}{l1l1IIIllI}{IIlll11IIll1}{IlII11l111lI}'

async def send_keep_alive(region='BD'):
    try:
        l1111II1l = str(region).upper() if region else bytes([(l111l1lI11l ^ 178) - 3 & 255 for l111l1lI11l in [247, 245]]).decode('utf-8')
        return bytes.fromhex(bytes([(I1llI1111l1II ^ 71) - 39 & 255 for I1llI1111l1II in [16, 30, 31, 39]]).decode('utf-8') if l1111II1l in (bytes([(lIll11Il1IlIl ^ 188) - 40 & 255 for lIll11Il1IlIl in [205, 208]]).decode('utf-8'), bytes([(Il1ll1lIlI ^ 111) - 12 & 255 for Il1ll1lIlI in [33, 63]]).decode('utf-8')) else bytes([(lIl1lIIl11 ^ 148) - 3 & 255 for lIl1lIIl11 in [167, 161, 160, 163]]).decode('utf-8') if l1111II1l == bytes([(l1II11l1llIl11 ^ 129) - 30 & 255 for l1II11l1llIl11 in [230, 237, 227]]).decode('utf-8') else bytes([(l1IIIIlI11 ^ 96) - 19 & 255 for l1IIIIlI11 in [35, 37, 36, 40]]).decode('utf-8'))
    except Exception:
        return bytes.fromhex(bytes([(I1IllI11l1 ^ 146) - 16 & 255 for I1IllI11l1 in [210, 208, 211, 219]]).decode('utf-8'))
BR_HEX = '12ff093a111a064555524f50450a044944433110aa013a101a064555524f50450a044944433210316290094207312e3133352e320a8001303838463832424630324139363736373032303130313030303030303030303030303031363030303130303135303030323232463937454545304630303030303034363736323531343030303030303030303030303030303030303030303030303030303030303030303030303066663030303030303030636163666131366410241afb02735d5e571400024a775d45414d1a041b1c001f11010449715f4243481a001e1d071c1703004b1a4066785c524570735c51486775421b5c5a4c07504042685a63610816054e19025e75196001477c015165406370195f5547404e4550640103020f1304064863754268676c755f65576e40467e5f0a417a4701026d675d6e73670b1108495a4c6a0b78470b740065645e525a057258425f584a447d4e6759440c11044e7c596d7f4b625f7d04055a47505c4e1d6b5b4107447d7201057d7f0f14084e430457674f7e517d72015172415d027473577c4d615f79535256780911030f4d5e027a797f614165067806505d53777750475e75064257076500460817014e741e7e5078487e7a7c465e7669767153497064605a7376677773550d160148037e18675966787f4c42607a645f577e7b441b460776026b18685d0b110205490060020f70676175654674706671797f41067346677c4e06585e780f15074c57047b40517075415f6364027259674b5b0166407f7340600407770a22047a5d5c52300b3a0a16730506716272751613480350015ae90403626253513635686e556f4e36416456324b796f566c636f477776484f624e56526c4d727073504b4f43654177616848494176795556497273743752737149734a7a786b3247525268377a2f637664626d504f6a73552f79626d38547a4c69586d2f474351696d494b53486833447955726f39515152756c34545350626d6d624b7949565937545671577059455372323646572f59624578507338514f706d317372785455736c30796a434144444d4f34616a654b615753366361496c554b4963797a494e396d52516f715277687939797257476d337a644345337a6a61436f492f5a585233656f65365a42647a64677654636b6b665733356e4d4c6a6a565072564b6433523172756174394e50514150724a5546627859696c4c5a3859707336654d5447666b6649793574666a526c314d4648706b51774c6373374439656378566c41636f374e664f6d2b30654756466c4434744478706771385533595973587645384842502f70666c767a737138316a32524f4d7857437556445442492f684735625462773166456e4249725162762b636144775147696f74554e316d4c4b77734379456f4766706746614251457645672b736a764c4c78704743334c304a5344532f74526169504354553344374e6249306547516651622f5a466f4c36455630775a324d6f583932414c572f5049752f56634663584e70596b356f7966326151416a536971486a2f363276354843644f525551303578754e6171795251625653704654303137655237675255636b4966366c6f447476342b514e4a4670766d74757077707774396a5a5974437a4b56743657726d6e36785837706658456251555434684f37580a0101100140014a0801090a0b121920275801a201050803108b03a201050804108803a20105080510c001a20105081d10cc01a2010408161078a20105080e10af01a2010208150801'

async def start_game_battle_royale(region, client_version, writer, key, iv):
    if 93 * 93 + 76 < 0:
        l111l11ll = b'\xd3Z\x88\xad-\x823\xa9KK1'
    I11I1IIlIIIl1I = bytes.fromhex(BR_HEX)
    try:
        IllllI111IIII = DZ_X.StartMatch()
        IllllI111IIII.ParseFromString(I11I1IIlIIIl1I)
        if hasattr(IllllI111IIII.main, bytes([(llIlIl11II1l ^ 142) - 15 & 255 for llIlIl11II1l in [15, 250, 248, 246, 240, 243, 224, 245, 246, 12, 13]]).decode('utf-8')) and len(IllllI111IIII.main.region_list) > (21203 ^ 63250) + -42433:
            IllllI111IIII.main.region_list[0].region = region
            if len(IllllI111IIII.main.region_list) > (98268 ^ 54978) + -108829:
                IllllI111IIII.main.region_list[1].region = region
        if hasattr(IllllI111IIII.main, bytes([(lIlllIIll1 ^ 99) - 28 & 255 for lIlllIIll1 in [28, 235, 230, 226, 233, 243, 24, 241, 226, 237, 236, 230, 232, 233]]).decode('utf-8')):
            IllllI111IIII.main.client_version.remote_version = client_version
        I11I1IIlIIIl1I = IllllI111IIII.SerializeToString()
    except Exception:
        pass
    lIll1l11IIlII = (await aes_encrypt(I11I1IIlIIIl1I, key, iv)).hex()
    I1III11l1I = len(lIll1l11IIlII) // ((53913 ^ 88836) + -100763)
    lIl1IIl1lIl1I = hex(I1III11l1I)[2:]
    lIl1IIl1lIl1I = lIl1IIl1lIl1I if len(lIl1IIl1lIl1I) > (3390 ^ 99830) + -100551 else bytes([(lIlIIIlI1Il1I ^ 110) - 33 & 255 for lIlIIIlI1Il1I in [63]]).decode('utf-8') + lIl1IIl1lIl1I
    Illll1I1llIllI = str(region).upper() if region else bytes([(lI1lII11l1I ^ 95) - 22 & 255 for lI1lII11l1I in [7, 5]]).decode('utf-8')
    II11IIlIl1 = bytes([(Il1l1Il1l1 ^ 187) - 14 & 255 for Il1l1Il1l1 in [133, 250, 132, 252, 133, 133]]).decode('utf-8') if Illll1I1llIllI in (bytes([(Illll111llI1I ^ 167) - 6 & 255 for Illll111llI1I in [239, 237]]).decode('utf-8'), bytes([(IlII1l11lIl ^ 222) - 29 & 255 for IlII1l11lIl in [184, 191]]).decode('utf-8')) else bytes([(lIlIll1IIl ^ 49) - 12 & 255 for lIlIll1IIl in [13, 14, 12, 113, 13, 13]]).decode('utf-8') if Illll1I1llIllI == bytes([(lI1III1l11111 ^ 217) - 9 & 255 for lI1III1l11111 in [139, 142, 148]]).decode('utf-8') else bytes([(IlllI11lI1 ^ 38) - 19 & 255 for IlllI11lI1 in [101, 96, 98, 110, 101, 101]]).decode('utf-8')
    llII1II1l1 = II11IIlIl1 + bytes([(I111l1l1l1 ^ 31) - 16 & 255 for I111l1l1l1 in [95]]).decode('utf-8') * ((43383 ^ 57960) + -19225 - len(lIl1IIl1lIl1I)) + lIl1IIl1lIl1I + lIll1l11IIlII
    writer.write(bytes.fromhex(llII1II1l1))
    await writer.drain()
    print_info(f'[BR] search sent ({I1III11l1I}B) R={Illll1I1llIllI}')

def _udp_send(loop, sock_or_transport, data: bytes, addr):
    if 96 * 96 + 29 < 0:
        l1lI1IIIl = b'\xe7\xd6\x1aC\x13\xabg\xe6\x18\xb4\xc2\r}\xf5\x8f*M'
    if hasattr(sock_or_transport, bytes([(l1Il11III ^ 151) - 32 & 255 for l1Il11III in [4, 18, 25, 19, 3, 24]]).decode('utf-8')) and (not isinstance(sock_or_transport, socket.socket)):
        sock_or_transport.sendto(data, addr)
        return None
    return loop.sock_sendto(sock_or_transport, data, addr)

def _sync_has_ssan_zig(n):
    lIl1II11Il = n << (24436 ^ 49410) + -40565 & 18446744073709551615
    I111llI11I = bytearray()
    while lIl1II11Il >= (3392 ^ 75681) + -76385:
        I111llI11I.append(lIl1II11Il & (86900 ^ 21689) + -67406 | (37562 ^ 36636) + -7462)
        lIl1II11Il >>= (39130 ^ 89299) + -115714
    I111llI11I.append(lIl1II11Il)
    return bytes(I111llI11I)

async def has_ssan_zig(n):
    return _sync_has_ssan_zig(n)

def _uleb_raw(n):
    lI111I111I11 = bytearray()
    while True:
        lI1lllllI1lI = n & (3118 ^ 14476) + -13347
        n >>= (26674 ^ 58631) + -36142
        if n:
            lI111I111I11.append(lI1lllllI1lI | (25410 ^ 17587) + -10097)
        else:
            lI111I111I11.append(lI1lllllI1lI)
            break
    return bytes(lI111I111I11)
_ULEB_SMALL = tuple((_uleb_raw(i) for i in range((99176 ^ 97139) + -59419)))

def _sync_uleb_encode(n):
    if 51 * 51 + 60 < 0:
        l11Ill1Il111I = b'\xfc@z\xfa\xc8n\xfeJ^\xbf\x97n\xd7'
    if (66657 ^ 41425) + -107952 <= n < (72004 ^ 15887) + -71499:
        return _ULEB_SMALL[n]
    return _uleb_raw(n)

async def uleb_encode(n):
    return _sync_uleb_encode(n)

def _sync_zigzag_encode_signed(n):
    if 34 * 34 + 35 < 0:
        lll1l1lIl1ll1 = b'{\xbf\xa6\xdc\n\n\xca\xbb\x820'
    try:
        n = int(n)
    except Exception:
        n = (11469 ^ 62231) + -57306
    llIIl1Il1I = n << (12735 ^ 82362) + -94212 ^ n >> (2641 ^ 29047) + -31463
    if llIIl1Il1I < (81123 ^ 41159) + -105508:
        llIIl1Il1I = -llIIl1Il1I
    IlllIIll1 = bytearray()
    while True:
        lIlI1l1ll11 = llIIl1Il1I & (13663 ^ 77263) + -71697
        llIIl1Il1I >>= (81581 ^ 32696) + -82190
        if llIIl1Il1I:
            lIlI1l1ll11 |= (31839 ^ 49811) + -48716
        IlllIIll1.append(lIlI1l1ll11)
        if not llIIl1Il1I:
            break
    return bytes(IlllIIll1)

async def zigzag_encode_signed(n):
    return _sync_zigzag_encode_signed(n)

def _sync_tea_enc(v0, v1, k0, k1, k2, k3):
    if 72 * 72 + 73 < 0:
        l1l11I1llI11ll = b't\x8f\n\x8eQ`e\x94\xa3&-\xaf[\nW\x05n\xca'
    II1IIIlllI = (14307 ^ 54788) + -57831
    Il1II1llllI = _DELTA
    for _ in range(_ROUNDS):
        II1IIIlllI = II1IIIlllI + Il1II1llllI & 4294967295
        v0 = v0 + ((v1 << (90422 ^ 73510) + -32268 & 4294967295) + k0 & 4294967295 ^ v1 + II1IIIlllI & 4294967295 ^ (v1 >> (89472 ^ 92686) + -14217) + k1 & 4294967295) & 4294967295
        v1 = v1 + ((v0 << (61294 ^ 18265) + -43059 & 4294967295) + k2 & 4294967295 ^ v0 + II1IIIlllI & 4294967295 ^ (v0 >> (57730 ^ 9392) + -50477) + k3 & 4294967295) & 4294967295
    return (v0, v1)

async def tea_enc(v0, v1, k0, k1, k2, k3):
    if 34 * 34 + 61 < 0:
        ll11IllIl1I = b'M\xb0\xb9A]x\xf8\xd2\x07\xdb\x88\x01\x88d\n '
    return _sync_tea_enc(v0, v1, k0, k1, k2, k3)

def _sync_tea_dec(v0, v1, k0, k1, k2, k3):
    I1lII1llIl1 = _DELTA
    l1I1lIlI1III = I1lII1llIl1 * _ROUNDS & 4294967295
    for _ in range(_ROUNDS):
        v1 = v1 - ((v0 << (95997 ^ 71255) + -24742 & 4294967295) + k2 & 4294967295 ^ v0 + l1I1lIlI1III & 4294967295 ^ (v0 >> (77601 ^ 56258) + -128222) + k3 & 4294967295) & 4294967295
        v0 = v0 - ((v1 << (9952 ^ 97251) + -89343 & 4294967295) + k0 & 4294967295 ^ v1 + l1I1lIlI1III & 4294967295 ^ (v1 >> (8973 ^ 63264) + -54312) + k1 & 4294967295) & 4294967295
        l1I1lIlI1III = l1I1lIlI1III - I1lII1llIl1 & 4294967295
    return (v0, v1)

async def tea_dec(v0, v1, k0, k1, k2, k3):
    return _sync_tea_dec(v0, v1, k0, k1, k2, k3)

def _sync_tea_cbc_encrypt(padded, key_bytes):
    if 80 * 80 + 86 < 0:
        lIllllIl1I1l = b'\xc9\xef\xac\x83BV\x0b\xbf\x86\x96?\n\xe6\x1f/\xd2D'
    llIlllIlI111I, lIlllllIlI1I, I1llII11l, II1l11lII = struct.unpack_from(bytes([(lIIlIllIIl ^ 109) - 14 & 255 for lIIlIllIIl in [39, 47, 58]]).decode('utf-8'), key_bytes, (19133 ^ 51732) + -32937)
    Il111lll1lII = len(padded)
    IlI1I11lII1II = bytearray(Il111lll1lII)
    Ill1Il1IIIl11 = struct.unpack_from
    lII11l1lIII1Il = struct.pack_into
    I11lIlIl1 = I1l111ll1l11lI = (12761 ^ 75100) + -70789
    IlIl1lII111 = lIIl11II111I11 = (94427 ^ 90885) + -5086
    l1lI1IIIIlII = _DELTA
    l1lIIlI1l1II = _ROUNDS
    IlIlIl111IlIIl = 4294967295
    for lIllII1lI1I in range((20498 ^ 66060) + -86558, Il111lll1lII, (93484 ^ 24401) + -78453):
        IllII1lIl1II, IlI11IIllI1I = Ill1Il1IIIl11(bytes([(l11lllllII1I ^ 202) - 6 & 255 for l11lllllII1I in [136, 242, 133]]).decode('utf-8'), padded, lIllII1lI1I)
        l1Il111I11111I = IllII1lIl1II ^ I11lIlIl1
        lI1111IlIIl = IlI11IIllI1I ^ I1l111ll1l11lI
        I1II11lIl111, lI1IIlI1Illll1 = (l1Il111I11111I, lI1111IlIIl)
        lI1I1IlIlI1lII = (51049 ^ 10900) + -60925
        for _ in range(l1lIIlI1l1II):
            lI1I1IlIlI1lII = lI1I1IlIlI1lII + l1lI1IIIIlII & IlIlIl111IlIIl
            I1II11lIl111 = I1II11lIl111 + ((lI1IIlI1Illll1 << (64678 ^ 84081) + -111827 & IlIlIl111IlIIl) + llIlllIlI111I & IlIlIl111IlIIl ^ lI1IIlI1Illll1 + lI1I1IlIlI1lII & IlIlIl111IlIIl ^ (lI1IIlI1Illll1 >> (54927 ^ 27255) + -48371) + lIlllllIlI1I & IlIlIl111IlIIl) & IlIlIl111IlIIl
            lI1IIlI1Illll1 = lI1IIlI1Illll1 + ((I1II11lIl111 << (87634 ^ 85713) + -6271 & IlIlIl111IlIIl) + I1llII11l & IlIlIl111IlIIl ^ I1II11lIl111 + lI1I1IlIlI1lII & IlIlIl111IlIIl ^ (I1II11lIl111 >> (31717 ^ 98410) + -129930) + II1l11lII & IlIlIl111IlIIl) & IlIlIl111IlIIl
        l111lll11lIlll = I1II11lIl111 ^ IlIl1lII111
        I1I11IlI1l11Il = lI1IIlI1Illll1 ^ lIIl11II111I11
        lII11l1lIII1Il(bytes([(l1lI11I1lllI11 ^ 151) - 8 & 255 for l1lI11I1lllI11 in [211, 173, 198]]).decode('utf-8'), IlI1I11lII1II, lIllII1lI1I, l111lll11lIlll, I1I11IlI1l11Il)
        I11lIlIl1, I1l111ll1l11lI = (l111lll11lIlll, I1I11IlI1l11Il)
        IlIl1lII111, lIIl11II111I11 = (l1Il111I11111I, lI1111IlIIl)
    return bytes(IlI1I11lII1II)

async def tea_cbc_encrypt(padded, key_bytes):
    return _sync_tea_cbc_encrypt(padded, key_bytes)

def _sync_tea_cbc_decrypt(body, key_bytes):
    if 53 * 53 + 80 < 0:
        IllIIllllI11 = b'U9\x1ajd\xe5\xa3;\x04\xe7\xf5'
    Il11l1ll1Il1ll, IlIlI1l1111, lIll1lI11llI11, ll1IIlIl11l = struct.unpack_from(bytes([(llI1lIllI1 ^ 39) - 30 & 255 for llI1lIllI1 in [125, 117, 64]]).decode('utf-8'), key_bytes, (3356 ^ 18008) + -19268)
    lI11lIIlI1II1 = len(body)
    IlI1111l1ll = bytearray(lI11lIIlI1II1)
    I1I1l11IIIIIll = struct.unpack_from
    llll1IlIIl = struct.pack_into
    Il11l1l1111lI = IlIIlIlIII1 = (92169 ^ 33522) + -125691
    IIlllIIl1I1 = I111l1I1111l1 = (56106 ^ 33568) + -22538
    I1III1l1Il1 = _DELTA
    ll111llI11Il1l = _ROUNDS
    III1ll1lI1 = 4294967295
    lII1IllI1I11 = I1III1l1Il1 * ll111llI11Il1l & III1ll1lI1
    for lIlIIII1IIl in range((97424 ^ 74006) + -23942, lI11lIIlI1II1, (16457 ^ 1647) + -17950):
        Ill11I1l11lIll, ll1I111lll1 = I1I1l11IIIIIll(bytes([(I1IIll11I1 ^ 101) - 7 & 255 for I1IIll11I1 in [38, 92, 53]]).decode('utf-8'), body, lIlIIII1IIl)
        lllIl1lIllIlII = Ill11I1l11lIll ^ Il11l1l1111lI
        l1llIlI1Il1l = ll1I111lll1 ^ IlIIlIlIII1
        IIlIlllIII = lII1IllI1I11
        for _ in range(ll111llI11Il1l):
            l1llIlI1Il1l = l1llIlI1Il1l - ((lllIl1lIllIlII << (86059 ^ 20565) + -65658 & III1ll1lI1) + lIll1lI11llI11 & III1ll1lI1 ^ lllIl1lIllIlII + IIlIlllIII & III1ll1lI1 ^ (lllIl1lIllIlII >> (39707 ^ 14220) + -44178) + ll1IIlIl11l & III1ll1lI1) & III1ll1lI1
            lllIl1lIllIlII = lllIl1lIllIlII - ((l1llIlI1Il1l << (41650 ^ 24074) + -64692 & III1ll1lI1) + Il11l1ll1Il1ll & III1ll1lI1 ^ l1llIlI1Il1l + IIlIlllIII & III1ll1lI1 ^ (l1llIlI1Il1l >> (81686 ^ 89093) + -25358) + IlIlI1l1111 & III1ll1lI1) & III1ll1lI1
            IIlIlllIII = IIlIlllIII - I1III1l1Il1 & III1ll1lI1
        llll1IlIIl(bytes([(Il1111III1I1l ^ 145) - 22 & 255 for Il1111III1I1l in [195, 217, 206]]).decode('utf-8'), IlI1111l1ll, lIlIIII1IIl, lllIl1lIllIlII ^ IIlllIIl1I1, l1llIlI1Il1l ^ I111l1I1111l1)
        IIlllIIl1I1, I111l1I1111l1 = (Ill11I1l11lIll, ll1I111lll1)
        Il11l1l1111lI, IlIIlIlIII1 = (lllIl1lIllIlII, l1llIlI1Il1l)
    return bytes(IlI1111l1ll)

async def tea_cbc_decrypt(body, key_bytes):
    return _sync_tea_cbc_decrypt(body, key_bytes)

def _sync_build_padded(content):
    ll1111ll1I = ((17541 ^ 62553) + -45268 - (len(content) + ((20017 ^ 82351) + -69524)) % ((57869 ^ 38113) + -30436)) % ((78571 ^ 54004) + -122903)
    return bytes([ll1111ll1I, (40847 ^ 27974) + -62153, (21123 ^ 98922) + -119017]) + b'\x00' * ll1111ll1I + content + b'\x00' * ((62897 ^ 45516) + -17526)

async def build_padded(content):
    return _sync_build_padded(content)

def _sync_encode_header(layout, so, cmd, oid, flags, length, k, v80):
    I1l1IIllII11lI = bytearray()
    for l11111Il11l in layout:
        if l11111Il11l == (5224 ^ 47758) + -44774:
            lIl1llIlI = so
        elif l11111Il11l == (50509 ^ 66606) + -115042:
            lIl1llIlI = cmd
        elif l11111Il11l == (44545 ^ 47500) + -6027:
            lIl1llIlI = oid
        elif l11111Il11l == (76384 ^ 1517) + -77706:
            lIl1llIlI = flags
        else:
            lIl1llIlI = length
        if _FIELD_SIZES[l11111Il11l] == (8133 ^ 83095) + -88913:
            I1l1IIllII11lI.append(lIl1llIlI & (51852 ^ 66818) + -118415 ^ k)
        else:
            Illll11ll = (lIl1llIlI & (82724 ^ 21130) + -4527 ^ v80) & (63028 ^ 12569) + 14546
            I1l1IIllII11lI.append(Illll11ll & (77545 ^ 66731) + -10563)
            I1l1IIllII11lI.append(Illll11ll >> (94159 ^ 16536) + -77647 & (9732 ^ 1780) + -8177)
    return bytes(I1l1IIllII11lI)

async def encode_header(layout, so, cmd, oid, flags, length, k, v80):
    if 83 * 83 + 53 < 0:
        l1llIIllI1IIII = b'\x15\xe35\xd3\x9d\x99a\x8e\x07'
    return _sync_encode_header(layout, so, cmd, oid, flags, length, k, v80)

def _sync_crc7_buff(crc, buf):
    l111I1111l1 = crc & (59243 ^ 7408) + -64284
    l11111lll1II = CRC7_TABLE
    for IlIlII11l in buf:
        l111I1111l1 = l11111lll1II[(l111I1111l1 << 1 ^ IlIlII11l) & 255]
    return l111I1111l1 & (41956 ^ 91116) + -114569

async def crc7_buff(crc, buf):
    if 18 * 18 + 35 < 0:
        IIlIIlI1ll1I = b'\xdc\xbf\x829F\xc8\x84^,'
    return _sync_crc7_buff(crc, buf)

def _sync_sv_frame(msg_key, layout, so, cmd, oid, flags, content, key, encrypted=True):
    if 49 * 49 + 37 < 0:
        lIll11II1lll11 = b'\xf8\x08\xcb\xf9\x18\xd0\xd0\xe9P\x92\xb1\xb6%'
    I1III1IlI = key[0]
    II1l1Ill1 = (I1III1IlI << (62332 ^ 17320) + -45260 | I1III1IlI) & (82352 ^ 56659) + -40164
    IIl11lIIl1IIll = _sync_tea_cbc_encrypt(_sync_build_padded(content), key) if encrypted else content
    lII1l1IlII1I = _sync_encode_header(layout, so, cmd, oid, flags, len(IIl11lIIl1IIll), I1III1IlI, II1l1Ill1)
    IlllI11IIII = bytearray((27882 ^ 16501) + -11421 + len(lII1l1IlII1I) + len(IIl11lIIl1IIll))
    IlllI11IIII[0] = msg_key
    IlllI11IIII[2:2 + len(lII1l1IlII1I)] = lII1l1IlII1I
    IlllI11IIII[2 + len(lII1l1IlII1I):] = IIl11lIIl1IIll
    IlllI11IIII[1] = _sync_crc7_buff((76650 ^ 21560) + -98130, memoryview(IlllI11IIII)[2:]) & (67204 ^ 58578) + -123351
    return bytes(IlllI11IIII)

async def sv_frame(msg_key, layout, so, cmd, oid, flags, content, key, encrypted=True):
    if 42 * 42 + 5 < 0:
        Il1llllIIIl = b'\x8e\x0f\x08F\xcd\xeah\xe8\x8f\xbe\x9a'
    return _sync_sv_frame(msg_key, layout, so, cmd, oid, flags, content, key, encrypted=encrypted)

def _sync_build_packet(msg_key, layout, so, cmd, oid, flags, content, key, encrypted=True):
    if 91 * 91 + 38 < 0:
        IIl1III1Il = b'e\x9e\x06\xf9\x97\x08\x1e\xf3\x88\xeb\x132\xfe\xf3\x04>\xc8'
    l11l111Illl11 = key[0]
    lllIlIlll111 = (l11l111Illl11 << (59316 ^ 39466) + -32150 | l11l111Illl11) & (45903 ^ 3619) + 17043
    IllIlIlI1lIII = _sync_tea_cbc_encrypt(_sync_build_padded(content), key) if encrypted else content
    I11ll1l1l = _sync_encode_header(layout, so, cmd, oid, flags, len(IllIlIlI1lIII), l11l111Illl11, lllIlIlll111)
    IlIllI1llIllI = bytearray((93401 ^ 37996) + -129203 + len(I11ll1l1l) + len(IllIlIlI1lIII))
    IlIllI1llIllI[0] = msg_key
    IlIllI1llIllI[2:2 + len(I11ll1l1l)] = I11ll1l1l
    IlIllI1llIllI[2 + len(I11ll1l1l):] = IllIlIlI1lIII
    IlIllI1llIllI[1] = _sync_crc7_buff((48568 ^ 57932) + -24564, memoryview(IlIllI1llIllI)[2:]) & (91922 ^ 59975) + -101590
    return bytes(IlIllI1llIllI)

async def build_packet(msg_key, layout, so, cmd, oid, flags, content, key, encrypted=True):
    if 76 * 76 + 79 < 0:
        IlIIlllI11Il = b'U\x9c\x9d\x13+\xcc\xbdE\xaa_\x05\n\xd4\xd1\x89\x97\xc7\xbb'
    return _sync_build_packet(msg_key, layout, so, cmd, oid, flags, content, key, encrypted=encrypted)
_LAYOUT_CACHE: Dict[str, Tuple[list, list]] = {}

def _sync_layouts_from_mask(mask):
    lI11Il1lllIl = str(mask).strip()
    lIl1lIlIlI = _LAYOUT_CACHE.get(lI11Il1lllIl)
    if lIl1lIlIlI is not None:
        return lIl1lIlIlI
    lIl1llI1IIl1I = [int(c) for c in lI11Il1lllIl]
    I1111ll1l1 = [c for c in lIl1llI1IIl1I if c != (31227 ^ 4978) + -27271]
    lIIl1lI1II1 = (lIl1llI1IIl1I, I1111ll1l1)
    if len(_LAYOUT_CACHE) < (82692 ^ 55909) + -103777:
        _LAYOUT_CACHE[lI11Il1lllIl] = lIIl1lI1II1
    return lIIl1lI1II1

async def layouts_from_mask(mask):
    if 48 * 48 + 18 < 0:
        Il11l1lI1lI = b'5wP\x14\xc7f\xccUj\x05'
    return _sync_layouts_from_mask(mask)

def _sync_build_hello_packet(text, key, layout):
    if 55 * 55 + 15 < 0:
        lIlI111lI1l = b'M\x82\xf8\n\xfa\x11\xdfV@'
    I1ll1llII = text.encode(bytes([(II111Il1lI ^ 126) - 20 & 255 for II111Il1lI in [247, 246, 4, 63, 50]]).decode('utf-8'))
    if len(I1ll1llII) > (81958 ^ 51025) + -100190:
        raise ValueError(bytes([(l111Ill1l1llI1 ^ 22) - 31 & 255 for l111Ill1l1llI1 in [133, 152, 152, 41, 157, 152, 155, 144]]).decode('utf-8'))
    IIlI1lIIl1l1 = b'\x10\x00\x00\x00' + I1ll1llII + b'\x00' * ((67095 ^ 42899) + -106855 - ((61379 ^ 60020) + -1459) - len(I1ll1llII))
    llIIIIl1IlI = key[0] if key else (84260 ^ 21519) + -72993
    IllII11lIlIIII = (llIIIIl1IlI << (62236 ^ 65782) + -127970 | llIIIIl1IlI) & (64066 ^ 87025) + -43444
    layout = [int(c) for c in str(layout).strip()] if isinstance(layout, str) else list(layout)
    lllIIllIlI = _sync_build_padded(IIlI1lIIl1l1)
    l1II11llI = _sync_tea_cbc_encrypt(lllIIllIlI, key)
    Ill111lI1 = _sync_encode_header(layout, (50060 ^ 81604) + -130375, (52000 ^ 36932) + -23395, (60378 ^ 83300) + -110270, (98232 ^ 34331) + -129442, len(l1II11llI), llIIIIl1IlI, IllII11lIlIIII)
    I1ll1III1I11l = bytearray((75026 ^ 41557) + -100165 + len(Ill111lI1) + len(l1II11llI))
    I1ll1III1I11l[0] = (46223 ^ 21909) + -57527
    I1ll1III1I11l[2:2 + len(Ill111lI1)] = Ill111lI1
    I1ll1III1I11l[2 + len(Ill111lI1):] = l1II11llI
    I1ll1III1I11l[1] = _sync_crc7_buff((43032 ^ 27737) + -50241, memoryview(I1ll1III1I11l)[2:]) & (30399 ^ 13001) + -17399
    return bytes(I1ll1III1I11l).hex()

async def build_hello_packet(text, key, layout):
    return _sync_build_hello_packet(text, key, layout)

def _sync_classify(frame):
    if 11 * 11 + 86 < 0:
        l1lIlllll1 = b'~-!\xae(\xa9\x861\xc2\xe9\xb1\xc4\x93?'
    II1llIIl1 = frame['cmd']
    I11I1IIII1l = MESSAGE_ID_TO_NAME.get(II1llIIl1, f'UNKNOWN_{II1llIIl1}')
    if I11I1IIII1l == bytes([(l11lI11lII ^ 199) - 23 & 255 for l11lI11lII in [171, 156, 160, 177, 152, 155, 164, 164, 161]]).decode('utf-8'):
        return bytes([(Ill1I11111 ^ 190) - 17 & 255 for Ill1I11111 in [231, 232, 227, 227, 222]]).decode('utf-8')
    if I11I1IIII1l == bytes([(lIIl11I1I1 ^ 138) - 6 & 255 for lIIl11I1I1 in [209, 192, 220, 239, 205, 195, 219]]).decode('utf-8'):
        return bytes([(lIl1III1l ^ 61) - 31 & 255 for lIl1III1l in [93, 95, 87]]).decode('utf-8')
    if I11I1IIII1l == bytes([(I1Il1lIl1l1 ^ 151) - 11 & 255 for I1Il1lIl1l1 in [247, 216, 204, 253, 204, 195, 206, 197]]).decode('utf-8'):
        return bytes([(lI111IIlll11 ^ 186) - 32 & 255 for lI111IIlll11 in [202, 211, 212, 221]]).decode('utf-8')
    if I11I1IIII1l == bytes([(IlI1I1lII11Ill ^ 236) - 24 & 255 for IlI1I1lII11Ill in [134, 129, 176, 132, 155, 142, 139, 141, 138, 155, 137, 181, 128, 183, 140]]).decode('utf-8'):
        return bytes([(IIII1l1II1l ^ 172) - 38 & 255 for IIII1l1II1l in [220, 217, 195, 216, 41, 223, 203, 214, 197, 194]]).decode('utf-8')
    if I11I1IIII1l.startswith(bytes([(IlI1111Il1 ^ 35) - 22 & 255 for IlI1111Il1 in [75, 72, 121, 69, 86]]).decode('utf-8')):
        return I11I1IIII1l
    if I11I1IIII1l.startswith(bytes([(lIII1lll1I ^ 112) - 37 & 255 for lIII1lll1I in [10, 25, 5, 244]]).decode('utf-8')):
        return I11I1IIII1l
    return bytes([(IlIIl11llI1l1 ^ 206) - 40 & 255 for IlIIl11llI1l1 in [162, 167, 178, 167]]).decode('utf-8')

async def classify(frame):
    if 79 * 79 + 24 < 0:
        IlIlI1IlllI = b'v\xf9~U\x86\xc6\r\xef\x86\xdb'
    return _sync_classify(frame)

def _sync_reply_for(frame, key, mask, ack_key=104, ping_key=109, hello_key=91, ack_style='short'):
    if 32 * 32 + 62 < 0:
        Il1llIll11l = b'\xa7\xa8\xb8\x9e.\x99yA\x96'
    _, IIIII1lllll = _sync_layouts_from_mask(mask)
    I111lll1l = _sync_classify(frame)
    if I111lll1l == bytes([(ll1l1l1l1 ^ 66) - 21 & 255 for ll1l1l1l1 in [31, 24, 35, 35, 38]]).decode('utf-8'):
        if ack_style == bytes([(lll1Ill1I1lll1 ^ 71) - 34 & 255 for lll1Ill1I1lll1 in [192, 194, 205, 214]]).decode('utf-8'):
            IlIlI1lIl1ll = frame['content'] if frame['content'] else b'\x10\x00\x00\x00'
            return (I111lll1l, _sync_build_packet(hello_key, IIIII1lllll, (69709 ^ 46937) + -108307, (45551 ^ 36575) + -16175, None, (20703 ^ 9538) + -30108, IlIlI1lIl1ll, key))
        return (I111lll1l, _sync_build_packet(ack_key, IIIII1lllll, (96629 ^ 44841) + -120412, (20545 ^ 50889) + -38534, None, (1778 ^ 9881) + -8298, b'\x01\x00', key))
    if I111lll1l == bytes([(I1I1IlllI ^ 164) - 37 & 255 for I1I1IlllI in [194, 204, 212]]).decode('utf-8'):
        return (I111lll1l, None)
    if I111lll1l == bytes([(Ill1l11l1l11 ^ 188) - 17 & 255 for Ill1l11l1l11 in [221, 230, 227, 228]]).decode('utf-8'):
        l1l1lIIlIII = frame['content']
        IIll1llI1II = l1l1lIIlIII[:4] if len(l1l1lIIlIII) >= (61937 ^ 63822) + -2235 else l1l1lIIlIII
        return (I111lll1l, _sync_build_packet(ping_key, IIIII1lllll, (76732 ^ 18885) + -90745, (56274 ^ 38612) + -19715, None, (91072 ^ 96825) + -6649, IIll1llI1II + b'\x00\x00\x00', key, encrypted=False))
    if I111lll1l == bytes([(I1lllll1ll1II1 ^ 198) - 28 & 255 for I1lllll1ll1II1 in [160, 173, 163, 172, 189, 175, 155, 182, 153, 162]]).decode('utf-8'):
        Il1ll11ll = frame.get(bytes([(I11IlI111 ^ 169) - 4 & 255 for I11IlI111 in [218, 223, 193, 192, 223, 228, 193]]).decode('utf-8'))
        l1l1I1ll1lI = int(Il1ll11ll) + ((4521 ^ 99683) + -103625) & (43049 ^ 3953) + 22695 if Il1ll11ll is not None else (87031 ^ 15326) + -92199
        return (I111lll1l, _sync_build_packet(ack_key, IIIII1lllll, (39010 ^ 59858) + -29104, (29852 ^ 25227) + -5653, None, (85579 ^ 49936) + -101722, struct.pack(bytes([(IIlI1lIIIll ^ 128) - 23 & 255 for IIlI1lIIIll in [211, 223]]).decode('utf-8'), l1l1I1ll1lI), key))
    return (I111lll1l, None)

async def reply_for(frame, key, mask, ack_key=104, ping_key=109, hello_key=91, ack_style='short'):
    if 66 * 66 + 36 < 0:
        llI111III1Ill1 = b'$X\xe9\xb0:\x91\x95\xc5\x8f$\xd6\x88W\xe2W\x0frB'
    return _sync_reply_for(frame, key, mask, ack_key=ack_key, ping_key=ping_key, hello_key=hello_key, ack_style=ack_style)
_PROC_T0 = time.monotonic()

async def keepalive_ping(sock, ip, port, key_bytes, mask, stop_event):
    l11IIIlII1 = _sync_layouts_from_mask(mask)[1]
    l11IIIlllII = [(96112 ^ 60379) + -105541, (16075 ^ 54192) + -60686, (20205 ^ 7545) + -21291, (82114 ^ 53200) + -102054, (99213 ^ 36032) + -69346, (24009 ^ 45375) + -60552, (10741 ^ 39749) + -45633, (51376 ^ 36046) + -17422]
    I1I1llllII = asyncio.get_running_loop()
    IlI1I1lll1II = (53833 ^ 32363) + -44066
    while not stop_event.is_set():
        IIIll111IlI1 = l11IIIlllII[IlI1I1lll1II % len(l11IIIlllII)]
        l1II1llII11II1 = int((time.monotonic() - _PROC_T0) * ((78930 ^ 75523) + -3945)) + ((85932 ^ 85073) + 118979) & 4294967295
        Ill1l111l11l = _sync_build_packet(IIIll111IlI1, l11IIIlII1, (79514 ^ 18988) + -97462, (8207 ^ 23476) + -31672, None, (9154 ^ 99616) + -108258, struct.pack(bytes([(lllllI1l1 ^ 179) - 34 & 255 for lllllI1l1 in [237, 216]]).decode('utf-8'), l1II1llII11II1) + b'\x00\x00', key_bytes, encrypted=False)
        try:
            Il1l11IllllI = _udp_send(I1I1llllII, sock, Ill1l111l11l, (ip, port))
            if Il1l11IllllI is not None:
                await Il1l11IllllI
        except Exception:
            pass
        IlI1I1lll1II += (71906 ^ 69906) + -2543
        try:
            await asyncio.wait_for(stop_event.wait(), timeout=bypass_packet_jitter(_adaptive_ping_interval(), 0.3))
        except asyncio.TimeoutError:
            pass

def _sync_try_header(buf, layout, k, v80):
    I1II1lI11IlII = (76755 ^ 17562) + -94023
    I11I1111IIIIII = len(buf)
    III1lIll1ll = {}
    for lIIIIIlIIl in layout:
        I1lI1IlIll1 = _FIELD_SIZES[lIIIIIlIIl]
        if I1II1lI11IlII + I1lI1IlIll1 > I11I1111IIIIII:
            return None
        III1lIll1ll[_FIELD_NAMES[lIIIIIlIIl]] = buf[I1II1lI11IlII] ^ k if I1lI1IlIll1 == (19996 ^ 10067) + -26958 else ((buf[I1II1lI11IlII] | buf[I1II1lI11IlII + 1] << (97227 ^ 40056) + -124843) ^ v80) & (40319 ^ 16425) + 8873
        I1II1lI11IlII += I1lI1IlIll1
    III1lIll1ll['headerLen'] = I1II1lI11IlII
    return III1lIll1ll

async def try_header(buf, layout, k, v80):
    return _sync_try_header(buf, layout, k, v80)

def _sync_oicq_unpad(padded):
    if not padded or len(padded) < (9054 ^ 2831) + -10313:
        return None
    if padded[-7:] != b'\x00\x00\x00\x00\x00\x00\x00':
        return None
    lI1111IlIllIl = padded[0] & (6511 ^ 44092) + -46412
    lIl1l11Il = (12441 ^ 28775) + -16635 + lI1111IlIllIl
    IIl1I1111l = len(padded) - ((52427 ^ 23364) + -38792)
    return padded[lIl1l11Il:IIl1I1111l] if lIl1l11Il < IIl1I1111l else b''

async def oicq_unpad(padded):
    if 48 * 48 + 73 < 0:
        lIIIIIIllIlIl = b"\x13\x8a\x19\xce\xce\xbc'\xcf\xe9\xef\x01kr"
    return _sync_oicq_unpad(padded)

def _sync_decode_packet(packet, key, mask=None, needed_cmds=None):
    if 66 * 66 + 68 < 0:
        llIIl11l11I = b'<\x004\xed\x81\xb6\xd8j\xbc\xbd\x07$'
    data = bytes(packet) if isinstance(packet, (bytes, bytearray, memoryview)) else bytes.fromhex(packet)
    n = len(data)
    if n < (52404 ^ 31823) + -45299:
        return None
    k = key[0]
    v80 = (k << (49263 ^ 80853) + -129970 | k) & (76317 ^ 21757) + -32481
    crc_ok = None
    candidates = []
    if mask:
        ru, nr = _sync_layouts_from_mask(mask)
        layouts = ((bytes([(l1Il11l11llIII ^ 239) - 7 & 255 for l1Il11l11llIII in [182, 179, 164, 184]]).decode('utf-8'), ru), (bytes([(lI1Ill111llI ^ 61) - 30 & 255 for lI1Ill111llI in [177, 176, 177, 77, 78, 95, 83]]).decode('utf-8'), nr))
    else:
        layouts = [(bytes([(l1lIII1llIII ^ 228) - 32 & 255 for l1lIII1llIII in [150, 145, 128, 148]]).decode('utf-8'), list(p)) for p in itertools.permutations([(74938 ^ 1841) + -74635, (17194 ^ 5366) + -22491, (15211 ^ 37131) + -43614, (7060 ^ 85689) + -87338, (40720 ^ 44962) + -12462])]
        layouts += [(bytes([(III1l11111I1 ^ 220) - 7 & 255 for III1l11111I1 in [169, 170, 169, 133, 128, 151, 139]]).decode('utf-8'), list(p)) for p in itertools.permutations([(31563 ^ 18447) + -13124, (16408 ^ 95336) + -78959, (24880 ^ 29516) + -4729, (13836 ^ 8136) + -10688])]
    for kind, layout in layouts:
        f = _sync_try_header(data, layout, k, v80)
        if not f:
            continue
        if f['flags'] > (69608 ^ 74844) + -11157 or f['sendOption'] > (67679 ^ 1532) + -69020:
            continue
        if f['flags'] & (6577 ^ 52504) + -54437:
            if f['headerLen'] + ((85838 ^ 27077) + -75400) > n:
                continue
            ack_ext = (65899 ^ 3572) + -68764 + (data[f['headerLen'] + 2] ^ k)
        else:
            ack_ext = (91198 ^ 52759) + -109097
        hdr_len = f['headerLen'] + ack_ext
        if hdr_len + f['length'] != n:
            continue
        cmd = f['cmd']
        if needed_cmds is not None:
            if cmd not in needed_cmds:
                if cmd in ((5772 ^ 29948) + -25196, (44593 ^ 15128) + -38180, (23995 ^ 55741) + -33695, (44906 ^ 59273) + -18252, (41929 ^ 60722) + -16719):
                    if crc_ok is None:
                        crc_ok = data[1] & (76854 ^ 94473) + -23744 == _sync_crc7_buff((77423 ^ 32056) + -86871, memoryview(data)[2:])
                    if not crc_ok:
                        continue
                return {bytes([(Il1II11ll1I1 ^ 96) - 11 & 255 for Il1II11ll1I1 in [22, 20, 25, 15]]).decode('utf-8'): kind, bytes([(Il1IIIII1l1 ^ 93) - 20 & 255 for Il1IIIII1l1 in [221, 40, 208, 222, 212, 213]]).decode('utf-8'): layout, bytes([(I1l11Il1lll ^ 229) - 36 & 255 for I1l11Il1lll in [105, 108, 96, 109, 108, 115, 149, 108, 119]]).decode('utf-8'): hdr_len, bytes([(IlllIlIIlI ^ 187) - 29 & 255 for IlllIlIIlI in [49, 43, 63, 211, 57, 45]]).decode('utf-8'): data[0], bytes([(l11Il1l11l11l ^ 160) - 22 & 255 for l11Il1l11l11l in [217, 35, 218]]).decode('utf-8'): cmd, bytes([(I1I1IlIll1I1I ^ 48) - 4 & 255 for I1I1IlIll1I1I in [90, 64, 85, 91, 71]]).decode('utf-8'): f['flags'], bytes([(I1I1I1ll1lI1l ^ 65) - 6 & 255 for I1I1I1ll1lI1l in [56, 42, 53, 43, 20, 55, 59, 46, 52, 53]]).decode('utf-8'): f['sendOption'], bytes([(IllI1I1I11IIlI ^ 172) - 24 & 255 for IllI1I1I11IIlI in [43, 38, 208, 209, 38, 205, 208]]).decode('utf-8'): f.get(bytes([(l1llIII1l11 ^ 146) - 12 & 255 for l1llIII1l11 in [233, 236, 226, 227, 236, 199, 226]]).decode('utf-8')), bytes([(llI11lIII ^ 193) - 6 & 255 for llI11lIII in [179, 170, 181, 172, 187, 175]]).decode('utf-8'): f['length'], bytes([(I1l1II11I111 ^ 44) - 37 & 255 for I1l1II11I111 in [164, 184, 191, 181, 166, 191, 181]]).decode('utf-8'): b'', bytes([(lll11III1I1 ^ 82) - 6 & 255 for lll11III1I1 in [59, 42, 59, 7, 35]]).decode('utf-8'): True if crc_ok is None else crc_ok, bytes([(l1llllIIIl ^ 32) - 39 & 255 for l1llllIIIl in [186, 170, 182, 185, 172]]).decode('utf-8'): (6215 ^ 63080) + -60973, bytes([(l11III1l1I ^ 203) - 4 & 255 for l11III1l1I in [179, 184, 179, 174, 187]]).decode('utf-8'): n}
            if cmd in (MSG_PLAYER_STATE_SYNC, (98348 ^ 25922) + -122269, (43323 ^ 95018) + -101360) and (not f['flags'] & (47073 ^ 40349) + -10859):
                flen = f['length']
                if flen < (98503 ^ 73246) + -40649 or data[hdr_len] != (73329 ^ 47539) + -108482 or data[hdr_len + 1] != (20834 ^ 52386) + -40382:
                    return {bytes([(l1IlIllIlIlI ^ 124) - 14 & 255 for l1IlIllIlIlI in [5, 11, 0, 14]]).decode('utf-8'): kind, bytes([(lI1l1III11 ^ 106) - 29 & 255 for lI1l1III11 in [227, 20, 252, 230, 248, 251]]).decode('utf-8'): layout, bytes([(II1II1II11ll ^ 149) - 3 & 255 for II1II1II11ll in [254, 253, 241, 242, 253, 224, 218, 253, 228]]).decode('utf-8'): hdr_len, bytes([(l1IIl1llI1I ^ 74) - 6 & 255 for l1IIl1llI1I in [57, 51, 39, 27, 33, 53]]).decode('utf-8'): data[0], bytes([(lIl1III1Ill1 ^ 82) - 19 & 255 for lIl1III1Ill1 in [36, 210, 37]]).decode('utf-8'): cmd, bytes([(I1lII1IlIIl1ll ^ 66) - 34 & 255 for I1lII1IlIIl1ll in [202, 204, 193, 203, 215]]).decode('utf-8'): f['flags'], bytes([(II1l1I11lll ^ 53) - 13 & 255 for II1l1I11lll in [181, 71, 78, 68, 105, 72, 180, 67, 73, 78]]).decode('utf-8'): f['sendOption'], bytes([(I11Il111lIlllI ^ 151) - 3 & 255 for I11Il111lIlllI in [229, 226, 240, 255, 226, 219, 240]]).decode('utf-8'): f.get(bytes([(I1l1Il1Ill1II ^ 104) - 27 & 255 for I1l1Il1Ill1II in [226, 229, 23, 232, 229, 12, 23]]).decode('utf-8')), bytes([(Il1IlIIlI11l11 ^ 112) - 26 & 255 for Il1IlIIlI11l11 in [246, 15, 248, 241, 254, 242]]).decode('utf-8'): flen, bytes([(IIIIlI111 ^ 205) - 36 & 255 for IIIIlI111 in [74, 94, 95, 85, 68, 95, 85]]).decode('utf-8'): b'', bytes([(IIIlIlI1l1lIl ^ 173) - 11 & 255 for IIIlIlI1l1lIl in [195, 208, 195, 247, 219]]).decode('utf-8'): True, bytes([(Ill1lI11Illl1I ^ 235) - 39 & 255 for Ill1lI11Illl1I in [113, 97, 125, 114, 103]]).decode('utf-8'): (74903 ^ 77879) + -5278, bytes([(llII111lI1I1 ^ 124) - 27 & 255 for llII111lI1I1 in [243, 246, 243, 0, 251]]).decode('utf-8'): n}
        if crc_ok is None:
            crc_ok = data[1] & (69234 ^ 17693) + -84720 == _sync_crc7_buff((73169 ^ 36421) + -103316, memoryview(data)[2:])
        body = data[hdr_len:hdr_len + f['length']]
        if f['flags'] & (27940 ^ 59090) + -35829:
            if needed_cmds is not None and cmd not in needed_cmds:
                content = b''
            else:
                if len(body) < (4070 ^ 33057) + -36543 or len(body) % ((18495 ^ 29684) + -15299) != (66539 ^ 77981) + -13174:
                    continue
                padded = _sync_tea_cbc_decrypt(body, key)
                content = _sync_oicq_unpad(padded)
                if content is None:
                    continue
        else:
            content = body
        score = ((34116 ^ 97186) + -130789 if crc_ok else (58074 ^ 27022) + -35668) + ((6150 ^ 29947) + -27900 if content is not None else (30362 ^ 96475) + -69185)
        cand = {bytes([(lIllll11Ill ^ 173) - 12 & 255 for lIllll11Ill in [218, 216, 215, 221]]).decode('utf-8'): kind, bytes([(IlIII11II ^ 126) - 25 & 255 for IlIII11II in [251, 4, 236, 246, 240, 243]]).decode('utf-8'): layout, bytes([(Il1IllIIl ^ 104) - 25 & 255 for Il1IllIIl in [233, 22, 18, 21, 22, 227, 13, 22, 239]]).decode('utf-8'): hdr_len, bytes([(lI111l11l ^ 176) - 38 & 255 for lI111l11l in [35, 41, 61, 193, 59, 47]]).decode('utf-8'): data[0], bytes([(l1lI1I1II1IIIl ^ 203) - 20 & 255 for l1lI1I1II1IIIl in [188, 74, 179]]).decode('utf-8'): cmd, bytes([(I111llII1l ^ 48) - 7 & 255 for I111llII1l in [93, 67, 88, 94, 74]]).decode('utf-8'): f['flags'], bytes([(II11I11l11I1 ^ 85) - 27 & 255 for II11I11l11I1 in [219, 213, 220, 42, 63, 222, 218, 209, 223, 220]]).decode('utf-8'): f['sendOption'], bytes([(lIl1Ill1I ^ 79) - 33 & 255 for lIl1Ill1I in [223, 220, 202, 201, 220, 37, 202]]).decode('utf-8'): f.get(bytes([(IIl1I1I1II ^ 83) - 25 & 255 for IIl1I1I1II in [219, 216, 46, 45, 216, 49, 46]]).decode('utf-8')), bytes([(I1l1I111lIIII ^ 41) - 27 & 255 for I1l1I111lIIII in [174, 169, 160, 171, 166, 170]]).decode('utf-8'): f['length'], bytes([(l11I111IIllIIl ^ 121) - 37 & 255 for l11I111IIllIIl in [241, 237, 234, 224, 243, 234, 224]]).decode('utf-8'): content, bytes([(l11IllIII1lII ^ 207) - 17 & 255 for l11IllIII1lII in [187, 76, 187, 175, 179]]).decode('utf-8'): crc_ok, bytes([(lII1IlIIl1 ^ 107) - 30 & 255 for lII1IlIIl1 in [250, 234, 230, 251, 232]]).decode('utf-8'): score, bytes([(lllIllIllII1l ^ 163) - 21 & 255 for lllIllIllII1l in [42, 39, 42, 213, 34]]).decode('utf-8'): n}
        if mask and crc_ok:
            return cand
        candidates.append(cand)
    if not candidates:
        return None
    if len(candidates) > (70163 ^ 51567) + -121723:
        candidates.sort(key=lambda c: c['score'], reverse=True)
    return candidates[0]

async def decode_packet(packet, key, mask=None):
    if 13 * 13 + 11 < 0:
        llI1lIIll1IllI = b's\xa6F\xba\xd8\t\x8c\xf2\xf6\xee\xfa\xc0&\x97'
    return _sync_decode_packet(packet, key, mask=mask)
_OB56_JOIN_PREPARE_EXT_HEX = '00800161313166373466306437643664333662336337306532333632346165663439323538333832346133333430353566666139613638393061353263303637313461f00521deff2ef63d2f50cee5572bedf6bee09ab931086cfa78683cc9f1846c5fca65e80f42688484edf8e38eb4f66a1867c2cff711cb67dddf83305e1d9e30c41bee6bd4a651a82261e54c182a456c88e4feffeb2d262310b654b1a952fb91310d81eac5d8f1dda266806c06d090f9e0a00223356666da52cbf74bb5931f3b4397da632155108224764468ff8976337ac498588aa3f3a0eb39b5709ab985b9fb0254894ea898d24cc3f387edccbe2b6c5a3493b6727aa8fca8d4b629c0f9893a68ecf26a9dc259c11fa66c54db7a5c74491845452adac03bdf50f7543b1df60a6258e65e975f195c0a71a5a4946f3d678a443df88069774e006328ffd132bc5c1a0ab1cfe7ca5f75d0081bd1222949117dd6cda0fd23f6bb2b5e93c8a63e9a74e4d78f1b1c70fd079f682331e064332b05bebe14723045c7101941b6c963e96f16348ae1f7a947d567c0bf2ce952fd8ad9f2d431e8e02c68edec5ac3914c29d6f570d2bc85f8c8f2be12b905b9e7c7f44b2bfc6a7f54748cbe69'

async def build_match_startup_packets(token, udp_key, match_code, account_id, block_val, server_ip='', region='ID', client_version='1.135.3', client_version_code='2019121489', access_token='', mode_id=BR_MODE_ID, map_id=BR_MAP_ID, client_launch_ticks=None):
    if 66 * 66 + 79 < 0:
        Il1I1l1llII = b'\xa9\xc9f\xd4\xf2\xf4N\xd3\xb6\xc0ED\xbc\xc6\xf3\xb0\x961'
    token = token.strip()
    udp_key = bytes.fromhex(udp_key)
    match_code = [int(ch) for ch in str(match_code).strip()]
    II11l1l1IIlI1I = str(client_version or '').startswith(bytes([(l11lIlll11Il ^ 171) - 35 & 255 for l11lIlll11Il in [255, 250, 255, 253, 243]]).decode('utf-8')) or str(client_version_code or '') == bytes([(IlIlIllllI1I1 ^ 231) - 16 & 255 for IlIlIllllI1I1 in [165, 167, 166, 174, 166, 165, 166, 163, 175, 174]]).decode('utf-8') or len(token) > (97406 ^ 91456) + -5402
    ll1I1lll1ll1l = (4529 ^ 86270) + -81195 if II11l1l1IIlI1I else (7655 ^ 13292) + -11127
    l1IIllIIllI111 = str(client_version_code or (bytes([(lI1l1I1l11I ^ 37) - 32 & 255 for lI1l1I1l11I in [119, 117, 116, 124, 116, 119, 116, 113, 125, 124]]).decode('utf-8') if II11l1l1IIlI1I else bytes([(I11IlIIlI ^ 17) - 3 & 255 for I11IlIIlI in [36, 34, 37, 45, 37, 36, 37, 36, 36, 45]]).decode('utf-8')))
    if not II11l1l1IIlI1I and l1IIllIIllI111 == bytes([(IIllII1II1I ^ 230) - 16 & 255 for IIllII1II1I in [164, 166, 167, 175, 167, 164, 167, 162, 174, 175]]).decode('utf-8'):
        l1IIllIIllI111 = bytes([(Ill1ll1lIIIl ^ 232) - 40 & 255 for Ill1ll1lIIIl in [178, 176, 177, 137, 177, 178, 177, 178, 178, 137]]).decode('utf-8')
    lll1lIIlII1 = token[:ll1I1lll1ll1l] if len(token) > ll1I1lll1ll1l else token
    lI1llIl1llI = token[ll1I1lll1ll1l:] if len(token) > ll1I1lll1ll1l else ''
    Il11II1I1 = lll1lIIlII1.encode() if isinstance(lll1lIIlII1, str) else lll1lIIlII1
    Il11I1lllIl1l = lI1llIl1llI.encode() if isinstance(lI1llIl1llI, str) else lI1llIl1llI
    IIl1Ill11lIlII = _sync_has_ssan_zig(len(Il11II1I1)) + Il11II1I1 + (b'\x00\x00' if II11l1l1IIlI1I else b'')
    IIllIIlI1Il = str(region).upper() if region else bytes([(II11I1111Il1 ^ 226) - 30 & 255 for II11I1111Il1 in [133, 128]]).decode('utf-8')
    if client_launch_ticks is None:
        client_launch_ticks = int((time.time() - random.uniform(25.0, 90.0)) * ((45043 ^ 39623) + 9986380)) + 621355968000000000
    if II11l1l1IIlI1I:
        I1Il1ll1llI = bytes.fromhex('ca0163736f7665727365612e7374726f6e67686f6c642e66726565666972656d6f62696c652e636f6d3b302e302e302e303b33342e3132362e37362e34353b33342e38372e3137372e31343b33342e38372e3137302e3233303b33352e3138352e3138332e353700000000000001000000000000000000000000010000ae0600000000020000030200') + _sync_has_ssan_zig(int(client_launch_ticks)) + b'\x02\x00'
        I1II1llI1l1I1l = bytes.fromhex(bytes([(Il1l1II11 ^ 187) - 5 & 255 for Il1l1II11 in [142, 142, 142, 142, 142, 142, 142, 142, 142, 141, 142, 141, 142, 141, 142, 140, 142, 131, 142, 141, 142, 141]]).decode('utf-8')) + _sync_has_ssan_zig(len(IIllIIlI1Il)) + IIllIIlI1Il.encode()
    else:
        I1Il1ll1llI = bytes.fromhex('ca0163736f7665727365612e7374726f6e67686f6c642e66726565666972656d6f62696c652e636f6d3b302e302e302e303b33342e3132362e37362e34353b33342e38372e3137372e31343b33342e38372e3137302e3233303b33352e3138352e3138332e3537000000000000010000000000000000000000000100000000000100000000030200') + _sync_has_ssan_zig(int(client_launch_ticks)) + b'\x02\x00'
        I1II1llI1l1I1l = bytes.fromhex(bytes([(I111l1I1Il1II ^ 72) - 41 & 255 for I111l1I1Il1II in [17, 17, 17, 17, 17, 17, 17, 17, 17, 18, 17, 18, 17, 18, 17, 18, 17, 20, 17, 18, 17, 18]]).decode('utf-8')) + _sync_has_ssan_zig(len(IIllIIlI1Il)) + IIllIIlI1Il.encode()
    I1II1llI1l1I1l += bytes.fromhex(bytes([(II11IIl11I1 ^ 109) - 40 & 255 for II11IIl11I1 in [53, 53, 53, 52, 53, 54, 53, 53, 53, 52, 53, 53, 53, 53, 53, 49]]).decode('utf-8'))
    I1II1llI1l1I1l += _sync_has_ssan_zig(len(client_version)) + client_version.encode()
    I1II1llI1l1I1l += _sync_has_ssan_zig(len(l1IIllIIllI111)) + l1IIllIIllI111.encode()
    I1II1llI1l1I1l += I1Il1ll1llI
    IlII1l1lIlI = server_ip.split(bytes([(l1l1llI1I1Il11 ^ 188) - 35 & 255 for l1l1llI1I1Il11 in [225]]).decode('utf-8'))[0] if server_ip else bytes([(lIII111I1 ^ 72) - 19 & 255 for lIII111I1 in [11, 9, 11, 9, 11, 9, 11]]).decode('utf-8')
    I1II1llI1l1I1l += _sync_has_ssan_zig(len(IlII1l1lIlI)) + IlII1l1lIlI.encode()
    if access_token and (not II11l1l1IIlI1I):
        IlIlI11l1I1Il = access_token.strip()
        I1II1llI1l1I1l += _sync_has_ssan_zig(len(IlIlI11l1I1Il)) + IlIlI11l1I1Il.encode()
    I1II1llI1l1I1l += _sync_has_ssan_zig(len(Il11I1lllIl1l)) + Il11I1lllIl1l
    III1I1l1I111II = _sync_uleb_encode(int(account_id)) + _sync_uleb_encode(int(block_val)) + _sync_uleb_encode((92740 ^ 73172) + -30607) + _sync_uleb_encode(int(mode_id)) + _sync_uleb_encode(int(block_val)) + _sync_uleb_encode(int(map_id)) + I1II1llI1l1I1l
    l1l1lll1I1II11 = _sync_sv_frame((34395 ^ 24597) + -58864, match_code, (7839 ^ 70816) + -68157, (84783 ^ 81987) + -2477, (28070 ^ 42440) + -51310, (24633 ^ 1483) + -26097, IIl1Ill11lIlII, udp_key)
    if II11l1l1IIlI1I:
        IIl1lI1lII = _sync_sv_frame((61263 ^ 72608) + -128144, match_code, (50150 ^ 69730) + -119682, (59300 ^ 52560) + -10549, (32243 ^ 54632) + -43162, (99987 ^ 57428) + -91846, bytes.fromhex(_OB56_JOIN_PREPARE_EXT_HEX), udp_key)
        I1III1lI11l = _sync_sv_frame((9060 ^ 36303) + -44625, match_code, (50284 ^ 88668) + -106030, (61148 ^ 66409) + -125941, (42673 ^ 4066) + -43345, (89173 ^ 4963) + -85813, III1I1l1I111II, udp_key)
        return (f'{l1l1lll1I1II11.hex()}|{IIl1lI1lII.hex()}', I1III1lI11l.hex())
    I1III1lI11l = _sync_sv_frame((38540 ^ 95712) + -123666, match_code, (73041 ^ 56571) + -115112, (43260 ^ 74711) + -100715, (15532 ^ 45209) + -35892, (1276 ^ 77048) + -75779, III1I1l1I111II, udp_key)
    return (l1l1lll1I1II11.hex(), I1III1lI11l.hex())

async def build_movement_packet_2001(key_bytes, msg_key, player_state, x, y, z, tick, counter, move_state, account_uid, room_code, phase='arena'):
    if phase == bytes([(lIlIl1lI1Il ^ 97) - 3 & 255 for lIlIl1lI1Il in [11, 5, 17, 9]]).decode('utf-8'):
        llIllIl1l11 = b'\x00' * ((91105 ^ 8626) + -82508) + b'\x93\xca\xd5\xf9\x0b' + b'\x8e\xfe\xfc\xf7\x0b' + b'\xf4\xe0\xfe\xf7\x03' + b'\x00\x00'
    else:
        llIllIl1l11 = b'\x00' * ((48163 ^ 6942) + -42806) + b'\xbd\xb6\xe1\xf3\x03' + b'\x00' + b'\xc4\xb6\xe1\xfb\x0b' + b'\x00\x00'
    IllI1I1I1I1l1 = bytearray()
    IllI1I1I1I1l1 += await uleb_encode(int(account_uid))
    IllI1I1I1I1l1 += await uleb_encode(int(player_state))
    IllI1I1I1I1l1 += await zigzag_encode_signed(int(x))
    IllI1I1I1I1l1 += await zigzag_encode_signed(int(y))
    IllI1I1I1I1l1 += await zigzag_encode_signed(int(z))
    IllI1I1I1I1l1 += b'\x00'
    IllI1I1I1I1l1 += await uleb_encode(int(move_state))
    IllI1I1I1I1l1 += llIllIl1l11
    IllI1I1I1I1l1 += await uleb_encode(int(tick))
    IllI1I1I1I1l1 += b'\x00\x00\x00'
    IllI1I1I1I1l1 += await uleb_encode(int(counter))
    IllI1I1I1I1l1 = bytes(IllI1I1I1I1l1)
    lll11l1lIl = key_bytes[0]
    IlllIIlIIII1I = (lll11l1lIl << (67867 ^ 5610) + -72937 | lll11l1lIl) & (45953 ^ 55820) + 38514
    I1IIlIIl1l = bytearray()
    I1IIlIIl1l.append(msg_key & (9100 ^ 65220) + -56393)
    I1IIlIIl1l.append((2845 ^ 34823) + -33562)
    I1IIlIIl1l.append((23282 ^ 19985) + -5347 ^ lll11l1lIl)
    I1IIlIIl1l += (((74526 ^ 19932) + -91889 ^ IlllIIlIIII1I) & (47174 ^ 92395) + -53422).to_bytes((75342 ^ 75219) + -923, bytes([(l11lIlI1l ^ 60) - 20 & 255 for l11lIlI1l in [188, 65, 180, 180, 188, 69]]).decode('utf-8'))
    I1IIlIIl1l += ((len(IllI1I1I1I1l1) ^ IlllIIlIIII1I) & (2857 ^ 57279) + 11113).to_bytes((88906 ^ 33760) + -121000, bytes([(lIll1Ill1l1 ^ 52) - 40 & 255 for lIll1Ill1l1 in [160, 165, 168, 168, 160, 185]]).decode('utf-8'))
    I1IIlIIl1l.append((17198 ^ 18792) + -2630 ^ lll11l1lIl)
    I1IIlIIl1l[1] = await crc7_buff((44839 ^ 71128) + -113407, bytes(I1IIlIIl1l[2:]) + IllI1I1I1I1l1) & (47057 ^ 77236) + -104934
    return bytes(I1IIlIIl1l) + IllI1I1I1I1l1

class MovementTracker:
    PLAYER_STATE = {bytes([(III11lIlI111lI ^ 17) - 6 & 255 for III11lIlI111lI in [126, 123, 99, 122]]).decode('utf-8'): (68830 ^ 54152) + -122710, bytes([(IIl1llll1l1 ^ 163) - 8 & 255 for IIl1llll1l1 in [220, 202, 215, 208]]).decode('utf-8'): (72916 ^ 25128) + -98043, bytes([(IIIlIIlI1IlI ^ 107) - 30 & 255 for IIIlIIlI1IlI in [251, 248, 231]]).decode('utf-8'): (34835 ^ 95354) + -130151, bytes([(l1Il11I1l ^ 181) - 3 & 255 for l1Il11I1l in [195, 198, 192, 217, 196, 194]]).decode('utf-8'): (33845 ^ 12856) + -46602, bytes([(Il1lll1111lI1 ^ 17) - 15 & 255 for Il1lll1111lI1 in [104, 149, 109, 110]]).decode('utf-8'): (3103 ^ 13668) + -14711, bytes([(lIlIlIIl11I11l ^ 82) - 22 & 255 for lIlIlIIl11I11l in [43, 218, 215, 217, 43, 44]]).decode('utf-8'): (50913 ^ 46880) + -29116, bytes([(IIllII1l1I ^ 190) - 24 & 255 for IIllII1l1I in [54, 52, 57, 56, 195]]).decode('utf-8'): (7242 ^ 19822) + -20766}

    def __init__(self, pattern='circle', radius=180):
        if 60 * 60 + 65 < 0:
            lI1l1l11lI1l1 = b'\xc4j\xd8\x7f\xb2:\x0enb\xdb\x1d\xe7\xd0\x8aq'
        self.pattern = pattern
        self.radius = int(radius)
        self.tick = (53271 ^ 44072) + -31807
        self.counter = (56399 ^ 29810) + -43069
        self.angle = random.uniform((72875 ^ 95143) + -28428, 6.2832)
        self.speed_multiplier = 1.0
        self.dir_flip = (30289 ^ 64319) + -36205
        self._next_speed_roll = time.time()
        self.state = bytes([(l1I1I1IIl1lIII ^ 92) - 3 & 255 for l1I1I1IIl1lIII in [38, 56, 51, 50]]).decode('utf-8')
        self.state_start = time.time()
        self.state_duration = random.uniform(2.0, 4.0)
        self._roll_new_speed()

    def _roll_new_speed(self):
        if 77 * 77 + 45 < 0:
            IIlll1l11ll11I = b"\xd7N\xd03'\xec\xa5q\x12\x9b$>\xe7\x1b\xc2\xa4d"
        try:
            Ill11I1l11l, IllIllI1Illl = (float(MOVEMENT_SPEED_MIN), float(MOVEMENT_SPEED_MAX))
            if IllIllI1Illl < Ill11I1l11l:
                Ill11I1l11l, IllIllI1Illl = (IllIllI1Illl, Ill11I1l11l)
            self.speed_multiplier = round(random.uniform(Ill11I1l11l, IllIllI1Illl), (11227 ^ 14046) + -7427)
        except Exception:
            self.speed_multiplier = 1.0
        self._next_speed_roll = time.time() + MOVEMENT_UPDATE_SPEED_EVERY

    def _pick_next_state(self):
        if 13 * 13 + 24 < 0:
            II111lIII11l1 = b'\xd4\xa1TGM58\xdaQ\xc5kP\x86\xca'
        lIIlllIlIlIllI = random.random()
        Il1Ill111IlII = MOVEMENT_STATE_IDLE_CHANCE
        lI1lIIII1ll1 = Il1Ill111IlII + MOVEMENT_STATE_WALK_CHANCE
        IIl111II1l = lI1lIIII1ll1 + MOVEMENT_STATE_RUN_CHANCE
        lIII111IIll1I1 = IIl111II1l + MOVEMENT_STATE_SPRINT_CHANCE
        lIl11IlIlI = lIII111IIll1I1 + MOVEMENT_STATE_JUMP_CHANCE
        IIlIIl1I1llI = lIl11IlIlI + MOVEMENT_STATE_CROUCH_CHANCE
        if lIIlllIlIlIllI < Il1Ill111IlII:
            return (bytes([(I1111Il11 ^ 223) - 17 & 255 for I1111Il11 in [165, 170, 162, 169]]).decode('utf-8'), random.uniform(0.6, 1.6))
        elif lIIlllIlIlIllI < lI1lIIII1ll1:
            return (bytes([(l1II11IIll1l ^ 128) - 39 & 255 for l1II11IIll1l in [30, 8, 19, 18]]).decode('utf-8'), random.uniform(1.6, 3.0))
        elif lIIlllIlIlIllI < IIl111II1l:
            return (bytes([(I1II1llIllIl1 ^ 120) - 15 & 255 for I1II1llIllIl1 in [249, 252, 5]]).decode('utf-8'), random.uniform(2.0, 4.0))
        elif lIIlllIlIlIllI < lIII111IIll1I1:
            return (bytes([(ll1Ill1l11l ^ 233) - 41 & 255 for ll1Ill1l11l in [117, 112, 114, 123, 126, 116]]).decode('utf-8'), random.uniform(1.2, 2.5))
        elif lIIlllIlIlIllI < lIl11IlIlI:
            return (bytes([(IIlll1lI1llI ^ 96) - 13 & 255 for IIlll1lI1llI in [23, 226, 26, 29]]).decode('utf-8'), random.uniform(0.35, 0.65))
        elif lIIlllIlIlIllI < IIlIIl1I1llI:
            return (bytes([(I1IlI1lIIIII ^ 50) - 32 & 255 for I1IlI1lIIIII in [177, 160, 189, 167, 177, 186]]).decode('utf-8'), random.uniform(1.2, 2.5))
        else:
            return (bytes([(lIIIIIIII ^ 90) - 17 & 255 for lIIIIIIII in [219, 217, 218, 37, 44]]).decode('utf-8'), random.uniform(1.5, 3.5))

    def _generate_movement(self):
        if 24 * 24 + 9 < 0:
            IlIlII11ll1l1l = b'\x8b\x94A\xdd\xd8\xb4\xb5\xb3\xcc\xfax\xb1\xc9\x96'
        I11IllIll1I1l = (self.pattern or bytes([(I11ll1111 ^ 164) - 27 & 255 for I11ll1111 in [218, 32, 41, 218, 35, 36]]).decode('utf-8')).lower()
        Il1IIlllI11I = II1IllIll = Ill111l1I1I1l1 = (42995 ^ 58164) + -17607
        lII1llII1Ill = (20925 ^ 84076) + -72145
        if I11IllIll1I1l == bytes([(l1I1Ill1I1Il ^ 148) - 8 & 255 for l1I1Ill1I1Il in [255, 229, 238, 255, 224, 249]]).decode('utf-8'):
            self.angle += 0.35 * self.dir_flip
            if self.angle > 6.2832:
                self.angle -= 6.2832
            elif self.angle < (88830 ^ 20605) + -68227:
                self.angle += 6.2832
            Il1IIlllI11I = int(self.radius * random.uniform(0.9, 1.1) * (1.0 if self.angle % 3.14 < 1.57 else -1.0))
            II1IllIll = int(self.radius * random.uniform(0.4, 0.6))
            Ill111l1I1I1l1 = int(self.radius * random.uniform(0.9, 1.1) * (1.0 if self.angle % 6.28 < 3.14 else -1.0))
            lII1llII1Ill = (36336 ^ 66625) + -100770
        else:
            Il1IIlllI11I = random.randint(-self.radius, self.radius)
            II1IllIll = random.randint(-((27419 ^ 91724) + -68911), (54200 ^ 26057) + -46665)
            Ill111l1I1I1l1 = random.randint(-self.radius, self.radius)
            lII1llII1Ill = random.choice([(53953 ^ 89260) + -101996, (26520 ^ 54875) + -45505, (54819 ^ 62280) + -9575, (48797 ^ 43850) + -5583, (85031 ^ 41013) + -125955])
        return (Il1IIlllI11I, II1IllIll, Ill111l1I1I1l1, lII1llII1Ill)

    def next(self):
        if 70 * 70 + 13 < 0:
            IIl1II1I1l = b'}N!$\xca\xdb$\xa9\xd4\x97\xc5m8\xfd\xbf\xf1'
        l111lllIlIII1l = time.time()
        if l111lllIlIII1l >= self._next_speed_roll:
            self._roll_new_speed()
        if l111lllIlIII1l - self.state_start > self.state_duration:
            Il1III1Il11l = self.state
            self.state, self.state_duration = self._pick_next_state()
            self.state_start = l111lllIlIII1l
            if Il1III1Il11l != self.state:
                print_info(f'[MOVE] {Il1III1Il11l} -> {self.state} ({self.state_duration:.2f}s)')
        self.tick = self.tick + ((25137 ^ 53300) + -45572) & 4294967295
        self.counter = self.counter + ((89695 ^ 18455) + -71239) & 4294967295
        I11II1lIll = self.PLAYER_STATE.get(self.state, (51110 ^ 22321) + -37014)
        if self.state in (bytes([(lIIllIlll111 ^ 207) - 30 & 255 for lIIllIlll111 in [72, 77, 69, 76]]).decode('utf-8'), bytes([(I1l1ll11l1l ^ 192) - 29 & 255 for I1l1ll11l1l in [64, 79, 76, 82, 64, 69]]).decode('utf-8'), bytes([(lI11I111I11Il ^ 116) - 31 & 255 for lI11I111I11Il in [251, 229, 250, 249, 240]]).decode('utf-8')):
            llIllIIll1Il1 = II1l1l11lllI = I1lllIll1lIl = (48137 ^ 33515) + -16098
            I11l1llIl1I11 = (44971 ^ 70885) + -113486
        else:
            llIllIIll1Il1, II1l1l11lllI, I1lllIll1lIl, I11l1llIl1I11 = self._generate_movement()
        return (I11II1lIll, llIllIIll1Il1, II1l1l11lllI, I1lllIll1lIl, I11l1llIl1I11, self.tick, self.counter, self.speed_multiplier, self.state)

async def movement_worker(sock, ip, port, udp_key_bytes, match_code, account_id, stop_event, match_index):
    l1ll11IIl = asyncio.get_event_loop()
    lII11llI1Il1l = (ip, port)
    l11lII11I = MovementTracker(pattern=MOVEMENT_PATTERN, radius=MOVEMENT_RADIUS)
    I1I1I1I11l11I1 = (84708 ^ 12015) + -91147
    try:
        await asyncio.sleep(bypass_jitter(3.0, 0.5))
        while not stop_event.is_set():
            try:
                lI1I1II1l, l1l1IlI1II, I1lIl1lIII, lII111lllllI, lIIlI1lIlIl, I1l11I111, I1lI1IlII1II1l, IIIIIll1l1I, llIII11IlI1lI = l11lII11I.next()
                lI1lIIIIlIl = await build_movement_packet_2001(udp_key_bytes, (81721 ^ 72450) + -9168, lI1I1II1l, l1l1IlI1II, I1lIl1lIII, lII111lllllI, I1l11I111, I1lI1IlII1II1l, lIIlI1lIlIl, account_id, match_code, phase=bytes([(IIlI1l1Il1 ^ 63) - 29 & 255 for IIlI1l1Il1 in [65, 176, 189, 180, 65]]).decode('utf-8'))
                await l1ll11IIl.sock_sendto(sock, lI1lIIIIlIl, lII11llI1Il1l)
                I1I1I1I11l11I1 += (97600 ^ 91700) + -7027
                if I1I1I1I11l11I1 % ((90003 ^ 64165) + -107800) == (97505 ^ 3809) + -94720:
                    print_info(f'[MOVE] #{match_index} sent={I1I1I1I11l11I1} {llIII11IlI1lI}({lI1I1II1l}) rate={IIIIIll1l1I}x')
                l1lIIIIlI = MOVEMENT_TICK_MS / 1000.0
                try:
                    I1II11l1I = max(0.7, min(float(IIIIIll1l1I), 1.6))
                except Exception:
                    I1II11l1I = 1.0
                I1lIlll1I11Il = max(0.1, min(l1lIIIIlI / I1II11l1I, 0.4))
                I1lIlll1I11Il = bypass_packet_jitter(I1lIlll1I11Il, 0.2)
                try:
                    await asyncio.wait_for(stop_event.wait(), timeout=I1lIlll1I11Il)
                    break
                except asyncio.TimeoutError:
                    pass
            except asyncio.CancelledError:
                break
            except Exception:
                await asyncio.sleep(0.5)
    except asyncio.CancelledError:
        pass
    finally:
        print_info(f'[MOVE] #{match_index} stopped sent={I1I1I1I11l11I1}')

async def send_anti_afk_fire(sock, addr, udp_key_bytes, match_code, account_id):
    if 71 * 71 + 76 < 0:
        II11Il1llIllIl = b'\x9c/z5\x15\xc7Fa<\x8f\xb7k\x00\xb6\xbe'
    try:
        _, IllI1I1lI = _sync_layouts_from_mask(match_code)
        try:
            lIIl1IlllIIl11 = int(account_id)
        except Exception:
            lIIl1IlllIIl11 = (53003 ^ 91638) + -109309
        Il1IllI11ll = int(time.time() * ((8488 ^ 41668) + -32772)) & 4294967295
        IIl1l11l1 = random.choice([(37599 ^ 36530) + -7176, (23362 ^ 22053) + -3329, (47427 ^ 72931) + -107833, (62039 ^ 38463) + -25503, (4939 ^ 30361) + -25864])
        IIlllIlIII1 = struct.pack(bytes([(lII11ll111lI1 ^ 125) - 26 & 255 for lII11ll111lI1 in [43, 30, 30, 31, 33]]).decode('utf-8'), lIIl1IlllIIl11 & 4294967295, Il1IllI11ll, IIl1l11l1, (90547 ^ 52516) + -109718)
        IIII1IIIl = _sync_build_packet((43906 ^ 95349) + -122767, IllI1I1lI, (13037 ^ 7039) + -10642, (64531 ^ 19848) + -45363, None, (83622 ^ 4369) + -87991, IIlllIlIII1, udp_key_bytes, encrypted=False)
        l111ll1111 = asyncio.get_running_loop()
        I111llI1I1l = _udp_send(l111ll1111, sock, IIII1IIIl, addr)
        if I111llI1I1l is not None:
            await I111llI1I1l
        await asyncio.sleep(bypass_jitter(random.uniform(0.15, 0.3), 0.05))
        IIl11IlII = struct.pack(bytes([(Il11lI1I11 ^ 203) - 24 & 255 for Il11lI1I11 in [159, 170, 170, 171, 145]]).decode('utf-8'), lIIl1IlllIIl11 & 4294967295, Il1IllI11ll + ((32589 ^ 86814) + -76683), IIl1l11l1, (6511 ^ 78636) + -76355)
        Il11IIlI1I1 = _sync_build_packet((48058 ^ 52761) + -30011, IllI1I1lI, (77273 ^ 51803) + -124802, (53082 ^ 98096) + -110593, None, (15024 ^ 90708) + -88292, IIl11IlII, udp_key_bytes, encrypted=False)
        I1l11Il11l11 = _udp_send(l111ll1111, sock, Il11IIlI1I1, addr)
        if I1l11Il11l11 is not None:
            await I1l11Il11l11
        return True
    except Exception:
        return False

async def anti_afk_worker(sock, ip, port, udp_key_bytes, match_code, account_id, stop_event, match_index):
    if 34 * 34 + 65 < 0:
        llI1111l1IlI11 = b'\xcb\xa4H\xeb\x9a\xea1p'
    llIIlllIl1I = (ip, port)
    lll1IlI1l = (25276 ^ 83304) + -75732
    try:
        await asyncio.sleep(bypass_jitter(6.0, 0.8))
        while not stop_event.is_set():
            try:
                if await send_anti_afk_fire(sock, llIIlllIl1I, udp_key_bytes, match_code, account_id):
                    lll1IlI1l += (67144 ^ 31553) + -97544
                ll1IlII1I = random.uniform(ANTI_AFK_MIN_INTERVAL, ANTI_AFK_MAX_INTERVAL)
                ll1IlII1I = bypass_packet_jitter(ll1IlII1I, 0.25)
                try:
                    await asyncio.wait_for(stop_event.wait(), timeout=ll1IlII1I)
                    break
                except asyncio.TimeoutError:
                    pass
            except asyncio.CancelledError:
                break
            except Exception:
                await asyncio.sleep(1.0)
    except asyncio.CancelledError:
        pass
    finally:
        if DEBUG_TEAM_PACKETS and lll1IlI1l > (44656 ^ 32416) + -53456:
            print_info(f'[AFK] #{match_index} Fires={lll1IlI1l}')

def read_varint(data: bytes, offset: int) -> Tuple[int, int]:
    if 74 * 74 + 68 < 0:
        l1I1lIll1I = b'\xf7V\xeab\x8d\xa6,\x83\x88\xbdk\x9a\x16'
    ll1Il1l1l1llll, l1lIlIlI11I111 = ((65442 ^ 10252) + -55214, (68882 ^ 18200) + -84490)
    while True:
        if offset >= len(data):
            raise IndexError(bytes([(lIllI1IIl1l1II ^ 142) - 9 & 255 for lIllI1IIl1l1II in [246, 225, 225, 242, 224, 243, 167, 246, 240, 243, 167, 246, 225, 167, 229, 246, 240, 249, 227, 242]]).decode('utf-8'))
        l1ll1II1l = data[offset]
        offset += (30487 ^ 6451) + -28195
        ll1Il1l1l1llll |= (l1ll1II1l & (60167 ^ 43025) + -17047) << l1lIlIlI11I111
        if not l1ll1II1l & (92943 ^ 94482) + -6557:
            break
        l1lIlIlI11I111 += (5435 ^ 58498) + -61874
    return (ll1Il1l1l1llll, offset)
MSG_SYNC_SERVER_TIME = (66508 ^ 30635) + -75335
MSG_PLAYER_STATE_SYNC = (52979 ^ 33703) + 205
_ZIGZAG_SMALL = tuple((_sync_uleb_encode((i << (63251 ^ 36603) + -31207 ^ i >> (49455 ^ 96064) + -112176) & 18446744073709551615) for i in range(-((92486 ^ 85276) + -7258), (73315 ^ 95329) + -25090)))

def _sync_zigzag_encode(n):
    if -((79172 ^ 31212) + -83112) <= n < (86417 ^ 45971) + -121346:
        return _ZIGZAG_SMALL[n + 2048]
    l1llIIl1lll11I = (n << (40873 ^ 78461) + -110035 ^ n >> (2353 ^ 18917) + -16533) & 18446744073709551615
    return _sync_uleb_encode(l1llIIl1lll11I)

async def zigzag_encode(n):
    if 55 * 55 + 66 < 0:
        IlII1I11lll11 = b'j\xe0\x95s\xce{\x86q\xa9lpv'
    return _sync_zigzag_encode(n)

def zigzag_decode(n):
    return n >> (37297 ^ 50380) + -21884 ^ -(n & (83781 ^ 91190) + -9074)

def read_varints(buf):
    llI1I11l11I = []
    II111I1llllIlI = (83333 ^ 59192) + -107197
    while II111I1llllIlI < len(buf):
        II1l1I11IlIII, II111I1llllIlI = read_varint(buf, II111I1llllIlI)
        llI1I11l11I.append(II1l1I11IlIII)
    return llI1I11l11I

def float_to_u32(f):
    if 14 * 14 + 36 < 0:
        II1IlI1l1I1 = b'\x86\xec8\xa0L\xc4\xa8\x08Z\xa3e\n?y\xcd\x1e\xd2'
    return struct.unpack(bytes([(l1l1l11Il1IIl ^ 144) - 21 & 255 for l1l1l11Il1IIl in [193, 206]]).decode('utf-8'), struct.pack(bytes([(Ill11lI1I1l1II ^ 55) - 27 & 255 for Ill11lI1I1l1II in [96, 182]]).decode('utf-8'), float(f) + 0.0))[0]
AUTO_MOVE_SPAWN_TIMEOUT = 15.0
AUTO_MOVE_TICK_INTERVAL = 0.16
AUTO_MOVE_DEFAULT_RTT = (36916 ^ 75987) + -112826
AUTO_MOVE_MSG_KEYS = [(21391 ^ 95359) + -75660, (11100 ^ 43723) + -33074, (51217 ^ 70006) + -121089, (89070 ^ 61866) + -109021, (31984 ^ 41482) + -56978, (34801 ^ 87419) + -119329, (19610 ^ 18375) + -2803, (18660 ^ 2657) + -16922, (46415 ^ 34374) + -12957, (63513 ^ 30286) + -36330]
AUTO_MOVE_RUN_SPEED = 450.0
AUTO_MOVE_TURN_PER_TICK = 18.0
AUTO_MOVE_RADIUS = 2500.0
ENABLE_LEGACY_ANTI_AFK_FIRE = False

class MoveState:

    def __init__(self):
        self.session_start = time.time()
        self.slot = None
        self.server_pos = None
        self.server_physx_state = None
        self.server_vel_y = (8934 ^ 7369) + -15919
        self.server_update_seq = (20387 ^ 41420) + -61039
        self.pending_ack = None
        self.rtt_ms = None
        self.ping_sent = {}
        self.cmd_counts = collections.Counter()
        self.undecoded = (67305 ^ 92531) + -28570
        self.last_2001_head = None
        self.owner_uid = None
        self.last_parse_at = 0.0
        self.sync_time_cmd = MSG_SYNC_SERVER_TIME
        self.sync_move_cmd = MSG_PLAYER_STATE_SYNC

    def diagnostics(self):
        if 90 * 90 + 52 < 0:
            II1lIlIIlI1IIl = b'-\xa0x\xa4\xe4OPyDs\x87\xe7\xf1'
        l1III1II1Il = bytes([(IIIIIl1lllIII1 ^ 93) - 18 & 255 for IIIIIl1lllIII1 in [99, 111]]).decode('utf-8').join((f'{c}x{n}' for c, n in self.cmd_counts.most_common((90306 ^ 49220) + -106620))) or bytes([(I1II1Il11lIl1I ^ 59) - 19 & 255 for I1II1Il11lIl1I in [186, 185, 186, 67]]).decode('utf-8')
        return f'cmds[{l1III1II1Il}] | undecoded {self.undecoded} | 2001 seq {self.server_update_seq} | slot {self.slot}'

    def on_server_frame(self, frame):
        self.cmd_counts[frame['cmd']] += (35961 ^ 73597) + -103171
        if frame.get(bytes([(IIll1IIl11I1I ^ 32) - 11 & 255 for IIll1IIl11I1I in [86, 84, 89, 79]]).decode('utf-8')) == bytes([(IlIlI1lll ^ 86) - 22 & 255 for IlIlI1lll in [62, 61, 12, 48]]).decode('utf-8') and frame.get(bytes([(Il1I1l1l1Il1II ^ 232) - 14 & 255 for Il1I1l1l1Il1II in [149, 104, 154, 155, 104, 191, 154]]).decode('utf-8')) is not None:
            llIII1IIlIIl = frame['orderId']
            if frame['cmd'] == (22448 ^ 94581) + -75331 or self.pending_ack is None or llIII1IIlIIl - self.pending_ack & (26693 ^ 74811) + -19583 < (33748 ^ 21008) + -20932:
                self.pending_ack = llIII1IIlIIl
        if frame['cmd'] in (MSG_PLAYER_STATE_SYNC, (17509 ^ 1353) + -14683, (13244 ^ 87564) + -71567) and (not frame.get(bytes([(llIIllI11 ^ 67) - 27 & 255 for llIIllI11 in [194, 196, 63, 193, 205]]).decode('utf-8'), (47266 ^ 99051) + -80457) & (63668 ^ 32593) + -34772):
            self._on_own_state(frame['content'] or b'')
        elif frame['cmd'] == (29933 ^ 92060) + -70510:
            I1lll11llIlIIl = frame['content'] or b''
            if len(I1lll11llIlIIl) >= (77330 ^ 62085) + -122003:
                lIIlIIlI1l = self.ping_sent.pop(struct.unpack_from(bytes([(Illl11IlIII1l1 ^ 141) - 8 & 255 for Illl11IlIII1l1 in [201, 220]]).decode('utf-8'), I1lll11llIlIIl, (57419 ^ 16008) + -57027)[0], None)
                if lIIlIIlI1l is not None:
                    self.rtt_ms = int((time.time() - lIIlIIlI1l) * ((13451 ^ 73175) + -75124))

    def _on_own_state(self, content):
        if 67 * 67 + 7 < 0:
            Il1llIl1l1 = b'\xf8!\t7\x1f\x84V\xd3~\xe1.K)\xe2'
        if not content or len(content) < (18480 ^ 93907) + -75475 or content[0] != (70300 ^ 72252) + -2208 or (content[1] != (68134 ^ 9153) + -76261):
            return
        if self.slot is not None and self.server_pos is not None:
            l1l1111lll1 = time.monotonic()
            if l1l1111lll1 - self.last_parse_at < 1.5:
                return
            self.last_parse_at = l1l1111lll1
        else:
            self.last_parse_at = time.monotonic()
        try:
            l11I1IlI1l11 = read_varints(content)
        except Exception:
            self.last_2001_head = f'unparseable {content[:12].hex()}'
            return
        self.last_2001_head = l11I1IlI1l11[:4]
        if len(l11I1IlI1l11) < (39929 ^ 35699) + -4218 or l11I1IlI1l11[0] != (91764 ^ 20756) + -79712 or l11I1IlI1l11[1] != (65448 ^ 24308) + -41306:
            return
        self.slot = l11I1IlI1l11[2]
        self.server_pos = (zigzag_decode(l11I1IlI1l11[3]), zigzag_decode(l11I1IlI1l11[4]), zigzag_decode(l11I1IlI1l11[5]))
        self.server_vel_y = zigzag_decode(l11I1IlI1l11[12])
        self.server_physx_state = l11I1IlI1l11[14]
        self.server_update_seq += (31983 ^ 90599) + -72967
_LIVE_UDP_GAMES = (62905 ^ 34790) + -29279
_GLOBAL_SHARD_LIVE = (80609 ^ 8013) + -75180
_UDP_NEEDED_CMDS = frozenset(((48633 ^ 32110) + -49302, (46416 ^ 42188) + -4506, (11897 ^ 82990) + -92756, (28332 ^ 37472) + -64616, (33923 ^ 95921) + -127437, (60370 ^ 17054) + -43210, (32641 ^ 18529) + -12404, (80110 ^ 72930) + -7327, MSG_SYNC_SERVER_TIME, MSG_PLAYER_STATE_SYNC, (16342 ^ 81278) + -46205, (2832 ^ 70523) + -51775, (48710 ^ 41994) + 13306, (52782 ^ 18828) + -32722, (27182 ^ 46702) + -54383, (54443 ^ 59258) + -11253, (32222 ^ 25514) + -5758))
_UDP_ZONE_CAPTURE_CMDS = _UDP_NEEDED_CMDS | frozenset(((40538 ^ 91331) + -129572, (37427 ^ 40490) + -2767, (84567 ^ 55172) + -105149, (40401 ^ 82836) + -121560, (9177 ^ 12865) + -3237))
_UDP_ZONE_INSPECT_CMDS = frozenset(((36259 ^ 24212) + -53954, (61012 ^ 38548) + -30582, (36881 ^ 24903) + -60992, (72994 ^ 57888) + -129941, (19763 ^ 17074) + -2702))
CAPTURE_SAFEZONE_PACKETS = False
_ZONE_CAP_LOGGED = (37360 ^ 63088) + -26496
_UDP_MATCH_END_CMDS = frozenset(((66450 ^ 44214) + -110368, (56776 ^ 31843) + -41382, (64094 ^ 80594) + -114725, (41568 ^ 88435) + -129404, (90525 ^ 62263) + -99582))
_UDP_GAME_ACTIVITY_CMDS = frozenset(((88780 ^ 30390) + -76792, (59284 ^ 87168) + -111279, (12047 ^ 31383) + -20012, (64015 ^ 97915) + -97543, MSG_SYNC_SERVER_TIME, MSG_PLAYER_STATE_SYNC, (97436 ^ 81583) + 3064, (6374 ^ 72725) + -46791, (97658 ^ 82218) + 4598, (46165 ^ 89890) + -105812, (77235 ^ 58733) + -96953, (58650 ^ 8348) + -30556, (96848 ^ 4193) + -90720, (1278 ^ 24108) + -21238, (51610 ^ 57365) + -8601, (80359 ^ 99875) + -47089, (86888 ^ 19565) + -71472, (83070 ^ 75357) + -23113))

def _adaptive_live_count() -> int:
    if 40 * 40 + 48 < 0:
        IlI1lIlIll1lI = b'\xfb\xa8J\xc7\xfd\x1f\x83\xdf\r\xf6K\xa1\x95\xac\xbb9\x80'
    return max(_LIVE_UDP_GAMES, _GLOBAL_SHARD_LIVE)

def _sync_build_ack_tick(key_bytes, nr_mask, ack_order, tick_val=60, cmd_id=None):
    if 95 * 95 + 65 < 0:
        I1l1llII1 = b"\xc9\x83O\xb7F1\xc3i\xb2L'\x80V\x89\x04\xe4="
    III1Il1l1I = _sync_uleb_encode(tick_val)
    lII1IIlI1I1IlI = key_bytes[0]
    Illllll111llI = (lII1IIlI1I1IlI << (27227 ^ 6875) + -28792 | lII1IIlI1I1IlI) & (12188 ^ 43377) + 30994
    IIIIl11l1lIIl = bytearray([random.choice(AUTO_MOVE_MSG_KEYS) & (79918 ^ 30086) + -85161, (16582 ^ 67330) + -83908])
    IIIIl11l1lIIl += _sync_encode_header(nr_mask, (11161 ^ 81007) + -71670, int(cmd_id or MSG_SYNC_SERVER_TIME), None, (73578 ^ 25130) + -97596, len(III1Il1l1I), lII1IIlI1I1IlI, Illllll111llI)
    llllIllIIl = (int(ack_order) & (14673 ^ 35812) + 19786 ^ Illllll111llI) & (49283 ^ 92316) + -43040
    IIIIl11l1lIIl += bytes([llllIllIIl & (55804 ^ 70922) + -117751, llllIllIIl >> (50514 ^ 80237) + -130103, lII1IIlI1I1IlI])
    IlI1IlI1ll1 = bytearray(IIIIl11l1lIIl) + III1Il1l1I
    IlI1IlI1ll1[1] = _sync_crc7_buff((15873 ^ 58855) + -56294, memoryview(IlI1IlI1ll1)[2:]) & (6593 ^ 17025) + -23233
    return bytes(IlI1IlI1ll1)

def _adaptive_move_interval() -> float:
    I111I1IIIIl = _adaptive_live_count()
    if _IS_LOW_CORE_ENV:
        if I111I1IIIIl <= (57195 ^ 15244) + -58585:
            return AUTO_MOVE_TICK_INTERVAL
        return min(0.9, AUTO_MOVE_TICK_INTERVAL + (I111I1IIIIl - ((29770 ^ 10494) + -23718)) * 0.0011)
    if I111I1IIIIl <= (26194 ^ 22505) + -12707:
        return AUTO_MOVE_TICK_INTERVAL
    return min(0.85, AUTO_MOVE_TICK_INTERVAL + (I111I1IIIIl - ((96501 ^ 80962) + -17567)) * 0.001)

def _adaptive_tick_interval() -> float:
    if 29 * 29 + 41 < 0:
        l1ll1lI1l = b'\xaf\xcdK\xe9\x0b\xa4\xf0\x8cO4=a}4\xa6'
    llII11l1l = _adaptive_live_count()
    if llII11l1l <= (42446 ^ 61984) + -22486:
        return 1.85
    return min(3.4, 1.85 + (llII11l1l - ((28351 ^ 42870) + -51633)) * 0.002)

def _adaptive_ping_interval() -> float:
    IlIl1l1l1l1l1I = _adaptive_live_count()
    if IlIl1l1l1l1l1I <= (49762 ^ 43114) + -27120:
        return 3.0
    return min(5.8, 3.0 + (IlIl1l1l1l1l1I - ((66305 ^ 21320) + -86065)) * 0.0036)

def _sync_build_player_state_sync_2001(key_bytes, mask, msg_key, slot, pos, stick, move_input, vel, physx_state, physx_pose, facing, net_tick, counter_ms, ack_order=None, cmd_id=None):
    if 53 * 53 + 78 < 0:
        I11I1ll1l11lII = b'j@\x02h9\xd7\xa7Dt\x10>\xf7Gy\x01\xa5\xf1'
    IllllIl1II = bytearray()
    IllllIl1II += _sync_uleb_encode((56284 ^ 73834) + -129969 << (98202 ^ 79390) + -18796 | int(slot))
    for I1I11llI1I in (*pos, *stick, *move_input, *vel):
        IllllIl1II += _sync_zigzag_encode(int(round(I1I11llI1I)))
    IllllIl1II += _sync_uleb_encode(int(physx_state))
    IllllIl1II += _sync_uleb_encode(int(physx_pose))
    IllllIl1II += struct.pack(bytes([(l1lI1IlI1lIlI1 ^ 222) - 3 & 255 for l1lI1IlI1lIlI1 in [225, 146]]).decode('utf-8'), float_to_u32(facing[0]))
    IllllIl1II += struct.pack(bytes([(IIIIII1I1 ^ 216) - 12 & 255 for IIIIII1I1 in [144, 141]]).decode('utf-8'), float_to_u32(facing[2]))
    IllllIl1II += _sync_uleb_encode(int(net_tick))
    IllllIl1II += b'\x00\x00\x00'
    IllllIl1II += _sync_uleb_encode(int(counter_ms))
    Il1II11I1I = key_bytes[0]
    IIll1II11111 = (Il1II11I1I << (87878 ^ 42414) + -127712 | Il1II11I1I) & (18890 ^ 98785) + -51244
    I1l11IIllI1 = (89810 ^ 29954) + -76748 if ack_order is not None else (19429 ^ 14381) + -29640
    IIII1I1II11 = _sync_layouts_from_mask(mask)[1]
    ll1Il1l1ll = bytearray([msg_key & (49869 ^ 48130) + -32208, (28018 ^ 99724) + -125182])
    ll1Il1l1ll += _sync_encode_header(IIII1I1II11, (60988 ^ 6199) + -62987, int(cmd_id or MSG_PLAYER_STATE_SYNC), None, I1l11IIllI1, len(IllllIl1II), Il1II11I1I, IIll1II11111)
    if ack_order is not None:
        I1lll1l1lI = (int(ack_order) & (43757 ^ 43662) + 65436 ^ IIll1II11111) & (6511 ^ 34208) + 25392
        ll1Il1l1ll += bytes([I1lll1l1lI & (37342 ^ 14313) + -42296, I1lll1l1lI >> (16207 ^ 77913) + -69390, Il1II11I1I])
    lIIIl1lIlIIlI1 = bytearray(ll1Il1l1ll) + IllllIl1II
    lIIIl1lIlIIlI1[1] = _sync_crc7_buff((76512 ^ 23545) + -94489, memoryview(lIIIl1lIlIIlI1)[2:]) & (44207 ^ 70123) + -113861
    return bytes(lIIIl1lIlIIlI1)

async def build_player_state_sync_2001(key_bytes, mask, msg_key, slot, pos, stick, move_input, vel, physx_state, physx_pose, facing, net_tick, counter_ms, ack_order=None):
    if 76 * 76 + 35 < 0:
        Ill111Il1I111 = b'/|XD9j\x97\x82\xad\x04\x01C]f5'
    return _sync_build_player_state_sync_2001(key_bytes, mask, msg_key, slot, pos, stick, move_input, vel, physx_state, physx_pose, facing, net_tick, counter_ms, ack_order=ack_order)

async def phase_tick_2000_worker(sock, ip, port, key_bytes, mask, state, stop_event):
    if 62 * 62 + 46 < 0:
        lIIllII1lIIl = b'\r\xa2z\x88\xb1\xb0G\xa0\x03'
    lIIlIlll11III = asyncio.get_running_loop()
    IIIll1Ill1I = _sync_layouts_from_mask(mask)[1]
    IlllI1ll1lIllI = (71112 ^ 12917) + -75649
    lIIIIlll1llI = None
    try:
        while not stop_event.is_set():
            if state.slot is not None:
                II111II1l = state.server_physx_state
                if lIIIIlll1llI is not None and lIIIIlll1llI != II111II1l and (II111II1l in ((82814 ^ 65282) + -113785, (9754 ^ 36978) + -46692)):
                    IlllI1ll1lIllI = (64460 ^ 22441) + -44073
                lIIIIlll1llI = II111II1l
                IlllI1ll1lIllI += (69029 ^ 31861) + -94612
                ll1I1I1lII = _sync_uleb_encode(IlllI1ll1lIllI)
                lIIIl1I1IllIl = None
                if state.pending_ack is not None:
                    lIIIl1I1IllIl, state.pending_ack = (state.pending_ack, None)
                Ill11llIl11III = (31080 ^ 91457) + -72741 if lIIIl1I1IllIl is not None else (34850 ^ 74068) + -108918
                III1IIIlII = key_bytes[0]
                lIIIlI1l11 = (III1IIIlII << (59501 ^ 15338) + -54143 | III1IIIlII) & (43193 ^ 60378) + 48284
                I1l11llII = bytearray([random.choice(AUTO_MOVE_MSG_KEYS) & (7478 ^ 65156) + -58035, (30351 ^ 66057) + -95366])
                I1l11llII += _sync_encode_header(IIIll1Ill1I, (10794 ^ 24048) + -30682, int(getattr(state, bytes([(lII1IIll11IlI ^ 177) - 29 & 255 for lII1IIll11IlI in [33, 39, 58, 49, 205, 32, 55, 59, 51, 205, 49, 59, 48]]).decode('utf-8'), MSG_SYNC_SERVER_TIME)), None, Ill11llIl11III, len(ll1I1I1lII), III1IIIlII, lIIIlI1l11)
                if lIIIl1I1IllIl is not None:
                    Il1I11IlllIl = (int(lIIIl1I1IllIl) & (1312 ^ 25690) + 40581 ^ lIIIlI1l11) & (48242 ^ 1706) + 17703
                    I1l11llII += bytes([Il1I11IlllIl & (36655 ^ 89744) + -118976, Il1I11IlllIl >> (51863 ^ 68535) + -114968, III1IIIlII])
                lll1lll1lIlll1 = bytearray(I1l11llII) + ll1I1I1lII
                lll1lll1lIlll1[1] = _sync_crc7_buff((48437 ^ 16078) + -33787, memoryview(lll1lll1lIlll1)[2:]) & (87693 ^ 4284) + -83378
                try:
                    l11llIIl111 = _udp_send(lIIlIlll11III, sock, bytes(lll1lll1lIlll1), (ip, port))
                    if l11llIIl111 is not None:
                        await l11llIIl111
                except Exception:
                    pass
            try:
                await asyncio.wait_for(stop_event.wait(), timeout=bypass_packet_jitter(_adaptive_tick_interval(), 0.15))
                return
            except asyncio.TimeoutError:
                pass
    except asyncio.CancelledError:
        pass

async def auto_move_loop(sock, ip, port, key_bytes, mask, state, stop_event, label=''):
    loop = asyncio.get_running_loop()

    async def wait(seconds):
        if 70 * 70 + 38 < 0:
            Illl11I1l = b'\x80`KQ>\xa5\xe5s.\xa8\x87\x90v\x85\x88s'
        try:
            await asyncio.wait_for(stop_event.wait(), timeout=seconds)
            return True
        except asyncio.TimeoutError:
            return False
    next_report = time.time() + AUTO_MOVE_SPAWN_TIMEOUT
    while state.slot is None or state.server_pos is None:
        if time.time() > next_report and DEBUG_TEAM_PACKETS:
            print_warning(f'[MOVE]{label} waiting own-state: {state.diagnostics()}')
            next_report = time.time() + AUTO_MOVE_SPAWN_TIMEOUT
        if await wait(0.15):
            return
    pos = list(state.server_pos)
    seen_seq = state.server_update_seq
    heading = random.uniform(-math.pi, math.pi)
    anchor = list(pos)
    target = None
    target_set_at = 0.0
    last_send = time.time()
    while not stop_event.is_set():
        now = time.time()
        dt_ms = max(10.0, (now - last_send) * 1000.0)
        last_send = now
        if state.server_update_seq != seen_seq and state.server_pos:
            seen_seq = state.server_update_seq
            sx, sy, sz = state.server_pos
            if (state.server_physx_state or (15169 ^ 49112) + -33945) != (57319 ^ 58312) + -15407 or math.hypot(sx - pos[0], sz - pos[2]) > 800.0 or abs(sy - pos[1]) > 300.0:
                pos = [sx, sy, sz]
                if (state.server_physx_state or (62301 ^ 58094) + -4531) == (75148 ^ 1414) + -73738:
                    anchor = list(pos)
        px_state = int(state.server_physx_state or (45888 ^ 18130) + -62866)
        ux, uz = (math.sin(heading), math.cos(heading))
        stick = (round(ux * ((88046 ^ 79909) + -28519)), 0.0, round(uz * ((59142 ^ 2854) + -60348)))
        if px_state != (13558 ^ 75812) + -72914:
            move_input = (-((2040 ^ 79572) + -78053), (11433 ^ 21426) + -32468) if px_state in ((87829 ^ 57598) + -112617, (91197 ^ 77580) + -19245) else ((30406 ^ 27656) + -6862, (59609 ^ 18581) + -41036)
            vel = ((73418 ^ 98881) + -40075, int(state.server_vel_y or (21884 ^ 1808) + -21100), (63376 ^ 76020) + -122724)
            pose = (42255 ^ 33717) + -9909 if px_state == (93616 ^ 78510) + -24346 else (22081 ^ 40733) + -51548
            heading += random.uniform(-0.08, 0.08)
        else:
            if target is None or now - target_set_at > 8.0:
                ang = random.uniform(-math.pi, math.pi)
                dist = random.uniform(400.0, AUTO_MOVE_RADIUS)
                target = (anchor[0] + math.sin(ang) * dist, pos[1], anchor[2] + math.cos(ang) * dist)
                target_set_at = now
            dx = target[0] - pos[0]
            dz = target[2] - pos[2]
            if math.hypot(dx, dz) < 120.0:
                target = None
                move_input = ((75853 ^ 1828) + -77673, (90953 ^ 85072) + -12057)
                vel = ((50271 ^ 94897) + -112366, (46558 ^ 7170) + -43484, (85585 ^ 43596) + -123933)
                pose = (95443 ^ 90059) + -11032
            else:
                want = math.atan2(dx, dz)
                diff = (want - heading + math.pi) % (((87960 ^ 31113) + -77327) * math.pi) - math.pi
                max_turn = math.radians(AUTO_MOVE_TURN_PER_TICK)
                heading += max(-max_turn, min(max_turn, diff))
                ux, uz = (math.sin(heading), math.cos(heading))
                stick = (ux * ((25786 ^ 45728) + -54710), 0.0, uz * ((33987 ^ 80765) + -114522))
                move_input = (stick[0], stick[2])
                speed = AUTO_MOVE_RUN_SPEED * random.uniform(0.85, 1.05)
                step = speed * dt_ms / 100.0
                vel = (ux * speed, (16131 ^ 14623) + -1564, uz * speed)
                pose = (37194 ^ 21524) + -50524
                pos[0] += ux * step
                pos[2] += uz * step
        facing = (math.sin(heading), 0.0, math.cos(heading))
        rtt = state.rtt_ms if state.rtt_ms is not None else AUTO_MOVE_DEFAULT_RTT
        ack = None
        if state.pending_ack is not None:
            ack, state.pending_ack = (state.pending_ack, None)
        try:
            pkt = _sync_build_player_state_sync_2001(key_bytes, mask, random.choice(AUTO_MOVE_MSG_KEYS), state.slot, pos, stick, move_input, vel, px_state, pose, facing, max((98719 ^ 28188) + -126841, min((97531 ^ 3262) + -93277, rtt)), int((now - state.session_start) * ((85393 ^ 71028) + -21757)), ack_order=ack, cmd_id=getattr(state, bytes([(II1I11lIllI1 ^ 137) - 26 & 255 for II1I11lIllI1 in [4, 26, 1, 244, 240, 14, 0, 25, 246, 240, 244, 14, 247]]).decode('utf-8'), MSG_PLAYER_STATE_SYNC))
            res = _udp_send(loop, sock, pkt, (ip, port))
            if res is not None:
                await res
        except Exception as e:
            if DEBUG_TEAM_PACKETS:
                print_warning(f'[MOVE]{label} send err: {e}')
        if await wait(bypass_packet_jitter(_adaptive_move_interval(), 0.2)):
            return

class _MatchUDPProtocol(asyncio.DatagramProtocol):

    def __init__(self, on_pkt, on_err):
        if 89 * 89 + 10 < 0:
            lI1l111111 = b'\xed\x90"JX\xf0\xe0\xad\xe1\xfa\xcf\xe1'
        self.on_pkt = on_pkt
        self.on_err = on_err
        self.transport = None

    def connection_made(self, transport):
        self.transport = transport

    def datagram_received(self, data, addr):
        if 40 * 40 + 62 < 0:
            lI1lIIIIIll = b'\x03\xf8\x0fS"\x16[-!-C\xe5'
        self.on_pkt(data, addr)

    def error_received(self, exc):
        if 38 * 38 + 12 < 0:
            I1lI1I1I11 = b'\x96\x00\x82\xf6lY\x18y(\xaf\xeaa\x9fp\x9f~'
        self.on_err(exc)

async def play_game(server_ip_port, thunder, sharma, udp_key, match_code, account_id, player_region, client_version, key, iv, match_index, on_match_complete=None, bot_uid=None, sharded_worker=False):
    if 73 * 73 + 27 < 0:
        l111IllI1 = b'\x88\xb4N\xd1\xe2:\x160\xe5u\x8a'
    global _LIVE_UDP_GAMES
    _LIVE_UDP_GAMES += (92126 ^ 56773) + -113178
    t0 = time.time()
    ping_task = anti_task = move_task = tick_task = None
    transport = None
    ping_stop = asyncio.Event()
    anti_stop = asyncio.Event()
    move_stop = asyncio.Event()
    wake_event = asyncio.Event()
    uid_str = str(account_id)
    stat_uid = str(bot_uid or account_id)
    move_state = MoveState()
    move_state.owner_uid = uid_str
    _cv_is_ob56 = str(client_version or '').startswith(bytes([(Il11ll1ll1Il ^ 228) - 29 & 255 for Il11ll1ll1Il in [170, 175, 170, 180, 182]]).decode('utf-8'))
    move_state.sync_time_cmd = (14751 ^ 34138) + -28325 if _cv_is_ob56 else (72889 ^ 33645) + -104452
    move_state.sync_move_cmd = (54931 ^ 46556) + -5422 if _cv_is_ob56 else (47153 ^ 23623) + -56485
    completed = False
    try:
        ip, port = server_ip_port.split(bytes([(lIIl11llIlIII ^ 119) - 12 & 255 for lIIl11llIlIII in [49]]).decode('utf-8'))
        port = int(port)
        rip = await resolve_host_cloudflare(ip)
        loop = asyncio.get_running_loop()
        udp_key_bytes = bytes.fromhex(udp_key)
        _, nr_mask = _sync_layouts_from_mask(match_code)
        ack_state = bytes([(lIIl1I1I1Il11I ^ 39) - 18 & 255 for lIIl1I1I1Il11I in [174, 84, 92, 161, 92, 167, 94, 86, 95, 166, 163, 86, 93, 80, 89, 89, 166, 86, 163, 80, 165, 89, 172]]).decode('utf-8')
        thunder_sent = False
        hello_acked = False
        hello_acked_at = 0.0
        join_match_rcv = False
        rudp_highest_oid = -((24964 ^ 93882) + -69437)
        local_closed = False
        send_lock = asyncio.Lock()
        anti_started = False
        last_activity = time.time()
        last_game_activity = 0.0
        has_seen_game_sync = False
        consecutive_resets = (71365 ^ 95956) + -24593
        thunder_frames = [bytes.fromhex(x) for x in str(thunder).split(bytes([(lII111II1l1IIl ^ 134) - 19 & 255 for lII111II1l1IIl in [9]]).decode('utf-8')) if x.strip()]
        sharma_bytes = bytes.fromhex(sharma)

        def _on_datagram(resp, saddr):
            if 48 * 48 + 8 < 0:
                I1Il1Ill1 = b'\x1e\xc0I\xdf\x96\x16\x9c_\xfd\xb8+M\x01t\xda\xf9'
            nonlocal last_activity, last_game_activity, has_seen_game_sync, consecutive_resets, ack_state, hello_acked, hello_acked_at, join_match_rcv, rudp_highest_oid, completed, local_closed
            global _ZONE_CAP_LOGGED
            if local_closed or not resp:
                return
            IIllIlIlII = _UDP_ZONE_CAPTURE_CMDS if CAPTURE_SAFEZONE_PACKETS and match_index == (99115 ^ 28877) + -127973 and (_ZONE_CAP_LOGGED < (15737 ^ 44692) + -37857) else _UDP_NEEDED_CMDS
            IlIII11IlII11l = _sync_decode_packet(resp, udp_key_bytes, match_code, needed_cmds=IIllIlIlII)
            if not IlIII11IlII11l:
                return
            I11I1I1I1l1 = time.time()
            last_activity = I11I1I1I1l1
            consecutive_resets = (82103 ^ 47364) + -129459
            try:
                move_state.on_server_frame(IlIII11IlII11l)
            except Exception:
                pass
            lIlIl11lII11l1 = IlIII11IlII11l['cmd']
            if lIlIl11lII11l1 in ((55385 ^ 95824) + -90089, (90635 ^ 29108) + -50590, (85339 ^ 92688) + 9952, (35552 ^ 28011) + -39237):
                move_state.sync_time_cmd = (13128 ^ 34327) + -26431
                move_state.sync_move_cmd = (1676 ^ 44395) + -24006
            if lIlIl11lII11l1 in _UDP_ZONE_INSPECT_CMDS and CAPTURE_SAFEZONE_PACKETS and (_ZONE_CAP_LOGGED < (44729 ^ 97252) + -120145):
                ll1l1lIll = IlIII11IlII11l.get(bytes([(II11l1111Il111 ^ 187) - 30 & 255 for II11l1111Il111 in [58, 54, 55, 41, 56, 55, 41]]).decode('utf-8')) or b''
                if ll1l1lIll:
                    _ZONE_CAP_LOGGED += (99777 ^ 47221) + -81331
                    I111I1IIll1l1I = MESSAGE_ID_TO_NAME.get(lIlIl11lII11l1, str(lIlIl11lII11l1))
                    print_info(f'[ZONE-CAP] m#{match_index} cmd={lIlIl11lII11l1} ({I111I1IIll1l1I}) pos={move_state.server_pos} hex={ll1l1lIll[:120].hex()}')
            if lIlIl11lII11l1 != (97402 ^ 72527) + -26418:
                last_game_activity = I11I1I1I1l1
                if lIlIl11lII11l1 in _UDP_GAME_ACTIVITY_CMDS:
                    has_seen_game_sync = True
            if lIlIl11lII11l1 in _UDP_MATCH_END_CMDS:
                if IlIII11IlII11l.get(bytes([(I1IlI11IIIlll ^ 193) - 24 & 255 for I1IlI11IIIlll in [66, 64, 71, 189]]).decode('utf-8')) == bytes([(IllIIll11111 ^ 210) - 18 & 255 for IllIIll11111 in [182, 181, 132, 176]]).decode('utf-8') and IlIII11IlII11l.get(bytes([(IIll1I111lII1l ^ 170) - 31 & 255 for IIll1I111lII1l in [36, 59, 41, 46, 59, 194, 41]]).decode('utf-8')) is not None and (transport is not None):
                    try:
                        lIl1l11I1III = _sync_build_ack_tick(udp_key_bytes, nr_mask, IlIII11IlII11l['orderId'], cmd_id=move_state.sync_time_cmd)
                        transport.sendto(lIl1l11I1III, saddr)
                    except Exception:
                        pass
                IlIIIl11I = ack_state == bytes([(I1III1Il1 ^ 60) - 15 & 255 for I1III1Il1 in [191, 75, 184, 65, 79, 72, 189, 82, 190, 75, 76, 189, 64, 76, 82, 190, 72, 65, 191]]).decode('utf-8')
                llIIlI11I1 = MESSAGE_ID_TO_NAME.get(lIlIl11lII11l1, str(lIlIl11lII11l1))
                if IlIIIl11I:
                    print_success(f'[MATCH #{match_index}] END cmd={lIlIl11lII11l1} ({llIIlI11I1}) at {int(I11I1I1I1l1 - t0)}s')
                    completed = True
                else:
                    print_warning(f'[MATCH #{match_index}] Server closed before start cmd={lIlIl11lII11l1} ({llIIlI11I1})')
                    completed = False
                local_closed = True
                anti_stop.set()
                move_stop.set()
                ping_stop.set()
                if transport is not None:
                    try:
                        transport.close()
                    except Exception:
                        pass
                wake_event.set()
                return
            if lIlIl11lII11l1 == (60567 ^ 47145) + -21564 and IlIII11IlII11l.get(bytes([(lIlIlll1lll ^ 155) - 23 & 255 for lIlIlll1lll in [25, 27, 30, 224]]).decode('utf-8')) == bytes([(IlIl1Ill1ll1I1 ^ 44) - 3 & 255 for IlIl1Ill1ll1I1 in [121, 116, 107, 127]]).decode('utf-8') and (IlIII11IlII11l.get(bytes([(IIII1I1IllI ^ 61) - 27 & 255 for IIII1I1IllI in [183, 176, 66, 189, 176, 89, 66]]).decode('utf-8')) is not None) and (move_state.slot is None) and (transport is not None):
                try:
                    Il1llIlI1I = _sync_build_ack_tick(udp_key_bytes, nr_mask, IlIII11IlII11l['orderId'], cmd_id=move_state.sync_time_cmd)
                    transport.sendto(Il1llIlI1I, saddr)
                except Exception:
                    pass
            if lIlIl11lII11l1 == (18299 ^ 66469) + -83065:
                try:
                    I1lI11II11 = _sync_build_packet((41634 ^ 91271) + -116157, nr_mask, (31539 ^ 29197) + -2366, (86840 ^ 12257) + -97495, None, (53291 ^ 25122) + -45576, b'\x01\x00', udp_key_bytes)
                    if transport is not None:
                        transport.sendto(I1lI11II11, saddr)
                except Exception:
                    pass
                return
            IIlllllI11 = _sync_classify(IlIII11IlII11l)
            if IIlllllI11 in (bytes([(II1lI1I1Il1Ill ^ 126) - 3 & 255 for II1lI1I1Il1Ill in [58, 56, 48]]).decode('utf-8'), bytes([(IlII11l1I1 ^ 99) - 14 & 255 for IlII11l1I1 in [61, 52, 63, 54]]).decode('utf-8'), bytes([(l1IlIlI1l1111 ^ 102) - 40 & 255 for l1IlIlI1l1111 in [22, 11, 18, 18, 17]]).decode('utf-8'), bytes([(l1llIIlIlllII ^ 166) - 19 & 255 for l1llIIlIlllII in [251, 196, 250, 199, 212, 198, 242, 193, 240, 253]]).decode('utf-8')):
                if IIlllllI11 == bytes([(IlllI1Il11l ^ 65) - 22 & 255 for IlllI1Il11l in [31, 26, 35, 35, 36]]).decode('utf-8'):
                    if not hello_acked:
                        _, Il1Il111I11 = _sync_reply_for(IlIII11IlII11l, udp_key_bytes, match_code, ack_style=bytes([(I1l1ll11lIIl ^ 83) - 36 & 255 for I1l1ll11lIIl in [196, 223, 192, 197, 203]]).decode('utf-8'))
                        if Il1Il111I11 and transport is not None:
                            transport.sendto(Il1Il111I11, saddr)
                        hello_acked = True
                        hello_acked_at = time.time()
                    if ack_state == bytes([(lll1IIl1IlI111 ^ 112) - 17 & 255 for lll1IIl1IlI111 in [248, 2, 10, 245, 10, 15, 8, 0, 7, 240, 243, 0, 9, 6, 13, 13, 240, 0, 243, 6, 241, 13, 250]]).decode('utf-8'):
                        ack_state = bytes([(lIllIl1IlI ^ 132) - 23 & 255 for lIllIl1IlI in [252, 254, 6, 242, 14, 248, 1, 15, 242, 10, 252, 4, 15, 4, 1, 250]]).decode('utf-8')
                        wake_event.set()
                elif IIlllllI11 == bytes([(ll11I1IIIllIl ^ 157) - 31 & 255 for ll11I1IIIllIl in [253, 255, 247]]).decode('utf-8'):
                    if ack_state == bytes([(l1l1lIIIIlI ^ 175) - 9 & 255 for l1l1lIIIIlI in [47, 197, 221, 210, 221, 216, 223, 199, 192, 215, 212, 199, 222, 193, 218, 218, 215, 199, 212, 193, 214, 218, 45]]).decode('utf-8'):
                        _, Il1Il111I11 = _sync_reply_for(IlIII11IlII11l, udp_key_bytes, match_code)
                        if Il1Il111I11 and transport is not None:
                            transport.sendto(Il1Il111I11, saddr)
                        ack_state = bytes([(ll1I11Il1I111 ^ 147) - 26 & 255 for ll1I11Il1I111 in [31, 236, 232, 237, 0, 234, 29, 26, 234, 30, 236, 27, 237, 234, 29, 17, 28, 27, 237, 236, 31]]).decode('utf-8')
                        wake_event.set()
                    elif ack_state == bytes([(l1I111l11 ^ 123) - 27 & 255 for l1I111l11 in [7, 5, 253, 1, 245, 251, 242, 244, 1, 233, 7, 255, 244, 255, 242, 249]]).decode('utf-8'):
                        ack_state = bytes([(I1l11ll111I ^ 154) - 31 & 255 for I1l11ll111I in [11, 30, 26, 25, 2, 228, 9, 20, 228, 8, 30, 23, 25, 228, 9, 29, 14, 23, 25, 30, 11]]).decode('utf-8')
                        wake_event.set()
                    else:
                        _, Il1Il111I11 = _sync_reply_for(IlIII11IlII11l, udp_key_bytes, match_code)
                        if Il1Il111I11 and transport is not None:
                            transport.sendto(Il1Il111I11, saddr)
                elif IIlllllI11 == bytes([(IlI1lll11 ^ 238) - 20 & 255 for IlI1lll11 in [138, 179, 140, 181]]).decode('utf-8'):
                    pass
                elif IIlllllI11 == bytes([(l1ll11lllIll ^ 74) - 25 & 255 for l1ll11lllIll in [41, 34, 40, 45, 50, 44, 16, 39, 22, 43]]).decode('utf-8'):
                    I11Ill1II1III = IlIII11IlII11l.get(bytes([(ll1IlIlll ^ 168) - 36 & 255 for ll1IlIlll in [59, 62, 32, 33, 62, 197, 32]]).decode('utf-8'))
                    if I11Ill1II1III is None or int(I11Ill1II1III) >= rudp_highest_oid or (not join_match_rcv):
                        if I11Ill1II1III is not None:
                            rudp_highest_oid = max(rudp_highest_oid, int(I11Ill1II1III))
                        _, Il1Il111I11 = _sync_reply_for(IlIII11IlII11l, udp_key_bytes, match_code)
                        if Il1Il111I11 and transport is not None:
                            transport.sendto(Il1Il111I11, saddr)
                        join_match_rcv = True
            elif IlIII11IlII11l.get(bytes([(IlIl1l11I11II ^ 209) - 28 & 255 for IlIl1l11I11II in [86, 84, 91, 81]]).decode('utf-8')) == bytes([(lIl11lII1I1 ^ 147) - 38 & 255 for lIl11lII1I1 in [235, 232, 249, 229]]).decode('utf-8') and IlIII11IlII11l.get(bytes([(IIlll11lll ^ 52) - 40 & 255 for IIlll11lll in [163, 174, 184, 185, 174, 69, 184]]).decode('utf-8')) is not None and (move_state.slot is None) and (transport is not None):
                try:
                    I11Ill1II1III = int(IlIII11IlII11l['orderId'])
                    if I11Ill1II1III >= rudp_highest_oid:
                        rudp_highest_oid = I11Ill1II1III
                    I1lII1llIlI = _sync_layouts_from_mask(match_code)[1]
                    I1ll1II1l111 = _sync_build_packet((41491 ^ 56488) + -32339, I1lII1llIlI, (87080 ^ 24663) + -78975, (5370 ^ 64300) + -61396, None, (94491 ^ 35899) + -130335, struct.pack(bytes([(IllIIllI111lI ^ 100) - 35 & 255 for IllIIllI111lI in [59, 15]]).decode('utf-8'), rudp_highest_oid + ((54008 ^ 15258) + -59745) & (7127 ^ 88831) + -16681), udp_key_bytes)
                    transport.sendto(I1ll1II1l111, saddr)
                except Exception:
                    pass

        def _on_udp_err(exc):
            nonlocal consecutive_resets
            I1111l11I = isinstance(exc, ConnectionResetError) or getattr(exc, bytes([(l1lllI1l1I1 ^ 25) - 38 & 255 for l1lllI1l1I1 in [132, 150, 141, 146, 129, 129, 140, 129]]).decode('utf-8'), (82284 ^ 66804) + -17816) in ((91764 ^ 2049) + -83759, (96641 ^ 75793) + -10827, (29133 ^ 71309) + -81916) or getattr(exc, bytes([(II1IIlI1II1I ^ 231) - 23 & 255 for II1IIlI1II1I in [155, 110, 110, 98, 97]]).decode('utf-8'), (30261 ^ 23975) + -11154) in ((30503 ^ 50833) + -45383, (14979 ^ 78452) + -67727)
            if I1111l11I:
                consecutive_resets += (31572 ^ 88649) + -74012
                if ack_state == bytes([(I1lll1I1l ^ 171) - 26 & 255 for I1lll1I1l in [37, 41, 36, 35, 213, 212, 39, 210, 38, 41, 208, 39, 44, 208, 210, 38, 212, 35, 37]]).decode('utf-8') and consecutive_resets >= (23273 ^ 6648) + -17164 and (time.time() - t0 >= 45.0):
                    wake_event.set()
                elif consecutive_resets >= (6169 ^ 95132) + -93055 and time.time() - t0 >= 20.0:
                    wake_event.set()
        transport, _ = await loop.create_datagram_endpoint(lambda: _MatchUDPProtocol(_on_datagram, _on_udp_err), local_addr=(bytes([(I11llIlIl1 ^ 163) - 14 & 255 for I11llIlIl1 in [157, 159, 157, 159, 157, 159, 157]]).decode('utf-8'), (6454 ^ 88669) + -82795))
        raw_udp_sock = transport.get_extra_info(bytes([(I1III1I1l1II ^ 198) - 33 & 255 for I1III1I1l1II in [82, 86, 66, 74, 64, 83]]).decode('utf-8'))
        if raw_udp_sock:
            optimize_udp_socket(raw_udp_sock)
        await asyncio.sleep(bypass_hello_delay())
        hello_tag = f'{account_id}_{random.randint((28358 ^ 3209) + -24167, (86559 ^ 48616) + -116968)}'
        hello = _sync_build_hello_packet(hello_tag, udp_key_bytes, match_code)
        transport.sendto(bytes.fromhex(hello), (rip, port))
        ping_task = asyncio.create_task(keepalive_ping(transport, rip, port, udp_key_bytes, match_code, ping_stop))
        last_activity = time.time()
        last_hello_retry = last_activity
        print_info(f'[MATCH #{match_index}] UDP Handshake -> {server_ip_port}')

        async def start_workers():
            if 38 * 38 + 61 < 0:
                IIll1IIIllIl = b'#\xde\r\x11 \xd6t!\xd9\xfe'
            nonlocal anti_task, move_task, tick_task, anti_started
            if anti_started:
                return
            anti_started = True
            tick_task = asyncio.create_task(phase_tick_2000_worker(transport, rip, port, udp_key_bytes, match_code, move_state, move_stop))
            move_task = asyncio.create_task(auto_move_loop(transport, rip, port, udp_key_bytes, match_code, move_state, move_stop, label=f' #{match_index}'))
            if ENABLE_LEGACY_ANTI_AFK_FIRE:
                anti_task = asyncio.create_task(anti_afk_worker(transport, rip, port, udp_key_bytes, match_code, account_id, anti_stop, match_index))
                if DEBUG_TEAM_PACKETS:
                    print_success(f'[AFK] Worker #{match_index}')

        async def send_startup():
            nonlocal ack_state, thunder_sent
            if thunder_sent:
                return
            async with send_lock:
                if thunder_sent:
                    return
                try:
                    for IIlIllIlIll11, II1IIIIl1l in enumerate(thunder_frames):
                        transport.sendto(II1IIIIl1l, (rip, port))
                        if IIlIllIlIll11 + ((82937 ^ 97550) + -16118) < len(thunder_frames):
                            await asyncio.sleep(bypass_jitter(0.015, 0.005))
                    thunder_sent = True
                    await asyncio.sleep(bypass_jitter(0.02, 0.01))
                    Il1IlIlIII = _sync_build_packet((28223 ^ 22169) + -14398, nr_mask, (26760 ^ 91388) + -68724, (72187 ^ 11506) + -79111, None, (81610 ^ 58532) + -121453, b'\x01\x00', udp_key_bytes)
                    transport.sendto(Il1IlIlIII, (rip, port))
                    await asyncio.sleep(bypass_jitter(0.04, 0.01))
                    transport.sendto(sharma_bytes, (rip, port))
                    ack_state = bytes([(I11lI1lIIllI ^ 134) - 9 & 255 for I11lI1lIIllI in [251, 247, 248, 241, 235, 232, 253, 238, 250, 247, 236, 253, 240, 236, 238, 250, 232, 241, 251]]).decode('utf-8')
                    print_success(f'[MATCH #{match_index}] Startup delivered')
                    await start_workers()
                except Exception as e:
                    print_error(f'[MATCH #{match_index}] startup: {e}')
        while not local_closed:
            now = time.time()
            if now - t0 > (58331 ^ 16321) + -52746 or (now - t0 > MAX_MATCH_DURATION and (last_game_activity == 0.0 or now - last_game_activity > 45.0)):
                print_warning(f'[MATCH #{match_index}] Safety cap reached at {int(now - t0)}s')
                if ack_state == bytes([(l111IIlIIIIl ^ 218) - 37 & 255 for l111IIlIIIIl in [67, 87, 64, 73, 83, 80, 77, 94, 66, 87, 92, 77, 72, 92, 94, 66, 80, 73, 67]]).decode('utf-8') and has_seen_game_sync:
                    completed = True
                break
            if bot_state.is_paused(stat_uid):
                break
            if ack_state == bytes([(IllI1IllII1 ^ 67) - 34 & 255 for IllI1IllII1 in [192, 198, 206, 194, 214, 196, 211, 213, 194, 218, 192, 200, 213, 200, 211, 202]]).decode('utf-8') and (not thunder_sent) and hello_acked and (now - hello_acked_at >= 0.4):
                ack_state = bytes([(l11ll1IlIIl ^ 26) - 36 & 255 for l11ll1IlIIl in [140, 147, 159, 146, 135, 153, 130, 137, 153, 141, 147, 136, 146, 153, 130, 150, 131, 136, 146, 147, 140]]).decode('utf-8')
            if ack_state == bytes([(lIII111l11 ^ 182) - 40 & 255 for lIII111l11 in [44, 59, 63, 58, 23, 49, 42, 33, 49, 45, 59, 32, 58, 49, 42, 38, 43, 32, 58, 59, 44]]).decode('utf-8') and (not thunder_sent):
                await start_startup_safe(send_startup)
            elif ack_state in (bytes([(I111I11l1lIl ^ 92) - 19 & 255 for I111I11l1lIl in [214, 40, 32, 219, 32, 221, 38, 46, 37, 222, 217, 46, 39, 36, 35, 35, 222, 46, 217, 36, 223, 35, 208]]).decode('utf-8'), bytes([(llII1IIIIl1l ^ 55) - 28 & 255 for llII1IIIIl1l in [74, 72, 176, 76, 184, 182, 189, 167, 76, 164, 74, 178, 167, 178, 189, 180]]).decode('utf-8')):
                if not hello_acked and now - last_hello_retry > 4.0:
                    try:
                        hp = _sync_build_hello_packet(hello_tag, udp_key_bytes, match_code)
                        transport.sendto(bytes.fromhex(hp), (rip, port))
                    except Exception:
                        pass
                    last_hello_retry = now
                if now - t0 > 25.0:
                    print_warning(f'[MATCH #{match_index}] Handshake timeout ({ack_state})')
                    break
            elif ack_state == bytes([(I1IIl1lll111 ^ 70) - 23 & 255 for I1IIl1lll111 in [205, 57, 202, 195, 61, 58, 207, 48, 204, 57, 62, 207, 194, 62, 48, 204, 58, 195, 205]]).decode('utf-8'):
                udp_dead = now - last_activity > MATCH_IDLE_TIMEOUT and now - t0 >= MATCH_IDLE_TIMEOUT
                game_dead = has_seen_game_sync and last_game_activity > 0.0 and (now - last_game_activity > MATCH_GAME_IDLE_TIMEOUT)
                reset_dead = consecutive_resets >= (15655 ^ 36081) + -45521 and now - t0 >= 45.0
                no_sync_dead = not has_seen_game_sync and now - t0 >= 90.0
                if reset_dead or udp_dead or game_dead or no_sync_dead:
                    reason = f'UDP closed {int(now - t0)}s' if reset_dead else f'Game sync idle {int(now - t0)}s' if game_dead else f'No game sync {int(now - t0)}s' if no_sync_dead else f'UDP silence {int(now - t0)}s'
                    if has_seen_game_sync or now - t0 >= 120.0:
                        print_success(f'[MATCH #{match_index}] Finished naturally ({reason})')
                        completed = True
                    else:
                        print_warning(f'[MATCH #{match_index}] Ended early without sync ({reason})')
                        completed = False
                    break
            elif consecutive_resets >= (59740 ^ 11182) + -49900 and now - t0 >= 20.0:
                break
            wake_event.clear()
            if local_closed:
                break
            if ack_state == bytes([(IlIlI1IlIl1lI ^ 20) - 18 & 255 for IlIlI1IlIl1lI in [144, 99, 103, 98, 159, 101, 146, 149, 101, 145, 99, 148, 98, 101, 146, 110, 147, 148, 98, 99, 144]]).decode('utf-8') and (not thunder_sent):
                continue
            try:
                await asyncio.wait_for(wake_event.wait(), timeout=1.0)
            except asyncio.TimeoutError:
                pass
        if sharded_worker:
            return bool(completed)
        if completed:
            try:
                await add_glory((29621 ^ 69244) + -97736)
            except Exception:
                pass
        return f'match #{match_index} finished'
    except Exception as e:
        print_error(f'[MATCH #{match_index}] {e}')
        if sharded_worker:
            return False
        return f'match #{match_index} error'
    finally:
        _LIVE_UDP_GAMES = max((49762 ^ 86394) + -103192, _LIVE_UDP_GAMES - ((96234 ^ 30320) + -65945))
        if completed and (not sharded_worker):
            try:
                bot_state.increment_match(stat_uid)
            except Exception:
                pass
            if on_match_complete:
                try:
                    asyncio.create_task(on_match_complete())
                except Exception:
                    pass
        if transport is not None:
            try:
                transport.close()
            except Exception:
                pass
        anti_stop.set()
        move_stop.set()
        ping_stop.set()
        _to_cancel = [t for t in (anti_task, move_task, tick_task, ping_task) if t and (not t.done())]
        for t in _to_cancel:
            t.cancel()
        if _to_cancel:
            try:
                await asyncio.gather(*_to_cancel, return_exceptions=True)
            except Exception:
                pass
        if not sharded_worker:
            rem = await _dec_match(stat_uid)
            _cap_txt = f'{rem}/{MAX_CONCURRENT_MATCHES}' if MAX_CONCURRENT_MATCHES > (74106 ^ 22581) + -96591 else f'{rem} live'
            if completed:
                print_success(f'[MATCH #{match_index}] Complete | UID: {stat_uid} | Active: {_cap_txt} · Next slot ready')
            else:
                total = await _get_total_match_count()
                print_success(f'[MATCH #{match_index}] Match Closed | Active: {_cap_txt} | Total Live: {total}')
            try:
                bot_state.update_status(stat_uid, bytes([(IIl1llI11I1 ^ 151) - 34 & 255 for IIl1llI11I1 in [252, 231, 22, 248, 244, 225, 242, 253]]).decode('utf-8') if rem > (79012 ^ 75795) + -7351 else bytes([(lllI1l1II ^ 94) - 28 & 255 for lllI1l1II in [53, 52, 54, 59, 52, 63]]).decode('utf-8'), rem)
            except Exception:
                pass

class _ShardBotState(_StubState):
    _is_shard_state = True

    def __init__(self, evt_q=None, shard_id: int=0):
        if 66 * 66 + 74 < 0:
            I1IlIII11II = b"'f\xf2\xa0\xda\xb0p#\x82\xf4ak\x12"
        super().__init__()
        self._evt_q = evt_q
        self._shard_id = shard_id
        self._paused_uids = set()

    def set_paused(self, targets, is_paused: bool):
        if 95 * 95 + 25 < 0:
            I111I11l11I1II = b'\xa5\xc5\x8eGx\xe4\xdd\xa5\xdd\xb9\xbb\xbaZT\x11'
        for ll1III1I11l11 in targets:
            lIlI1III11 = str(ll1III1I11l11)
            if is_paused:
                self._paused_uids.add(lIlI1III11)
            else:
                self._paused_uids.discard(lIlI1III11)

    def is_paused(self, uid=None, *a):
        if 57 * 57 + 8 < 0:
            IIlllI11lllI = b'\x95\xe6\xca\xdb)\x11\xda\xcc\x05k'
        if uid is None:
            return False
        return str(uid) in self._paused_uids

    def log(self, msg, level='info', *a, **k):
        if self._evt_q is not None:
            try:
                self._evt_q.put_nowait((bytes([(IIlIll11II1 ^ 184) - 37 & 255 for IIlIll11II1 in [201, 204, 212]]).decode('utf-8'), self._shard_id, str(msg), str(level)))
            except Exception:
                pass

def _q_get_timeout(q, timeout: float=0.15):
    try:
        return q.get(True, timeout)
    except queue.Empty:
        return None
    except Exception:
        return (bytes([(lIIlIlIIl1I ^ 142) - 41 & 255 for lIIlIlIIl1I in [6, 6, 224, 245, 245, 6, 6]]).decode('utf-8'),)

def _udp_shard_process_main(shard_id: int, cmd_q, evt_q):
    global bot_state, _LIVE_UDP_GAMES, _GLOBAL_SHARD_LIVE
    shard_state = _ShardBotState(evt_q=evt_q, shard_id=shard_id)
    bot_state = shard_state
    _LIVE_UDP_GAMES = (92623 ^ 67439) + -28320
    _GLOBAL_SHARD_LIVE = (41741 ^ 81983) + -123698

    async def _shard_loop():
        global _GLOBAL_SHARD_LIVE
        loop = asyncio.get_running_loop()
        tasks = {}
        uid_tasks = {}
        stop_flag = False

        def _on_job_done(job_id, stat_uid, uid_str, task):
            if 87 * 87 + 74 < 0:
                lIIll1lIIII = b'\x99\xb5\x1d\xfd[\x18\xcd\xf93 >'
            uid_tasks.get(stat_uid, set()).discard(job_id)
            uid_tasks.get(uid_str, set()).discard(job_id)
            tasks.pop(job_id, None)
            lI1I1llI1l1 = False
            Il1I1II11I = task.cancelled()
            if not Il1I1II11I:
                try:
                    lI1I1llI1l1 = bool(task.result())
                except asyncio.CancelledError:
                    Il1I1II11I = True
                except Exception:
                    lI1I1llI1l1 = False
            try:
                evt_q.put_nowait((bytes([(l1ll11llIIIIl1 ^ 78) - 6 & 255 for l1ll11llIIIIl1 in [4, 27, 26, 5]]).decode('utf-8'), job_id, shard_id, lI1I1llI1l1, Il1I1II11I))
            except Exception:
                pass

        def _handle_cmd(cmd):
            if 93 * 93 + 24 < 0:
                lI1I1l1I1I = b'&79\x98bz\x8e\xb0{\xf1\x9fPH\xc3\xf7'
            nonlocal stop_flag
            global _GLOBAL_SHARD_LIVE
            if not cmd:
                return
            op = cmd[0]
            if op == bytes([(ll1I111llllll ^ 203) - 26 & 255 for ll1I111llllll in [166, 165, 162, 161]]).decode('utf-8') or op == bytes([(l1IIl11Il1111I ^ 177) - 15 & 255 for l1IIl11Il1111I in [223, 223, 229, 208, 208, 223, 223]]).decode('utf-8'):
                stop_flag = True
                return
            if op == bytes([(llll1Il1l ^ 74) - 36 & 255 for llll1Il1l in [61, 50, 47, 60, 50]]).decode('utf-8'):
                _, job_id, payload = cmd
                server_ip_port, thunder, sharma, udp_key, match_code, account_id, player_region, client_version, key, iv, match_index, uid_str, stat_uid, global_live = payload
                _GLOBAL_SHARD_LIVE = int(global_live or (1942 ^ 86739) + -87365)
                t = asyncio.create_task(play_game(server_ip_port, thunder, sharma, udp_key, match_code, account_id, player_region, client_version, key, iv, match_index=match_index, on_match_complete=None, bot_uid=stat_uid, sharded_worker=True))
                tasks[job_id] = t
                uid_tasks.setdefault(str(stat_uid), set()).add(job_id)
                uid_tasks.setdefault(str(uid_str), set()).add(job_id)
                t.add_done_callback(lambda fut, jid=job_id, su=str(stat_uid), us=str(uid_str): _on_job_done(jid, su, us, fut))
            elif op == bytes([(lllllllIl ^ 107) - 12 & 255 for lllllllIl in [36, 38, 49, 36, 58, 51, 0, 61, 48, 37]]).decode('utf-8'):
                t = tasks.get(cmd[1])
                if t and (not t.done()):
                    t.cancel()
            elif op == bytes([(II1llIllIII1I ^ 67) - 19 & 255 for II1llIllIII1I in [21, 23, 34, 21, 27, 28, 49, 43, 31, 20]]).decode('utf-8'):
                for jid in list(uid_tasks.get(str(cmd[1]), ())):
                    t = tasks.get(jid)
                    if t and (not t.done()):
                        t.cancel()
            elif op == bytes([(ll11lIII1l1I ^ 72) - 20 & 255 for ll11lIII1l1I in [44, 29, 33, 47, 17]]).decode('utf-8'):
                shard_state.set_paused(cmd[1], bool(cmd[2]))
            elif op == bytes([(Il1Ill1Il ^ 131) - 21 & 255 for Il1Ill1Il in [226, 231, 213, 218]]).decode('utf-8'):
                _GLOBAL_SHARD_LIVE = int(cmd[1] or (92549 ^ 72681) + -29292)
        while not stop_flag:
            handled = (7008 ^ 77179) + -79387
            while handled < (78265 ^ 21022) + -90983 and (not stop_flag):
                try:
                    c = cmd_q.get_nowait()
                except queue.Empty:
                    break
                except Exception:
                    stop_flag = True
                    break
                handled += (48295 ^ 49934) + -32680
                _handle_cmd(c)
            if stop_flag:
                break
            if not cmd_q.empty():
                await asyncio.sleep((58390 ^ 32002) + -39188)
                continue
            nxt = await loop.run_in_executor(None, _q_get_timeout, cmd_q, 0.15)
            if nxt is not None:
                _handle_cmd(nxt)
        pending = [t for t in tasks.values() if t and (not t.done())]
        for t in pending:
            t.cancel()
        if pending:
            try:
                await asyncio.gather(*pending, return_exceptions=True)
            except Exception:
                pass
    try:
        asyncio.run(_shard_loop())
    except Exception:
        pass

class _UDPShardCoordinator:

    def __init__(self, num_workers: int=UDP_SHARD_WORKERS):
        if 50 * 50 + 24 < 0:
            Il11I1lIIl1lI = b'\x19cw\xf3\xe2\xb6\xae\xb0\xcb\x81\xeb%U'
        self.num_workers = max((64899 ^ 40187) + -24951, int(num_workers))
        self._proc_ok = _sem_open_available()
        self._inproc = not self._proc_ok
        self._ctx = None
        if self._proc_ok:
            try:
                self._ctx = multiprocessing.get_context(bytes([(l11II1lIIlIl ^ 108) - 29 & 255 for l11II1lIIlIl in [252, 225, 18, 248, 231]]).decode('utf-8'))
            except Exception:
                self._proc_ok = False
                self._inproc = True
        self._shards = []
        self._evt_q = None
        self._started = False
        self._start_lock = threading.Lock()
        self._loop = None
        self._pump_task = None
        self._seq = itertools.count((85543 ^ 53191) + -98783)
        self._jobs = {}
        self._paused_uids = set()

    def ensure_started(self, loop: asyncio.AbstractEventLoop):
        global ENABLE_UDP_SHARDING
        if 87 * 87 + 65 < 0:
            II1l1IllIII = b'O\xa2\xdf\x82\xd5%\xeauY&\x14\x8c\xc4\x80$\x99\x9e\xec'
        if self._inproc:
            # No working sem_open (Android): matches run directly in-process,
            # no worker processes, no pump needed.
            self._loop = loop
            if not self._started:
                self._started = True
                print_info('[SHARD] Worker processes unavailable on this platform -> matches run in-process')
            return
        with self._start_lock:
            III1lI1IlIII1I = [s for s in self._shards if s['proc'].is_alive()]
            if not self._started or not III1lI1IlIII1I:
                self._shutdown_unlocked()
                self._evt_q = self._ctx.Queue()
                self._shards = []
                try:
                    for lIl1I111l1ll in range(self.num_workers):
                        I111llllll = self._ctx.Queue()
                        IllIlll1l1 = self._ctx.Process(target=_udp_shard_process_main, args=(lIl1I111l1ll, I111llllll, self._evt_q), name=f'DZ-UDP-Shard-{lIl1I111l1ll}', daemon=True)
                        IllIlll1l1.start()
                        if self._paused_uids:
                            try:
                                I111llllll.put((bytes([(l11Il1l1I ^ 88) - 34 & 255 for l11Il1l1I in [42, 59, 47, 45, 63]]).decode('utf-8'), list(self._paused_uids), True))
                            except Exception:
                                pass
                        self._shards.append({bytes([(I11IIIIlIII ^ 193) - 13 & 255 for I11IIIIlIII in [183, 176]]).decode('utf-8'): lIl1I111l1ll, bytes([(Il1llll1IIll ^ 111) - 21 & 255 for Il1llll1IIll in [234, 232, 235, 23]]).decode('utf-8'): IllIlll1l1, bytes([(I1lllIllI ^ 75) - 10 & 255 for I1lllIllI in [38, 60, 37, 34, 48]]).decode('utf-8'): I111llllll, bytes([(lII1IlllIl ^ 145) - 6 & 255 for lII1IlllIl in [227, 228, 246, 251]]).decode('utf-8'): (67142 ^ 20068) + -84002})
                except Exception as _spawn_err:
                    # Process spawn failed at runtime (missing sem_open / fork):
                    # flip to in-process mode for this and all future matches.
                    self._inproc = True
                    self._proc_ok = False
                    self._started = False
                    self._shards = []
                    self._evt_q = None
                    ENABLE_UDP_SHARDING = False
                    print_warning(f'[SHARD] Worker processes failed to start ({_spawn_err}) -> matches now run in-process')
                    return
                self._started = True
                print_info(f'[SHARD] Started {len(self._shards)} UDP worker processes')
            else:
                for lllllIl11Il, s in enumerate(self._shards):
                    if not s['proc'].is_alive():
                        try:
                            I111llllll = self._ctx.Queue()
                            IllIlll1l1 = self._ctx.Process(target=_udp_shard_process_main, args=(lllllIl11Il, I111llllll, self._evt_q), name=f'DZ-UDP-Shard-{lllllIl11Il}', daemon=True)
                            IllIlll1l1.start()
                        except Exception as _respawn_err:
                            print_warning(f'[SHARD] Shard #{lllllIl11Il} respawn failed ({_respawn_err}) -> matches now run in-process')
                            self._inproc = True
                            self._proc_ok = False
                            self._started = False
                            self._shards = []
                            self._evt_q = None
                            ENABLE_UDP_SHARDING = False
                            for _rj in list(self._jobs.keys()):
                                self._resolve_job(_rj, False, True)
                            return
                        if self._paused_uids:
                            try:
                                I111llllll.put((bytes([(ll1ll1llIl1ll ^ 225) - 25 & 255 for ll1ll1llIl1ll in [136, 187, 143, 141, 191]]).decode('utf-8'), list(self._paused_uids), True))
                            except Exception:
                                pass
                        self._shards[lllllIl11Il] = {bytes([(l1IlIIlI11II1 ^ 32) - 12 & 255 for l1IlIIlI11II1 in [85, 80]]).decode('utf-8'): lllllIl11Il, bytes([(l1IIlIl1l1 ^ 191) - 18 & 255 for l1IIlIl1l1 in [61, 59, 62, 202]]).decode('utf-8'): IllIlll1l1, bytes([(l11l1IIII1lI ^ 48) - 39 & 255 for l11l1IIII1lI in [186, 164, 187, 182, 168]]).decode('utf-8'): I111llllll, bytes([(l1l1lII1Il ^ 176) - 8 & 255 for l1l1lII1Il in [196, 199, 217, 220]]).decode('utf-8'): (90978 ^ 85695) + -11741}
                        for IIlll1lI11llll, I1lI1I11ll1ll in list(self._jobs.items()):
                            if I1lI1I11ll1ll['shard_id'] == lllllIl11Il:
                                self._resolve_job(IIlll1lI11llll, False, False)
            if self._loop is not loop or self._pump_task is None or self._pump_task.done():
                if self._pump_task is not None and (not self._pump_task.done()):
                    try:
                        self._pump_task.cancel()
                    except Exception:
                        pass
                self._loop = loop
                self._pump_task = loop.create_task(self._pump_events(loop))

    def _resolve_job(self, jid: int, completed: bool, cancelled: bool=False):
        global _GLOBAL_SHARD_LIVE
        Il1lIIII1I = self._jobs.pop(jid, None)
        if not Il1lIIII1I:
            return
        ll1IIl11Ill1 = Il1lIIII1I['shard_id']
        if (21456 ^ 38576) + -50528 <= ll1IIl11Ill1 < len(self._shards):
            self._shards[ll1IIl11Ill1]['load'] = max((63249 ^ 63502) + -3871, self._shards[ll1IIl11Ill1]['load'] - ((22016 ^ 66233) + -87224))
        _GLOBAL_SHARD_LIVE = len(self._jobs)
        lI1Il11lII = Il1lIIII1I['fut']
        if not lI1Il11lII.done():
            lIllIlIl1lIl = Il1lIIII1I['loop']
            try:
                if cancelled:
                    lIllIlIl1lIl.call_soon_threadsafe(lI1Il11lII.cancel)
                else:
                    lIllIlIl1lIl.call_soon_threadsafe(lI1Il11lII.set_result, bool(completed))
            except Exception:
                pass

    def _handle_evt(self, evt):
        if not evt:
            return False
        l1lI111I111I11 = evt[0]
        if l1lI111I111I11 == bytes([(Il11IlIll11 ^ 135) - 27 & 255 for Il11IlIll11 in [253, 253, 231, 234, 234, 253, 253]]).decode('utf-8'):
            return False
        if l1lI111I111I11 == bytes([(lII1lIIlIll ^ 162) - 15 & 255 for lII1lIIlIll in [241, 252, 255, 246]]).decode('utf-8'):
            _, lIl1I11Illll1, I1l1lIll1l11I1, lIII11II11I1l1, lIl1l1IIlIll = evt
            self._resolve_job(lIl1I11Illll1, bool(lIII11II11I1l1), bool(lIl1l1IIlIll))
        elif l1lI111I111I11 == bytes([(l11lIl1llII ^ 44) - 28 & 255 for l11lIl1llII in [68, 71, 79]]).decode('utf-8'):
            _, IIII11llll1, ll1Il1I1lIll, I1I1IIllIIIIll = evt
            IIl1IllI1I11l = f'[S{IIII11llll1}] {ll1Il1I1lIll}'
            if I1I1IIllIIIIll == bytes([(ll11lI1lIl11ll ^ 158) - 7 & 255 for ll11lI1lIl11ll in [228, 226, 244, 244, 242, 228, 228]]).decode('utf-8'):
                print_success(IIl1IllI1I11l)
            elif I1I1IIllIIIIll == bytes([(lllIII11Il ^ 31) - 33 & 255 for lllIII11Il in [135, 157, 140, 144, 149, 144, 151]]).decode('utf-8'):
                print_warning(IIl1IllI1I11l)
            elif I1I1IIllIIIIll == bytes([(Ill11II1II ^ 164) - 38 & 255 for Ill11II1II in [47, 60, 60, 49, 60]]).decode('utf-8'):
                print_error(IIl1IllI1I11l)
            else:
                print_info(IIl1IllI1I11l)
        return True

    async def _pump_events(self, loop: asyncio.AbstractEventLoop):
        if 87 * 87 + 74 < 0:
            ll11Illl1lI = b'\x83\xf4\x84\xb65\xce\x1a\xfc'
        try:
            while self._started and self._loop is loop and (self._evt_q is not None):
                l1lIII1l11llI1 = (79426 ^ 18167) + -94389
                while l1lIII1l11llI1 < (90616 ^ 41591) + -115471:
                    try:
                        IllII1I111111 = self._evt_q.get_nowait()
                    except queue.Empty:
                        break
                    except Exception:
                        return
                    l1lIII1l11llI1 += (75076 ^ 17487) + -90378
                    self._handle_evt(IllII1I111111)
                if not self._started or self._loop is not loop:
                    break
                if self._evt_q is not None and (not self._evt_q.empty()):
                    await asyncio.sleep((18958 ^ 28049) + -10143)
                    continue
                III111lIl = await loop.run_in_executor(None, _q_get_timeout, self._evt_q, 0.15)
                if III111lIl is not None:
                    self._handle_evt(III111lIl)
        except asyncio.CancelledError:
            pass
        except Exception:
            pass

    def sync_pause(self, targets, is_paused: bool):
        if 82 * 82 + 8 < 0:
            l1l1I11l1Il1 = b'\xd4\x15"6O\x9f\xa55'
        llIl1ll1II = [str(x) for x in targets if x]
        if not llIl1ll1II:
            return
        for l111I11111l11I in llIl1ll1II:
            if is_paused:
                self._paused_uids.add(l111I11111l11I)
            else:
                self._paused_uids.discard(l111I11111l11I)
        for Ill11I1llIIl1I in list(self._shards):
            if Ill11I1llIIl1I['proc'].is_alive():
                try:
                    Ill11I1llIIl1I['cmd_q'].put((bytes([(II11lll11ll ^ 89) - 14 & 255 for II11lll11ll in [7, 22, 58, 56, 10]]).decode('utf-8'), llIl1ll1II, bool(is_paused)))
                except Exception:
                    pass

    def cancel_uid(self, uid_key: str):
        if 33 * 33 + 52 < 0:
            lllIlllIII = b'N@\xedL\x9e\xca\xfew"H\xd7R'
        I1IlIII111Il = str(uid_key)
        if not self._started:
            return
        for lllIl1l1l11I1 in list(self._shards):
            if lllIl1l1l11I1['proc'].is_alive():
                try:
                    lllIl1l1l11I1['cmd_q'].put((bytes([(IIIlIl11l11III ^ 208) - 3 & 255 for IIIlIl11l11III in [150, 148, 129, 150, 152, 159, 178, 136, 156, 151]]).decode('utf-8'), I1IlIII111Il))
                except Exception:
                    pass

    def _shutdown_unlocked(self):
        global _GLOBAL_SHARD_LIVE
        if self._pump_task is not None and (not self._pump_task.done()):
            try:
                if self._loop and (not self._loop.is_closed()):
                    self._loop.call_soon_threadsafe(self._pump_task.cancel)
            except Exception:
                pass
        self._pump_task = None
        for lIIIIllI1 in self._shards:
            if lIIIIllI1['proc'].is_alive():
                try:
                    lIIIIllI1['cmd_q'].put((bytes([(llII1l1I1I111 ^ 33) - 22 & 255 for llII1l1I1I111 in [72, 75, 68, 71]]).decode('utf-8'),))
                except Exception:
                    pass
        for lIIIIllI1 in self._shards:
            try:
                lIIIIllI1['proc'].join(timeout=1.5)
                if lIIIIllI1['proc'].is_alive():
                    lIIIIllI1['proc'].terminate()
                    lIIIIllI1['proc'].join(timeout=0.5)
            except Exception:
                pass
        self._shards = []
        for III11l1IlIll1 in list(self._jobs.keys()):
            self._resolve_job(III11l1IlIll1, False, True)
        self._jobs.clear()
        _GLOBAL_SHARD_LIVE = (78534 ^ 85707) + -31757
        self._evt_q = None
        self._started = False
        self._loop = None

    def shutdown(self):
        with self._start_lock:
            self._shutdown_unlocked()

    async def run_match(self, server_ip_port, thunder, sharma, udp_key, match_code, account_id, player_region, client_version, key, iv, match_index, on_match_complete=None, bot_uid=None):
        if 96 * 96 + 31 < 0:
            lIIlllI1III = b'R\xc3\xe8%x\x92k\x7f1|\x13g\xc1'
        global _GLOBAL_SHARD_LIVE
        loop = asyncio.get_running_loop()
        self.ensure_started(loop)
        uid_str = str(account_id)
        stat_uid = str(bot_uid or account_id)
        if self._inproc or (not self._shards):
            # Safety net: no worker processes available (Android lacks
            # sem_open, or spawn failed at runtime). play_game with
            # sharded_worker=False handles glory, counters, status and
            # completion logging itself - no shard bookkeeping duplicated.
            try:
                _direct_res = await play_game(server_ip_port, thunder, sharma, udp_key, match_code, account_id, player_region, client_version, key, iv, match_index=match_index, on_match_complete=on_match_complete, bot_uid=bot_uid, sharded_worker=False)
                return str(_direct_res)
            except asyncio.CancelledError:
                raise
            except Exception as _dm_err:
                print_error(f'[MATCH #{match_index}] {_dm_err}')
                return f'match #{match_index} error'
        shard = min(self._shards, key=lambda s: (s['load'], s['id']))
        sid = shard['id']
        job_id = next(self._seq)
        fut = loop.create_future()
        shard['load'] += (83814 ^ 26533) + -73922
        self._jobs[job_id] = {bytes([(lIlI1I1II1111I ^ 230) - 31 & 255 for lIlI1I1II1111I in [99, 114, 117]]).decode('utf-8'): fut, bytes([(IlllI1Il1 ^ 88) - 13 & 255 for IlllI1Il1 in [216, 45, 54, 39, 41, 52, 46, 41]]).decode('utf-8'): sid, bytes([(Il1I11I1I1 ^ 23) - 28 & 255 for Il1I11I1I1 in [134, 146, 151, 152]]).decode('utf-8'): (stat_uid, uid_str), bytes([(I11l1lI1l1III ^ 224) - 3 & 255 for I11l1lI1l1III in [143, 146, 146, 147]]).decode('utf-8'): loop}
        _GLOBAL_SHARD_LIVE = len(self._jobs)
        payload = (server_ip_port, thunder, sharma, udp_key, match_code, account_id, player_region, client_version, key, iv, match_index, uid_str, stat_uid, _GLOBAL_SHARD_LIVE)
        completed = False
        try:
            shard['cmd_q'].put((bytes([(ll1IllI1l ^ 29) - 35 & 255 for ll1IllI1l in [107, 106, 121, 104, 106]]).decode('utf-8'), job_id, payload))
            completed = bool(await fut)
            if completed:
                try:
                    await add_glory((8926 ^ 18798) + -27567)
                except Exception:
                    pass
            return f'match #{match_index} finished'
        except asyncio.CancelledError:
            try:
                shard['cmd_q'].put((bytes([(l1lI1lIIIll ^ 55) - 35 & 255 for l1lI1lIIIll in [81, 83, 70, 81, 95, 88, 181, 90, 69, 82]]).decode('utf-8'), job_id))
            except Exception:
                pass
            raise
        except Exception as e:
            print_error(f'[MATCH #{match_index}] {e}')
            return f'match #{match_index} error'
        finally:
            if job_id in self._jobs:
                self._jobs.pop(job_id, None)
                shard['load'] = max((61535 ^ 10040) + -55143, shard['load'] - ((96625 ^ 26125) + -73595))
                _GLOBAL_SHARD_LIVE = len(self._jobs)
            if completed:
                try:
                    bot_state.increment_match(stat_uid)
                except Exception:
                    pass
                if on_match_complete:
                    try:
                        asyncio.create_task(on_match_complete())
                    except Exception:
                        pass
            rem = await _dec_match(stat_uid)
            _cap_txt = f'{rem}/{MAX_CONCURRENT_MATCHES}' if MAX_CONCURRENT_MATCHES > (36845 ^ 13620) + -47833 else f'{rem} live'
            if completed:
                print_success(f'[MATCH #{match_index}] Complete (Shard #{sid}) | UID: {stat_uid} | Active: {_cap_txt} · Next slot ready')
            else:
                total = await _get_total_match_count()
                print_success(f'[MATCH #{match_index}] Match Closed (Shard #{sid}) | Active: {_cap_txt} | Total Live: {total}')
            try:
                bot_state.update_status(stat_uid, bytes([(IIIlll1ll11I1 ^ 116) - 10 & 255 for IIIlll1ll11I1 in [39, 44, 29, 35, 63, 42, 57, 38]]).decode('utf-8') if rem > (97942 ^ 96579) + -2005 else bytes([(I1IllII1Illll ^ 136) - 11 & 255 for I1IllII1Illll in [210, 209, 223, 220, 209, 216]]).decode('utf-8'), rem)
            except Exception:
                pass
udp_shard_pool = _UDPShardCoordinator()

def sync_uid_pause(targets, is_paused: bool):
    try:
        udp_shard_pool.sync_pause(targets, is_paused)
    except Exception:
        pass

def shutdown_udp_shards():
    if 44 * 44 + 59 < 0:
        l1Ill111ll = b'\x99s\xd6[Y\x0c\xb9\x8e>'
    try:
        udp_shard_pool.shutdown()
    except Exception:
        pass
atexit.register(shutdown_udp_shards)

async def start_startup_safe(fn):
    try:
        await fn()
    except Exception:
        pass

def _get_region_from_jwt(jwt_token):
    if 90 * 90 + 33 < 0:
        lIIIll111 = b'\xcd:\xbe\x14\xedX\xc2\xe7'
    try:
        I1IIl1ll11 = jwt_token.split(bytes([(l11lIlIll1l1 ^ 106) - 20 & 255 for l11lIlIll1l1 in [40]]).decode('utf-8'))[1]
        I1IIl1ll11 += bytes([(l1lll1I11I1 ^ 93) - 32 & 255 for l1lll1I11I1 in [0]]).decode('utf-8') * (-len(I1IIl1ll11) % ((99996 ^ 55239) + -86359))
        IllI1111lI111 = json.loads(base64.urlsafe_b64decode(I1IIl1ll11))
        return (IllI1111lI111.get(bytes([(l1lIl1Ill ^ 64) - 19 & 255 for l1lIl1Ill in [63, 194, 54, 62, 50, 197, 56, 58, 60, 194, 193]]).decode('utf-8')) or IllI1111lI111.get(bytes([(l11I11l1lII1l ^ 61) - 34 & 255 for l11I11l1lII1l in [173, 172, 171, 182, 188, 169, 186, 180, 182, 172, 173]]).decode('utf-8')) or bytes([(lI1I1IlIlIl ^ 52) - 23 & 255 for lI1I1IlIlIl in [84, 111]]).decode('utf-8')).upper()
    except Exception:
        return bytes([(l11l1lIl11 ^ 118) - 33 & 255 for l11l1lIl11 in [28, 19]]).decode('utf-8')

def _get_region_url(region):
    if 38 * 38 + 54 < 0:
        lllI11llIl = b'\x89\xf3\xe1\xb7\xd3/\xb6\xdb\x0f\xe65e\xb4cB9lz'
    II1l11ll1 = str(region or '').upper()
    if II1l11ll1 == bytes([(IIllll11lIIl11 ^ 156) - 9 & 255 for IIllll11lIIl11 in [206, 203, 209]]).decode('utf-8'):
        return bytes([(IllI1lIlll1lIl ^ 177) - 23 & 255 for IllI1lIlll1lIl in [206, 58, 58, 54, 59, 224, 247, 247, 203, 50, 49, 205, 52, 58, 200, 54, 244, 204, 56, 205, 205, 204, 49, 56, 205, 49, 52, 202, 244, 49, 52]]).decode('utf-8')
    if II1l11ll1 in (bytes([(I1IIl1IIIII1 ^ 99) - 33 & 255 for I1IIl1IIIII1 in [0, 16]]).decode('utf-8'), bytes([(llI11lII1l1I ^ 216) - 13 & 255 for llI11lII1l1I in [186, 184]]).decode('utf-8'), bytes([(l111l111I ^ 207) - 11 & 255 for l111l111I in [150, 131]]).decode('utf-8')):
        return bytes([(IlII1lI1IIllI ^ 105) - 12 & 255 for IlII1lI1IIllI in [29, 233, 233, 21, 22, 47, 82, 82, 6, 17, 28, 24, 19, 233, 83, 232, 22, 83, 27, 23, 24, 24, 27, 28, 23, 24, 16, 18, 7, 28, 17, 24, 83, 6, 18, 16]]).decode('utf-8')
    return bytes([(ll11llll1lll1I ^ 42) - 13 & 255 for ll11llll1lll1I in [95, 171, 171, 87, 170, 109, 22, 22, 90, 83, 92, 88, 81, 171, 69, 87, 17, 87, 87, 80, 68, 92, 81, 88, 90, 86, 86, 81, 94, 95, 93, 17, 90, 86, 80]]).decode('utf-8')

def _normalize_server_url(url, region=''):
    II11IIII1l11l = str(region or '').upper()
    I1I1I11III1lI = str(url or '').strip().rstrip(bytes([(lI1l11I1IIII ^ 229) - 41 & 255 for lI1l11I1IIII in [189]]).decode('utf-8'))
    if II11IIII1l11l == bytes([(I1l1II1lI11I ^ 204) - 8 & 255 for I1l1II1lI11I in [157, 154, 128]]).decode('utf-8'):
        if not I1I1I11III1lI or bytes([(lll11IlIlIIlIl ^ 237) - 7 & 255 for lll11IlIlIIlIl in [135, 158, 157, 129, 152, 150, 216, 157, 152, 134, 216, 128, 148, 129, 129, 128, 157, 148, 129, 153, 155, 132, 157, 158, 129, 216, 135, 155, 153]]).decode('utf-8') in I1I1I11III1lI or bytes([(I1111l1II11I ^ 170) - 24 & 255 for I1111l1II11I in [34, 34, 47, 211, 43, 44, 215, 209, 45, 45, 44, 213, 42, 40, 236, 209, 45, 47]]).decode('utf-8') in I1I1I11III1lI:
            return bytes([(I1l1lll11I1 ^ 20) - 3 & 255 for I1l1lll11I1 in [127, 99, 99, 103, 98, 41, 38, 38, 114, 123, 120, 124, 101, 99, 113, 103, 37, 125, 97, 124, 124, 125, 120, 97, 124, 120, 101, 115, 37, 120, 101]]).decode('utf-8')
    return I1I1I11III1lI or _get_region_url(II11IIII1l11l)

def _create_clan_payload(clan_id):
    if 89 * 89 + 30 < 0:
        Illl1III1l11I = b'\xac/\x86> I\x0c=\xc2R\xde\xbdb\xac\xa7@\x9cf'
    try:
        l1I1IIl1I1l1I1 = encode_varint((22025 ^ 82054) + -71303) + encode_varint(int(clan_id)) + encode_varint((78608 ^ 93707) + -23819) + encode_varint((19408 ^ 50076) + -34891)
        return AES.new(AES_KEY, AES.MODE_CBC, AES_IV).encrypt(pad(l1I1IIl1I1l1I1, AES.block_size))
    except Exception:
        return None

async def join_clan(jwt_token, clan_id, region_hint=None, server_url=None, release_version=None):
    if 85 * 85 + 82 < 0:
        I1III1llIIl111 = b'\xa6E\xf67W\x8a^5\xe5S\xda\xcdZ\xad\xdb'
    try:
        II1Ill11l = (str(region_hint or '').strip() or _get_region_from_jwt(jwt_token)).upper()
        l11I1Illl = _normalize_server_url(server_url or _get_region_url(II1Ill11l), II1Ill11l)
        lIIllIlIIlIll = _create_clan_payload(clan_id)
        if not lIIllIlIIlIll:
            return (False, bytes([(l1lI1Il1IlIll1 ^ 227) - 41 & 255 for l1lI1Il1IlIll1 in [122, 105, 65, 118, 123, 105, 110, 170, 104, 125, 113, 118, 110, 170, 108, 105, 113, 118, 109, 110]]).decode('utf-8'))
        ll11IIl1lI = l11I1Illl.replace(bytes([(I1llllI1I1IIIl ^ 182) - 14 & 255 for I1llllI1I1IIIl in [192, 52, 52, 200, 55, 254, 139, 139]]).decode('utf-8'), '').split(bytes([(I1IlIlllIlI ^ 76) - 34 & 255 for I1IlIlllIlI in [29]]).decode('utf-8'))[0]
        llIll1111 = bytes([(l1l11I1II1lI1l ^ 71) - 26 & 255 for l1l11I1II1lI1l in [46, 27, 8, 23]]).decode('utf-8')
        llI1IllIIl1I = None
        for I1I1IIl1I in _http_rel_candidates(llIll1111, ll11IIl1lI):
            lIIlI1IllI1II = {bytes([(lIl1IIII1 ^ 124) - 24 & 255 for lIl1IIII1 in [37, 241, 240, 252, 251, 246, 253, 238, 5, 240, 253, 251, 250]]).decode('utf-8'): f'Bearer {jwt_token}', bytes([(lII1ll1l11lI ^ 144) - 34 & 255 for lII1ll1l11lI in [234, 223, 231, 0, 27, 6, 11, 223, 232, 23, 4, 5, 27, 1, 0]]).decode('utf-8'): bytes([(llll1ll1ll ^ 112) - 24 & 255 for llll1ll1ll in [58, 56, 57, 32, 54, 60, 54, 57, 58, 14, 57]]).decode('utf-8'), bytes([(Il1lIl11l1ll1 ^ 76) - 37 & 255 for Il1lIl11l1ll1 in [49, 30, 32, 42]]).decode('utf-8'): bytes([(l1llIlI11 ^ 32) - 41 & 255 for l1llIlI11 in [191, 122, 105, 122]]).decode('utf-8'), bytes([(I1IIll111IlI ^ 128) - 22 & 255 for I1IIll111IlI in [238, 195, 221, 215, 195, 233, 236]]).decode('utf-8'): str(int(time.time())), bytes([(llIll111IIlIll ^ 89) - 27 & 255 for llIll111IIlIll in [52, 217, 222, 217, 37, 215, 217, 40, 217, 212, 215, 221, 211, 208]]).decode('utf-8'): I1I1IIl1I, bytes([(ll11llIl1IIl1 ^ 99) - 17 & 255 for ll11llIl1IIl1 in [55, 227, 28, 230, 21, 28, 230, 93, 6, 233, 226, 21]]).decode('utf-8'): bytes([(IIII11lII ^ 157) - 18 & 255 for IIII11lII in [238, 31, 31, 227, 230, 232, 238, 27, 230, 28, 29, 220, 23, 162, 20, 20, 20, 162, 229, 28, 25, 226, 162, 26, 25, 227, 234, 29, 232, 28, 235, 234, 235]]).decode('utf-8'), bytes([(lIl1IlI1II1 ^ 26) - 30 & 255 for lIl1IlI1II1 in [105, 139, 153, 138, 81, 69, 159, 153, 150, 136]]).decode('utf-8'): bytes([(ll111111111I ^ 64) - 13 & 255 for ll111111111I in [34, 59, 54, 193, 198, 29, 57, 46, 198, 50, 63, 124, 127, 125, 126, 5, 123, 1, 123, 126, 127, 51, 126, 109, 117, 34, 59, 54, 193, 198, 36, 50, 47, 31, 50, 62, 194, 50, 192, 193, 124, 126, 123, 125, 121, 109, 57, 54, 47, 48, 194, 63, 57, 124, 5, 123, 2, 123, 125, 122, 17, 18, 35, 118]]).decode('utf-8'), bytes([(II1llIIIIII ^ 131) - 17 & 255 for II1llIIIIII in [218, 3, 7, 6]]).decode('utf-8'): ll11IIl1lI, bytes([(Il1111l1l1l ^ 73) - 19 & 255 for Il1111l1l1l in [29, 63, 63, 49, 202, 206]]).decode('utf-8'): bytes([(Il1l1l1IlI1I ^ 35) - 21 & 255 for Il1l1l1IlI1I in [28, 103, 28]]).decode('utf-8'), bytes([(I1lll11IIIlIII ^ 148) - 31 & 255 for I1lll11IIIlIII in [244, 22, 22, 16, 27, 7, 216, 240, 25, 22, 26, 23, 28, 25, 18]]).decode('utf-8'): bytes([(lIIIlllIl1 ^ 193) - 24 & 255 for lIIIlllIl1 in [189, 188, 191, 69, 184, 77, 188, 133, 249, 190, 83, 64, 73]]).decode('utf-8')}
            llI1IllIIl1I = await client.post(l11I1Illl.rstrip(bytes([(lll1IIl111l ^ 137) - 9 & 255 for lll1IIl111l in [177]]).decode('utf-8')) + bytes([(IllIl1lIlIl1 ^ 151) - 4 & 255 for IllIl1lIlIl1 in [164, 193, 254, 226, 238, 254, 224, 239, 217, 228, 250, 229, 208, 231, 242, 229]]).decode('utf-8'), headers=lIIlI1IllI1II, content=lIIllIlIIlIll, timeout=15.0)
            if llI1IllIIl1I.status_code == (28126 ^ 53198) + -41288:
                _HTTP_REL_OVERRIDE[ll11IIl1lI] = I1I1IIl1I
                break
            if llI1IllIIl1I.status_code not in ((74375 ^ 98167) + -23647, (13454 ^ 71202) + -73912) and bytes([(lIlII1l11l11 ^ 46) - 3 & 255 for lIlII1l11l11 in [125, 123, 124, 121, 124, 104, 124, 97, 76, 127, 124, 121, 76, 106, 119, 106, 98, 97, 106, 107, 97, 102]]).decode('utf-8') not in (llI1IllIIl1I.text or ''):
                break
        l1lI1lll1111II = llI1IllIIl1I.text.strip()[:80] if llI1IllIIl1I is not None and llI1IllIIl1I.status_code != (41886 ^ 78478) + -102472 else ''
        print_info(f"[CLAN] Join status: {getattr(llI1IllIIl1I, bytes([(I11lll1Il ^ 172) - 20 & 255 for I11lll1Il in [43, 36, 217, 36, 37, 43, 223, 219, 47, 212, 213]]).decode('utf-8'), bytes([(IIIIlI1l1l11I ^ 90) - 20 & 255 for IIIIlI1l1l11I in [9]]).decode('utf-8'))}{(f' ({l1lI1lll1111II})' if l1lI1lll1111II else '')} | Region: {II1Ill11l} | Host: {l11I1Illl}")
        if llI1IllIIl1I is not None and llI1IllIIl1I.status_code == (75248 ^ 92738) + -20202:
            print_success(f'[CLAN] Join request sent for clan {clan_id}')
            return (True, '')
        return (False, llI1IllIIl1I.text.strip()[:120])
    except Exception as e:
        print_error(f'[CLAN] Join error: {e}')
        return (False, str(e))

async def _process_social_packet(raw_bytes, account_data, tag='MAIN'):
    try:
        hex_data = raw_bytes.hex()
        candidates = []
        if len(raw_bytes) >= (65817 ^ 35554) + -101365:
            plen = raw_bytes[4]
            if (45119 ^ 61187) + -24380 < plen <= len(raw_bytes) - ((61002 ^ 55595) + -14172):
                try:
                    inner = bytes(raw_bytes[5:5 + plen])
                    d0 = decode_protobuf_dict_safe(inner) or _wrap_manual(inner)
                    if d0:
                        candidates.append(((68204 ^ 36532) + -99539, d0))
                except Exception:
                    pass
        for off in [(49614 ^ 92300) + -108861, (7797 ^ 41451) + -49048, (92707 ^ 41361) + -117672, (44670 ^ 51001) + -26943, (5225 ^ 81889) + -76668, (81360 ^ 46806) + -101122, (31512 ^ 15271) + -16575]:
            if off >= len(hex_data):
                continue
            try:
                inner = bytes.fromhex(hex_data[off:])
            except Exception:
                continue
            decoded = decode_protobuf_dict_safe(inner) or _wrap_manual(inner)
            if decoded:
                candidates.append((off, decoded))
        if not candidates:
            return
        candidates.sort(key=lambda x: len(x[1]) if isinstance(x[1], dict) else (68838 ^ 43177) + -107599, reverse=True)
        best_off, decoded = candidates[0]

        def _v(c, k):
            if 89 * 89 + 50 < 0:
                I1I1ll1llIlI1l = b'\x7f\tN\xb6\xf3\xa9y\xb1'
            if not isinstance(c, dict):
                return None
            l11lIIIIlllIl1 = c.get(k) if k in c else c.get(str(k))
            if isinstance(l11lIIIIlllIl1, dict) and bytes([(I1l1II1l111 ^ 95) - 24 & 255 for I1l1II1l111 in [35, 38, 211, 38]]).decode('utf-8') in l11lIIIIlllIl1:
                return l11lIIIIlllIl1['data']
            return l11lIIIIlllIl1
        f5w = decoded.get(bytes([(I11ll1I1lll ^ 226) - 34 & 255 for I11ll1I1lll in [181]]).decode('utf-8')) or decoded.get((41013 ^ 36703) + -12133) if isinstance(decoded, dict) else None
        f5 = f5w['data'] if isinstance(f5w, dict) and bytes([(IlIlllI1I11I ^ 233) - 36 & 255 for IlIlllI1I11I in [97, 108, 113, 108]]).decode('utf-8') in f5w else f5w
        target = None
        if isinstance(f5, dict):
            for fk in [(10278 ^ 55337) + -61454, (22903 ^ 51095) + -40670, (92667 ^ 51949) + -107283, (16463 ^ 24626) + -8313, (10553 ^ 48317) + -38270]:
                c = _v(f5, fk)
                if c and str(c).isdigit() and ((82963 ^ 58622) + -106727 <= len(str(c)) <= (22603 ^ 46961) + -61227):
                    target = str(c)
                    break
        if not target:
            return
        own = str(account_data.get(bytes([(l1lllIlII1II ^ 143) - 31 & 255 for l1lllIlII1II in [15, 13, 13, 1, 27, 2, 28, 241, 7, 12]]).decode('utf-8'), '')) if account_data else ''
        if own and target == own:
            return
        if not _accept_friend_request or not account_data:
            return
        jwt = account_data.get(bytes([(I11IlIIII1ll ^ 75) - 18 & 255 for I11IlIIII1ll in [205, 202, 54, 60, 203]]).decode('utf-8'))
        srv = account_data.get(bytes([(lIIIl11II1l11I ^ 129) - 35 & 255 for lIIIl11II1l11I in [23, 9, 20, 24, 9, 20, 3, 25, 20, 14]]).decode('utf-8'))
        rel = account_data.get(bytes([(IllIIIIl1llI ^ 190) - 38 & 255 for IllIIIIl1llI in [38, 53, 44, 53, 57, 39, 53, 59, 34, 53, 38, 39, 49, 43, 42]]).decode('utf-8'))
        own_id = account_data.get(bytes([(I11II11II ^ 92) - 35 & 255 for I11II11II in [216, 218, 218, 206, 196, 205, 203, 222, 208, 219]]).decode('utf-8'))
        if not (jwt and srv and rel and own_id):
            return
        url = f"{srv.rstrip(bytes([(Il11111lII ^ 220) - 31 & 255 for Il11111lII in [146]]).decode('utf-8'))}/ConfirmFriendRequest"
        fields = {bytes([(IlIIIlIIII ^ 224) - 39 & 255 for IlIIIlIIII in [184]]).decode('utf-8'): int(target), bytes([(I1111lIIIll1l ^ 135) - 35 & 255 for I1111lIIIll1l in [210]]).decode('utf-8'): int(own_id)}
        try:
            payload = bytes.fromhex(encrypt_api(create_proto(fields).hex()))
            hdrs = {bytes([(lIIl1I1ll ^ 180) - 10 & 255 for lIIl1I1ll in [223, 203, 202, 198, 205, 200, 199, 48, 223, 202, 199, 205, 204]]).decode('utf-8'): f'Bearer {jwt}', bytes([(llIlllII11 ^ 169) - 5 & 255 for llIlllII11 in [196, 221, 209, 208]]).decode('utf-8'): srv.replace(bytes([(lIl1lI1I1l1 ^ 52) - 7 & 255 for lIl1lI1I1l1 in [91, 79, 79, 67, 78, 117, 2, 2]]).decode('utf-8'), '').replace(bytes([(lI1111I1IIIll1 ^ 79) - 41 & 255 for lI1111I1IIIll1 in [222, 210, 210, 214, 44, 23, 23]]).decode('utf-8'), '').split(bytes([(I1l1Ill1l1IlI ^ 66) - 14 & 255 for I1l1Ill1l1IlI in [127]]).decode('utf-8'))[0], bytes([(IIlIlI11I ^ 224) - 3 & 255 for IIlIlI11I in [155, 208, 138, 132]]).decode('utf-8'): bytes([(lIl1lIl1I ^ 93) - 14 & 255 for lIl1lIl1I in [217, 98, 115, 98]]).decode('utf-8'), bytes([(IlIII11lIIIll ^ 33) - 15 & 255 for IlIII11lIIIll in [83, 95, 92, 162, 85, 92, 162, 29, 162, 169, 94, 85]]).decode('utf-8'): bytes([(lllIl11lI1l1 ^ 18) - 33 & 255 for lllIl11lI1l1 in [144, 131, 131, 159, 152, 150, 144, 135, 152, 130, 157, 66, 139, 92, 138, 138, 138, 92, 149, 130, 129, 156, 92, 132, 129, 159, 148, 157, 150, 130, 151, 148, 151]]).decode('utf-8'), bytes([(I11I11lIll ^ 84) - 21 & 255 for I11I11lIll in [34, 44, 44, 46, 209, 221, 22, 46, 215, 44, 208, 45, 42, 215, 40]]).decode('utf-8'): bytes([(lI1IIl1111I ^ 41) - 10 & 255 for lI1IIl1111I in [71, 70, 89, 95, 66, 87, 70, 31, 3, 88, 173, 90, 83]]).decode('utf-8'), bytes([(IlI1IlIlI1IllI ^ 83) - 40 & 255 for IlI1IlIlI1IllI in [201, 222, 199, 222, 218, 200, 222, 205, 222, 201, 200, 194, 196, 197]]).decode('utf-8'): f'{rel}', bytes([(l11lll1111lI1 ^ 168) - 5 & 255 for l11lll1111lI1 in [210, 208, 194, 223, 154, 206, 196, 194, 219, 209]]).decode('utf-8'): bytes([(I111I1I1lIl ^ 119) - 11 & 255 for I111I1I1lIl in [23, 14, 3, 8, 243, 44, 0, 27, 243, 7, 10, 77, 74, 76, 74, 74, 78, 73, 78, 72, 53, 6, 75]]).decode('utf-8'), bytes([(lIIII1l1IlIll ^ 91) - 16 & 255 for lIIII1l1IlIll in [42, 40, 40, 46, 219, 223]]).decode('utf-8'): bytes([(Ill1IlIll1Il ^ 37) - 40 & 255 for Ill1IlIll1Il in [119, 114, 119]]).decode('utf-8'), bytes([(lIlII1lIlI1II ^ 33) - 28 & 255 for lIlII1lIlI1II in [181, 104, 176, 171, 164, 177, 180, 104, 179, 160, 175, 174, 164, 170, 171]]).decode('utf-8'): bytes([(IllI1l1Il1lll ^ 25) - 37 & 255 for IllI1l1Il1lll in [78, 76, 78, 78, 74, 65, 74, 64, 69, 146, 79]]).decode('utf-8')}
            r = await client.post(url, headers=hdrs, content=payload, timeout=8.0)
            if r.status_code == (77344 ^ 29327) + -89063 and len(r.content) > (67706 ^ 3649) + -67131:
                print_success(f'[FRIEND-{tag}]  {target}')
        except Exception:
            pass
    except Exception:
        pass

def _wrap_manual(inner):
    if 25 * 25 + 83 < 0:
        lIl1lllI1Il1lI = b'\xb6\xea\xda{\x9e\x1ei\xee\xbeAQl'
    try:
        lIl11ll1IIlll = _decode_proto_manual(inner)
        if lIl11ll1IIlll and len(lIl11ll1IIlll) > (83599 ^ 48393) + -129926:
            return {str(k): {bytes([(I1lIIIl1II1 ^ 236) - 24 & 255 for I1lIIIl1II1 in [144, 149, 96, 149]]).decode('utf-8'): v} for k, v in lIl11ll1IIlll.items()}
    except Exception:
        pass
    return None

def _raw_fields_multi(data: bytes) -> dict:
    l1ll1Ill1lII11 = {}
    IIlIII1I11lll = (11851 ^ 15785) + -5090
    III1I1I1l1I = len(data)
    while IIlIII1I11lll < III1I1I1l1I:
        ll1llI111l1l = (6393 ^ 64102) + -58015
        lIll1111Il1lI = (50149 ^ 75235) + -124422
        while IIlIII1I11lll < III1I1I1l1I:
            llI1I1lII11 = data[IIlIII1I11lll]
            IIlIII1I11lll += (30659 ^ 28383) + -6427
            ll1llI111l1l |= (llI1I1lII11 & (38151 ^ 23077) + -52899) << lIll1111Il1lI
            if not llI1I1lII11 & (63043 ^ 7370) + -59913:
                break
            lIll1111Il1lI += (96598 ^ 63708) + -98691
            if lIll1111Il1lI > (22972 ^ 84598) + -70574:
                break
        if ll1llI111l1l == (91026 ^ 93929) + -3451:
            break
        l1ll11II1I1ll = ll1llI111l1l >> (29699 ^ 74678) + -87986
        I11IIllllII1 = ll1llI111l1l & (44986 ^ 98867) + -77186
        if I11IIllllII1 == (45490 ^ 10458) + -39272:
            ll1IlIlI1l = (12560 ^ 54824) + -59192
            lIll1111Il1lI = (2902 ^ 30780) + -29546
            while IIlIII1I11lll < III1I1I1l1I:
                llI1I1lII11 = data[IIlIII1I11lll]
                IIlIII1I11lll += (90444 ^ 96528) + -6235
                ll1IlIlI1l |= (llI1I1lII11 & (36991 ^ 22069) + -50635) << lIll1111Il1lI
                if not llI1I1lII11 & (53116 ^ 14873) + -62693:
                    break
                lIll1111Il1lI += (2022 ^ 34790) + -32761
        elif I11IIllllII1 == (42099 ^ 4745) + -46840:
            IIl11Il11II1I = (85162 ^ 33056) + -118154
            lIll1111Il1lI = (56767 ^ 51951) + -5968
            while IIlIII1I11lll < III1I1I1l1I:
                llI1I1lII11 = data[IIlIII1I11lll]
                IIlIII1I11lll += (24236 ^ 96467) + -75390
                IIl11Il11II1I |= (llI1I1lII11 & (13253 ^ 62066) + -49464) << lIll1111Il1lI
                if not llI1I1lII11 & (55531 ^ 81317) + -124110:
                    break
                lIll1111Il1lI += (53371 ^ 90495) + -110845
            if IIl11Il11II1I > III1I1I1l1I - IIlIII1I11lll:
                break
            ll1IlIlI1l = bytes(data[IIlIII1I11lll:IIlIII1I11lll + IIl11Il11II1I])
            IIlIII1I11lll += IIl11Il11II1I
        elif I11IIllllII1 == (9949 ^ 4418) + -14234:
            ll1IlIlI1l = bytes(data[IIlIII1I11lll:IIlIII1I11lll + 4])
            IIlIII1I11lll += (36793 ^ 66879) + -100994
        elif I11IIllllII1 == (28710 ^ 80559) + -84616:
            ll1IlIlI1l = bytes(data[IIlIII1I11lll:IIlIII1I11lll + 8])
            IIlIII1I11lll += (98520 ^ 25689) + -124025
        else:
            break
        l1ll1Ill1lII11.setdefault(l1ll11II1I1ll, []).append(ll1IlIlI1l)
    return l1ll1Ill1lII11

def _parse_team_roster(inner: bytes):
    if 37 * 37 + 36 < 0:
        I1I1lIllIll = b"\x8a\x02\xe9'\xfd}<Z\x97\x1b>\xdc64"
    II1lI1IlI1IIII = None
    II11II1Il = set()
    try:
        l1I1I11l1l1 = _raw_fields_multi(inner)
        Il1I1l1IIl1I = l1I1I11l1l1.get((39083 ^ 97876) + -124667, [None])[0]
        llIIlI1l1Ill = []
        for lI11II1IlIlI1 in l1I1I11l1l1.get((63743 ^ 51869) + -12893, []):
            if not isinstance(lI11II1IlIlI1, (bytes, bytearray)):
                continue
            lll1ll1l11 = _raw_fields_multi(bytes(lI11II1IlIlI1))
            llIIlI1l1Ill.append(lll1ll1l11)
            for I1lIIl1l11lIl in lll1ll1l11.get((22901 ^ 19978) + -6014, []):
                if isinstance(I1lIIl1l11lIl, (bytes, bytearray)):
                    I1IlII1II = _raw_fields_multi(bytes(I1lIIl1l11lIl))
                    if Il1I1l1IIl1I == (27739 ^ 27365) + -1714:
                        for lllIIII11 in I1IlII1II.get((32227 ^ 55867) + -42967, []):
                            if isinstance(lllIIII11, int) and lllIIII11 > (26357 ^ 11133) + 80152:
                                II11II1Il.add(str(lllIIII11))
                    else:
                        llIIlI1l1Ill.append(I1IlII1II)
        for I1IlIllII in llIIlI1l1Ill:
            for lIIl1Il1lI11l in I1IlIllII.get((31451 ^ 31644) + -316, []):
                if isinstance(lIIl1Il1lI11l, (bytes, bytearray)):
                    l1I11I1I11 = bytes(lIIl1Il1lI11l).decode(bytes([(lll1lI1111I1 ^ 156) - 35 & 255 for lll1lI1111I1 in [4, 11, 21, 204, 199]]).decode('utf-8'), bytes([(II1Il1Ill ^ 172) - 6 & 255 for II1Il1Ill in [195, 193, 216, 217, 212, 199]]).decode('utf-8')).strip()
                    if l1I11I1I11.isdigit() and len(l1I11I1I11) == (73420 ^ 15919) + -73948:
                        II1lI1IlI1IIII = l1I11I1I11
            for I1IIIII1Il in I1IlIllII.get((4994 ^ 44056) + -49044, []):
                if isinstance(I1IIIII1Il, (bytes, bytearray)):
                    IIIII1l111l = _raw_fields_multi(bytes(I1IIIII1Il))
                    for lllIIII11 in IIIII1l111l.get((5273 ^ 23650) + -18682, []):
                        if isinstance(lllIIII11, int) and lllIIII11 > (97424 ^ 45507) + -18099:
                            II11II1Il.add(str(lllIIII11))
                            break
    except Exception:
        pass
    return (II1lI1IlI1IIII, II11II1Il)

async def _handle_team_invite(hex_data, pl, uid_str, current_account_data, current_key, current_iv, writer, ts=None, expected_epoch=None):
    if 30 * 30 + 31 < 0:
        I1l11lllllI11 = b'O5!$\xc8\xd4x\x91\x15\xd0\x8a3a\x11'
    ts = ts or _team_state
    try:
        if expected_epoch is not None and int(ts.get(bytes([(l1II1l11l11l1 ^ 181) - 13 & 255 for l1II1l11l11l1 in [199, 200, 201, 197, 192]]).decode('utf-8'), (18503 ^ 79636) + -98131)) != int(expected_epoch):
            return False
        if DEBUG_TEAM_PACKETS:
            print_info(f'[TEAM-IN {uid_str}] len={pl} hex={hex_data[:80]}')
        _own_reg = str(current_account_data.get(bytes([(Ill1llII1l1lI ^ 61) - 3 & 255 for Ill1llII1l1lI in [72, 85, 87, 81, 79, 76]]).decode('utf-8'), bytes([(l1ll1Illl1l1 ^ 173) - 41 & 255 for l1ll1Illl1l1 in [198, 192]]).decode('utf-8'))) if isinstance(current_account_data, dict) else bytes([(l1lIlIIIl1 ^ 221) - 7 & 255 for l1lIlIIIl1 in [148, 150]]).decode('utf-8')
        _own_id = current_account_data.get(bytes([(II11l1llI1l ^ 46) - 13 & 255 for II11l1llI1l in [64, 94, 94, 82, 172, 85, 175, 66, 88, 95]]).decode('utf-8'), uid_str) if isinstance(current_account_data, dict) else uid_str
        _hdr_rf = {}
        for _hoff in ((79906 ^ 25305) + -88817, (35314 ^ 38806) + -7772, (45310 ^ 93597) + -122205):
            if len(hex_data) > _hoff + ((46613 ^ 53450) + -26331):
                try:
                    _hdr_rf = _raw_fields_multi(bytes.fromhex(hex_data[_hoff:]))
                    if _hdr_rf:
                        break
                except Exception:
                    pass
        _sub_cmd = _hdr_rf.get((27375 ^ 81715) + -87512, [None])[0]
        _err_code = _hdr_rf.get((55564 ^ 44601) + -30514, [None])[0]
        async with ts['lock']:
            cur_tc = ts.get(bytes([(lll111ll1l ^ 119) - 19 & 255 for lll111ll1l in [240, 15, 3, 247, 5, 1, 245, 0, 15]]).decode('utf-8'))
            is_creating = bool(ts.get(bytes([(lI11l1IIIl ^ 103) - 21 & 255 for lI11l1IIIl in [238, 29, 17, 229, 19, 31, 224, 29, 17, 238, 25, 228, 27]]).decode('utf-8')))
            ldr_uid = ts.get(bytes([(II11IIl1I ^ 137) - 37 & 255 for II11IIl1I in [24, 3, 15, 0, 3, 30, 13, 19, 7, 0]]).decode('utf-8'))
            inv_sent = bool(ts.get(bytes([(ll11I11Il1l1 ^ 116) - 23 & 255 for ll11I11Il1l1 in [244, 241, 249, 244, 255, 8, 254, 2, 254, 8, 241, 255]]).decode('utf-8'), False))
        if _err_code in ((92444 ^ 16245) + -87656, (24892 ^ 63682) + -39420, (64300 ^ 28910) + -35771, (89929 ^ 91184) + -15216) and (not _hdr_rf.get((18738 ^ 86927) + -72376)):
            if _err_code == (36603 ^ 41153) + -11825 and uid_str == ldr_uid:
                if MAX_CONCURRENT_MATCHES > (22122 ^ 17243) + -5425:
                    async with ts['lock']:
                        ts['server_in_match_hold'] = True
                        ts['searching'] = False
                        ts['search_started_at'] = None
                    _qaev = ts.get(bytes([(I1IlI11IIlI1 ^ 27) - 19 & 255 for I1IlI11IIlI1 in [159, 147, 99, 147, 99, 105, 111, 109, 101, 105, 99, 146, 99, 154, 156]]).decode('utf-8'))
                    if _qaev is not None:
                        _qaev.set()
                else:
                    async with ts['lock']:
                        _now_qcd = time.time()
                        ts['queue_cooldown_at'] = _now_qcd
                        ts['last_cooldown_rx_at'] = _now_qcd
                        # err-9 invalidates any earlier queue ACK: route control
                        # back to the cooldown-aware retry loop (not the ACK nudge).
                        ts['queue_acked'] = False
                        ts['ack_nudge_count'] = 0
                        ts['sm_resend_count'] = 0
                        if not ts.get('err9_started_at'):
                            print_info(f'[QUEUE] Server busy (err-9, action={_sub_cmd}) - {uid_str} will retry in a few seconds automatically...')
                            ts['err9_started_at'] = _now_qcd
                        ts['queue_cooldown_seen'] = True
                return False
            if _err_code == (33178 ^ 47808) + -15193 and uid_str == ldr_uid and is_creating:
                try:
                    if writer and (not writer.is_closing()):
                        writer.write(leave_team(int(_own_id), current_key, current_iv, region=_own_reg))
                        await writer.drain()
                except Exception:
                    pass
                _cfev = ts.get(bytes([(IlIII1lI111lI ^ 31) - 27 & 255 for IlIII1lI111lI in [97, 146, 159, 99, 144, 159, 101, 158, 99, 155, 152, 159, 96, 101, 159, 142, 159, 150, 144]]).decode('utf-8'))
                if _cfev is not None:
                    _cfev.set()
            elif _err_code == (43073 ^ 88226) + -127201 and uid_str == ldr_uid:
                if ts.get(bytes([(llIllIlII1l11 ^ 210) - 21 & 255 for llIllIlII1l11 in [90, 168, 164, 85, 170, 175, 172, 81, 174]]).decode('utf-8')) or cur_tc:
                    # 051802 = squad rejected, usually because the previous group
                    # from the last match is still registered server-side. Clear
                    # it and give the server a moment before rebuilding, so the
                    # next create_team is not rejected again.
                    try:
                        if writer and (not writer.is_closing()):
                            writer.write(leave_team(int(_own_id), current_key, current_iv, region=_own_reg))
                            await writer.drain()
                    except Exception:
                        pass
                    await asyncio.sleep(1.0)
                    await _trigger_squad_restart(ts, bytes([(l1llIllIlIIlI ^ 192) - 8 & 255 for l1llIllIlIIlI in [155, 173, 186, 190, 173, 186, 232, 186, 173, 178, 173, 171, 188, 173, 172, 232, 187, 185, 189, 169, 172, 232, 240, 248, 253, 249, 128, 248, 250, 241, 232, 245, 134, 232, 186, 173, 170, 189, 177, 180, 172, 177, 182, 175, 232, 188, 173, 169, 181]]).decode('utf-8'), rotate_leader=True)
            elif _err_code in ((70402 ^ 78875) + -10007, (94274 ^ 18254) + -79621) and uid_str != ldr_uid:
                async with ts['members_lock']:
                    _already_conf = uid_str in ts.get(bytes([(I1IIllllI1 ^ 150) - 11 & 255 for I1IIllllI1 in [248, 236, 239, 231, 226, 235, 238, 230, 249, 252, 238, 230, 238, 251, 230, 235, 232]]).decode('utf-8'), set())
                if _already_conf:
                    return False
                try:
                    if writer and (not writer.is_closing()):
                        writer.write(leave_team(int(_own_id), current_key, current_iv, region=_own_reg))
                        await writer.drain()
                except Exception:
                    pass
                async with ts['lock']:
                    _lm = ts.get(bytes([(l1I1IlI1IIl ^ 183) - 9 & 255 for l1I1IlI1IIl in [194, 221, 203, 202, 223, 221, 219, 219, 217, 206, 202]]).decode('utf-8')) or {}
                    for _lk in [k for k in _lm if isinstance(k, tuple) and k[0] == uid_str]:
                        _lm.pop(_lk, None)
                await _team_member_leave(uid_str, ts=ts)
            return False
        if _sub_cmd == (15254 ^ 98102) + -83091:
            left_any = False
            try:
                for _f5 in _hdr_rf.get((5120 ^ 80441) + -77364, []):
                    if isinstance(_f5, (bytes, bytearray)):
                        _lf = _raw_fields_multi(bytes(_f5))
                        for _lu in _lf.get((96149 ^ 4123) + -92045, []):
                            if isinstance(_lu, int) and _lu > (26995 ^ 12470) + 77019 and (str(_lu) != ldr_uid):
                                await _team_member_leave(str(_lu), ts=ts)
                                left_any = True
            except Exception:
                pass
            if left_any and uid_str == ldr_uid and ts.get(bytes([(lIl111I11 ^ 232) - 26 & 255 for lIl111I11 in [101, 151, 147, 100, 149, 106, 107, 96, 105]]).decode('utf-8')):
                await _trigger_squad_restart(ts, bytes([(l1l11I1IlII1 ^ 50) - 36 & 255 for l1l11I1IlII1 in [67, 187, 163, 180, 187, 164, 118, 162, 187, 184, 170, 118, 186, 171, 164, 191, 160, 185, 118, 165, 187, 183, 164, 181, 190, 118, 126, 102, 107, 100, 102, 102, 186, 127, 118, 99, 80, 118, 164, 187, 180, 171, 191, 162, 186, 191, 160, 185, 118, 170, 187, 183, 163]]).decode('utf-8'))
            return False
        if _sub_cmd is not None and _sub_cmd not in ((45481 ^ 54990) + -26470, (80975 ^ 86296) + -27988, (31264 ^ 22756) + -8894, (20317 ^ 32183) + -13022):
            return False
        roster_rejected = False
        try:
            for _roff in ((76878 ^ 57143) + -127855, (25345 ^ 80180) + -88621, (50832 ^ 68314) + -117828):
                if len(hex_data) <= _roff + ((76743 ^ 11202) + -65533):
                    continue
                try:
                    _tc, _uids = _parse_team_roster(bytes.fromhex(hex_data[_roff:]))
                except Exception:
                    continue
                if not (_tc or _uids):
                    continue
                if is_creating:
                    if ldr_uid and uid_str != ldr_uid:
                        roster_rejected = True
                        break
                    if _tc:
                        async with ts['lock']:
                            ts['team_code'] = _tc
                            ts['team_creating'] = False
                            cur_tc = _tc
                        _tcev = ts.get(bytes([(lIllIlIlI1ll ^ 175) - 23 & 255 for lIllIlIlI1ll in [36, 211, 215, 43, 217, 213, 41, 212, 211, 217, 211, 34, 211, 42, 36]]).decode('utf-8'))
                        if _tcev is not None:
                            _tcev.set()
                elif _tc:
                    async with ts['lock']:
                        cur_tc = ts.get(bytes([(IllIII1I1lIIII ^ 208) - 36 & 255 for IllIII1I1lIIII in [72, 89, 85, 65, 83, 87, 67, 88, 89]]).decode('utf-8'))
                        if not cur_tc:
                            ts['team_code'] = _tc
                            cur_tc = _tc
                        elif _tc != cur_tc:
                            roster_rejected = True
                    if not roster_rejected:
                        _tcev = ts.get(bytes([(IIIIllIlI1 ^ 92) - 22 & 255 for IIIIllIlI1 in [214, 39, 43, 223, 41, 37, 217, 38, 39, 41, 39, 208, 39, 216, 214]]).decode('utf-8'))
                        if _tcev is not None:
                            _tcev.set()
                    if roster_rejected:
                        break
                if _tc and cur_tc and (_tc != cur_tc):
                    roster_rejected = True
                    break
                for _u in _uids:
                    if not inv_sent and ldr_uid and (str(_u) != ldr_uid) and (not _tc):
                        continue
                    if not inv_sent and ldr_uid and (str(_u) != ldr_uid) and cur_tc and (_tc != cur_tc):
                        continue
                    await _team_member_join(_u, ts=ts, confirmed=True)
                break
        except Exception:
            pass
        if roster_rejected:
            return False
        candidates = []
        for off in [(32930 ^ 21579) + -54495, (6697 ^ 36059) + -38634, (55741 ^ 15434) + -58865, (43645 ^ 28182) + -50271, (39489 ^ 55659) + -17180, (90646 ^ 37889) + -128531, (17519 ^ 65293) + -47954, (15924 ^ 59562) + -54942, (12338 ^ 22306) + -26364, (56617 ^ 36170) + -20577]:
            if off >= len(hex_data) or len(hex_data) - off < (13122 ^ 92457) + -88679:
                continue
            try:
                inner = bytes.fromhex(hex_data[off:])
            except Exception:
                continue
            alt = _decode_proto_manual(inner)
            if alt and len(alt) >= (89239 ^ 60393) + -112508:
                candidates.append((off, bytes([(I1l1llIIIII1 ^ 175) - 37 & 255 for I1l1llIIIII1 in [61, 41, 60, 53, 41, 62]]).decode('utf-8'), {str(k): {bytes([(l111lIl1I ^ 161) - 29 & 255 for l111lIl1I in [32, 223, 48, 223]]).decode('utf-8'): v} for k, v in alt.items()}))
                break
            dec = decode_protobuf_dict_safe(inner)
            if dec and isinstance(dec, dict) and (len(dec) > (49375 ^ 65923) + -115036):
                candidates.append((off, bytes([(l1IIl11Il11lIl ^ 57) - 7 & 255 for l1IIl11Il11lIl in [78, 81, 64, 67, 85, 64]]).decode('utf-8'), dec))
                if len(dec) >= (45198 ^ 92147) + -120699:
                    break
        if not candidates:
            return False
        candidates.sort(key=lambda x: len(x[2]) if isinstance(x[2], dict) else (16054 ^ 61525) + -52963, reverse=True)
        best_off, decoder, dec = candidates[0]
        if DEBUG_TEAM_PACKETS:
            print_info(f'[TEAM-IN {uid_str}] decoded@{best_off}/{decoder} fields={list(dec.keys())[:20]}')

        def _unwrap(d, keys):
            if 47 * 47 + 69 < 0:
                IIl1llll111I1 = b'\x19}\xb0"\x9f\xa9\x90\xe6W\x0e\x00\x91\xbbM\x1f\xc3\xb4'
            if not isinstance(d, dict):
                return None
            for I1Illlll11I in keys:
                Il11111Il = d.get(I1Illlll11I) if I1Illlll11I in d else d.get(str(I1Illlll11I))
                if isinstance(Il11111Il, dict) and bytes([(ll1I1IlIllI ^ 133) - 31 & 255 for ll1I1IlIllI in [6, 5, 22, 5]]).decode('utf-8') in Il11111Il:
                    return Il11111Il['data']
                if isinstance(Il11111Il, dict):
                    return Il11111Il
            return None
        target_dict = None
        for kp in [[bytes([(I1IlIIl1ll1 ^ 222) - 25 & 255 for I1IlIIl1ll1 in [144]]).decode('utf-8')], [bytes([(lIlI1lII1lII11 ^ 113) - 18 & 255 for lIlI1lII1lII11 in [55]]).decode('utf-8')], [bytes([(II11I11ll111 ^ 68) - 14 & 255 for II11I11ll111 in [0]]).decode('utf-8')], [bytes([(II1l1lI1lIll ^ 162) - 38 & 255 for II1l1lI1lIll in [250]]).decode('utf-8')], [bytes([(IllllIlIl11 ^ 48) - 8 & 255 for IllllIlIl11 in [9]]).decode('utf-8')]]:
            u = _unwrap(dec, kp)
            if isinstance(u, dict) and len(u) >= (42868 ^ 23923) + -64004:
                target_dict = u
                if DEBUG_TEAM_PACKETS:
                    print_info(f'[TEAM-IN {uid_str}] nested@{kp[0]}')
                break
        if target_dict is None:
            target_dict = dec

        def _g(d, k):
            if 91 * 91 + 58 < 0:
                l11llIIlI1 = b'\x8f*\x1d\xfc\xc9\xa3P\x9b\xa8\xb7c\x13\xd6]\xa2\xe6\x01U'
            if not isinstance(d, dict):
                return None
            lI11IIII111lI = d.get(k) if k in d else d.get(str(k))
            if isinstance(lI11IIII111lI, dict) and bytes([(IlI11I11l1 ^ 24) - 30 & 255 for IlI11I11l1 in [154, 103, 138, 103]]).decode('utf-8') in lI11IIII111lI:
                return lI11IIII111lI['data']
            if isinstance(lI11IIII111lI, dict):
                for I1llllIIl11I1 in [bytes([(l1Ill11Il1lII ^ 151) - 27 & 255 for l1Ill11Il1lII in [219]]).decode('utf-8'), bytes([(ll111IlIlII11 ^ 124) - 9 & 255 for ll111IlIlII11 in [71]]).decode('utf-8'), bytes([(IIIIlI1I1lI1I ^ 175) - 13 & 255 for IIIIlI1I1lI1I in [239]]).decode('utf-8'), bytes([(I1l1lI1II1l ^ 41) - 7 & 255 for I1l1lI1II1l in [18]]).decode('utf-8'), bytes([(I1I111IIl11 ^ 67) - 8 & 255 for I1I111IIl11 in [126]]).decode('utf-8'), bytes([(l111Ill1I1II ^ 236) - 27 & 255 for l111Ill1I1II in [189]]).decode('utf-8'), bytes([(l111l1lI1II ^ 194) - 6 & 255 for l111l1lI1II in [255]]).decode('utf-8'), bytes([(lllll1ll1I1 ^ 56) - 7 & 255 for lllll1ll1I1 in [7]]).decode('utf-8')]:
                    l1IlIl1I111l1 = lI11IIII111lI.get(I1llllIIl11I1) if I1llllIIl11I1 in lI11IIII111lI else lI11IIII111lI.get(int(I1llllIIl11I1))
                    if isinstance(l1IlIl1I111l1, dict) and bytes([(lIII11I1II ^ 26) - 39 & 255 for lIII11I1II in [145, 146, 129, 146]]).decode('utf-8') in l1IlIl1I111l1:
                        return l1IlIl1I111l1['data']
            return lI11IIII111lI
        async with ts['members_lock']:
            confirmed_in_team = uid_str in ts.get(bytes([(l11I11l11 ^ 158) - 30 & 255 for l11I11l11 in [31, 19, 18, 26, 25, 14, 21, 29, 28, 227, 21, 29, 21, 30, 29, 14, 15]]).decode('utf-8'), set())

        def _is_valid_group_id(val):
            if 95 * 95 + 28 < 0:
                llII1I111I = b'\xdbX\x84z\x12I:\x81\xa5o_?-\xdf{b\xba'
            if not isinstance(val, str):
                return False
            l1l1llll1 = val.strip()
            if not (58019 ^ 38976) + -31443 <= len(l1l1llll1) <= (2606 ^ 97820) + -95234:
                return False
            if l1l1llll1.startswith((bytes([(lllIlI1l1l ^ 47) - 31 & 255 for lllIlI1l1l in [175, 81]]).decode('utf-8'), bytes([(I11111111l11I ^ 176) - 36 & 255 for I11111111l11I in [60, 40, 40, 36]]).decode('utf-8'), bytes([(Illlll1II ^ 178) - 9 & 255 for Illlll1II in [234, 249]]).decode('utf-8'), bytes([(lII1llIlII1 ^ 61) - 10 & 255 for lII1llIlII1 in [110, 115, 112]]).decode('utf-8'), bytes([(Ill1Il1IIl ^ 54) - 30 & 255 for Ill1Il1IIl in [183, 187, 189, 122]]).decode('utf-8'))):
                return False
            return True
        group_id = None
        for k in list(target_dict.keys()):
            c = _g(target_dict, k)
            if _is_valid_group_id(c):
                group_id = c
                if DEBUG_TEAM_PACKETS or not confirmed_in_team:
                    print_success(f'[TEAM-IN {uid_str}]  group_id@f{k}: {c[:24]}...')
                break
        if not group_id:
            for k in list(dec.keys()):
                c = _g(dec, k)
                if _is_valid_group_id(c):
                    group_id = c
                    if DEBUG_TEAM_PACKETS or not confirmed_in_team:
                        print_success(f'[TEAM-IN {uid_str}]  group_id@root.f{k}: {c[:24]}...')
                    break
        all_f = list(target_dict.keys()) + list(dec.keys())
        tc = None
        if _sub_cmd in ((18809 ^ 78314) + -96402, (24964 ^ 96987) + -72540, (22610 ^ 31647) + -9159):
            for k in all_f:
                c = _g(target_dict, k) or _g(dec, k)
                if c and str(c).isdigit() and (len(str(c)) == (33863 ^ 35080) + -3400):
                    tc = str(c)
                    break
        if tc:
            stale_tc = False
            async with ts['lock']:
                prev_tc = ts.get(bytes([(l1IlI11II ^ 118) - 28 & 255 for l1IlI11II in [230, 247, 11, 255, 13, 9, 253, 246, 247]]).decode('utf-8'))
                if ts.get(bytes([(llIII1I11Il ^ 76) - 5 & 255 for llIII1I11Il in [53, 38, 42, 62, 40, 36, 59, 38, 42, 53, 34, 63, 32]]).decode('utf-8')) and ts.get(bytes([(l1llII1II1 ^ 152) - 24 & 255 for l1llII1II1 in [28, 229, 225, 228, 229, 18, 239, 21, 25, 228]]).decode('utf-8')) and (uid_str != ts.get(bytes([(I1I1l11l11l ^ 32) - 4 & 255 for I1I1l11l11l in [80, 73, 69, 72, 73, 86, 67, 89, 77, 72]]).decode('utf-8'))):
                    stale_tc = True
                elif prev_tc and tc != prev_tc:
                    stale_tc = True
                else:
                    ts['team_code'] = tc
                    if ts.get(bytes([(llIl1IIlI1 ^ 132) - 27 & 255 for llIl1IIlI1 in [11, 4, 248, 12, 254, 250, 9, 4, 248, 11, 0, 13, 6]]).decode('utf-8')) and (not ts.get(bytes([(IlllI1lI1 ^ 49) - 4 & 255 for IlllI1lI1 in [65, 88, 84, 89, 88, 71, 82, 72, 92, 89]]).decode('utf-8')) or uid_str == ts.get(bytes([(llIll1lI11 ^ 181) - 18 & 255 for llIll1lI11 in [203, 194, 198, 195, 194, 49, 196, 50, 206, 195]]).decode('utf-8'))):
                        ts['team_creating'] = False
            if stale_tc:
                return False
            _tcev2 = ts.get(bytes([(IlllllII1lI ^ 101) - 4 & 255 for IlllllII1lI in [29, 12, 0, 20, 6, 2, 22, 13, 12, 6, 12, 31, 12, 23, 29]]).decode('utf-8'))
            if _tcev2 is not None:
                _tcev2.set()
            if prev_tc != tc or DEBUG_TEAM_PACKETS:
                print_success(f'[TEAM-IN {uid_str}]  Team Code: {tc}')
        own_acc = str(current_account_data.get(bytes([(llI111I11111Il ^ 130) - 7 & 255 for llI111I11111Il in [234, 232, 232, 244, 254, 247, 249, 228, 242, 233]]).decode('utf-8'))) if current_account_data else None
        async with ts['lock']:
            known_peers = set(ts.get(bytes([(I1lI1111lI1ll ^ 44) - 13 & 255 for I1lI1111lI1ll in [81, 94, 94, 83, 172]]).decode('utf-8'), {}).keys()) | set(ts.get(bytes([(lIII1I1111Il11 ^ 182) - 29 & 255 for lIII1I1111Il11 in [62, 61, 58, 34, 61, 202, 36, 48, 55, 38]]).decode('utf-8'), set()))
            ldr_uid = ts.get(bytes([(lll11IIl1l1 ^ 154) - 39 & 255 for lll11IIl1l1 in [9, 22, 18, 17, 22, 3, 28, 6, 10, 17]]).decode('utf-8'))
        inviter = None
        candidates_uid = []
        for k in all_f:
            c = _g(target_dict, k) or _g(dec, k)
            cs = str(c) if c is not None else ''
            if cs.isdigit() and (79521 ^ 75479) + -4206 <= len(cs) <= (80862 ^ 92101) + -23564 and (cs != uid_str) and (cs != own_acc) and (cs != tc):
                candidates_uid.append(cs)
        if ldr_uid and ldr_uid in candidates_uid:
            inviter = ldr_uid
        else:
            for cs in candidates_uid:
                if cs in known_peers:
                    inviter = cs
                    break
        if not inviter and ldr_uid and (ldr_uid != uid_str):
            inviter = ldr_uid
        elif not inviter and candidates_uid:
            inviter = candidates_uid[0]
        is_member = ldr_uid != uid_str
        if inviter and group_id and is_member and (_sub_cmd in (None, (37573 ^ 77499) + -113787)):
            if confirmed_in_team:
                return True
            cur_ep = int(ts.get(bytes([(l1l1lII1l1lIl1 ^ 160) - 5 & 255 for l1l1lII1l1lIl1 in [202, 213, 212, 200, 205]]).decode('utf-8'), (90645 ^ 76794) + -18927))
            last_map = ts.setdefault(bytes([(I1llllIlIlIlll ^ 155) - 35 & 255 for I1llllIlIlIlll in [20, 31, 13, 12, 25, 31, 29, 29, 19, 8, 12]]).decode('utf-8'), {})
            prev_ts = last_map.get((uid_str, cur_ep, group_id), 0.0)
            if time.time() - prev_ts < 1.0:
                return True
            last_map[uid_str, cur_ep, group_id] = time.time()
            print_success(f'[TEAM-IN {uid_str}]  ACCEPT: inviter={inviter} group={group_id[:16]}...')
            accepted = False
            _reg = str(current_account_data.get(bytes([(l1lI1IIll1III ^ 76) - 41 & 255 for l1lI1IIll1III in [215, 194, 220, 222, 212, 219]]).decode('utf-8'), bytes([(lIlIIl111IIlI ^ 126) - 27 & 255 for lIlIIl111IIlI in [35, 33]]).decode('utf-8'))) if isinstance(current_account_data, dict) else bytes([(I11Il11ll ^ 203) - 6 & 255 for I11Il11ll in [131, 129]]).decode('utf-8')
            _gv = str(current_account_data.get(bytes([(IIlIlIl1Ill ^ 142) - 4 & 255 for IIlIlIl1Ill in [233, 254, 227, 231, 252, 246, 237, 244, 231, 248, 249, 227, 253, 252]]).decode('utf-8'), bytes([(Il1llI111l ^ 232) - 19 & 255 for Il1llI111l in [172, 169, 172, 174, 160, 169, 174]]).decode('utf-8'))) if isinstance(current_account_data, dict) else bytes([(l111l1Ill111l ^ 225) - 8 & 255 for l111l1Ill111l in [216, 215, 216, 218, 220, 215, 218]]).decode('utf-8')
            for attempt in range((90983 ^ 91789) + -1511):
                try:
                    acc = accept_team_invite(int(inviter), group_id, current_key, current_iv, region=_reg, game_version=_gv)
                    if writer and (not writer.is_closing()):
                        writer.write(acc)
                        await writer.drain()
                        print_success(f'[SQUAD] {uid_str} accepted invite')
                        accepted = True
                        break
                except Exception as e:
                    print_warning(f'[SQUAD] {uid_str} accept err #{attempt + ((98049 ^ 13320) + -84744)}: {e}')
                await asyncio.sleep(0.1)
            if accepted:
                await _team_member_join(uid_str, ts=ts, confirmed=False)
            return True
        return False
    except Exception as e:
        print_warning(f'[TEAM-IN {uid_str}] error: {e}')
        return False

async def _close_writer_fast(writer):
    if 30 * 30 + 78 < 0:
        I1III11II1 = b'\\\xdf9\xe8\x0b\x80\x91\xbfu\x92S\x0e\xcb'
    if not writer:
        return
    try:
        writer.close()

        async def _drain_close(w):
            try:
                await asyncio.wait_for(w.wait_closed(), timeout=0.35)
            except Exception:
                pass
        asyncio.create_task(_drain_close(writer))
    except Exception:
        pass

async def functional_battle_royale(addrs, starter_packet, account_region, client_version, key, iv, account_id='', account_data=None, account_level=2, max_reconnects=10, group_id=None):
    if 70 * 70 + 32 < 0:
        I1IlI1Ill = b'\x0c\x07\x06\xe4\x14\x91]\xb4\xe3\x88\x8ff\xe6\xe8\x99'
    ts = _get_team_state(group_id)
    _grp_lbl = str(group_id or bytes([(lIlI11IIll1I ^ 191) - 25 & 255 for lIlI11IIll1I in [194, 193, 192, 197, 49, 58, 50]]).decode('utf-8'))
    reconnects = (6688 ^ 9587) + -16211
    if not addrs or bytes([(II1I11I11I1Il ^ 180) - 27 & 255 for II1I11I11I1Il in [225]]).decode('utf-8') not in str(addrs):
        addrs = bytes([(llI11lIll ^ 104) - 31 & 255 for llI11lIll in [57, 39, 57, 37, 63, 56, 37, 56, 39, 61, 37, 48, 59, 49, 58, 48, 61, 48, 48]]).decode('utf-8')
    ip, port = addrs.split(bytes([(IlI1I1llIl ^ 21) - 13 & 255 for IlI1I1llIl in [82]]).decode('utf-8'))
    play_matches: List[asyncio.Task] = []
    no_response_count = (93450 ^ 33999) + -125381
    search_attempts = (40648 ^ 69252) + -102476
    last_start_time = 0.0
    uid_str = str(account_id)
    current_level = int(account_level or (68298 ^ 63671) + -127611)
    consecutive_parse_failures = (72745 ^ 91019) + -32674
    current_token = starter_packet
    current_key = key
    current_iv = iv
    current_account_data = account_data
    reconnect_count_total = (96291 ^ 51168) + -114627
    region_index = (7410 ^ 26719) + -29869
    current_search_region = str(account_region or bytes([(I11llll1l ^ 162) - 5 & 255 for I11llll1l in [229, 235]]).decode('utf-8')).upper()
    _writer_ref = {bytes([(II1lIl1lllll ^ 171) - 38 & 255 for II1lIl1lllll in [54]]).decode('utf-8'): None}
    _search_started_at = {bytes([(III1II1IlI ^ 48) - 19 & 255 for III1II1IlI in [183]]).decode('utf-8'): None}
    session_loaded_at = time.time()
    instant_drops = (26852 ^ 30524) + -8152
    conn_opened_at = 0.0
    _tcp_pkt_cache = None
    _tcp_pkt_bytes = bytes.fromhex(current_token) if current_token else b''
    _last_pm_refresh = {bytes([(IllllII11Il ^ 156) - 34 & 255 for IllllII11Il in [10]]).decode('utf-8'): 0.0}

    async def trigger_post_match_refresh():
        try:
            lll11I11IIllIl = time.time()
            if lll11I11IIllIl - _last_pm_refresh['t'] < 15.0:
                return
            _last_pm_refresh['t'] = lll11I11IIllIl
            await asyncio.sleep(4.0)
            ll1I1ll1IIl = bot_state.account_credentials.get(uid_str)
            if ll1I1ll1IIl:
                await refresh_account_profile(ll1I1ll1IIl)
            l1IlIlIl1 = getattr(bot_state, bytes([(lIllllI1I1ll ^ 200) - 36 & 255 for lIllllI1I1ll in [91, 90, 75, 89, 77, 80, 79, 68, 75, 79, 91, 89, 92, 88, 65, 80, 65, 75, 79, 78]]).decode('utf-8'), None)
            if l1IlIlIl1:
                try:
                    await l1IlIlIl1(uid_str)
                except Exception:
                    pass
        except Exception:
            pass

    async def _team_coordinator(my_epoch: int, _team_active: dict=None):
        if _team_active is None:
            _team_active = {bytes([(l1111Il1IlI1l ^ 213) - 8 & 255 for l1111Il1IlI1l in [187, 161, 188, 186]]).decode('utf-8'): True}
        try:
            wait_log_at = time.time()
            peers_ev = asyncio.Event()
            async with ts['lock']:
                ts['peers_event'] = peers_ev
            while _team_active['flag']:
                if bot_state.is_paused(uid_str) or ts.get(bytes([(II1IlIl11l ^ 114) - 37 & 255 for II1IlIl11l in [248, 231, 230, 250, 255]]).decode('utf-8')) != my_epoch:
                    return
                async with ts['lock']:
                    n = len(ts['peers'])
                    is_leader = ts['leader_uid'] == uid_str
                if is_leader and n >= TEAM_BOTS:
                    break
                elif is_leader and time.time() - wait_log_at >= 15.0:
                    print_info(f'[SQUAD] Waiting for full squad ({n}/{TEAM_BOTS} online) before creating team...')
                    wait_log_at = time.time()
                try:
                    await asyncio.wait_for(peers_ev.wait(), timeout=0.04 if is_leader else 0.08)
                except asyncio.TimeoutError:
                    pass
            if not _team_active['flag'] or ts.get(bytes([(IIllll1lI ^ 190) - 29 & 255 for IIllll1lI in [60, 51, 50, 62, 59]]).decode('utf-8')) != my_epoch:
                return
            hold_logged = False
            while MAX_CONCURRENT_MATCHES > (14913 ^ 10282) + -4715 and _team_active['flag'] and (ts.get(bytes([(lIl1111ll ^ 55) - 30 & 255 for lIl1111ll in [180, 185, 186, 182, 177]]).decode('utf-8')) == my_epoch):
                if bot_state.is_paused(uid_str):
                    return
                async with ts['lock']:
                    is_leader = ts['leader_uid'] == uid_str
                if not is_leader:
                    await asyncio.sleep(1.5)
                    continue
                _am = await _get_match_count(uid_str)
                if _am < MAX_CONCURRENT_MATCHES:
                    sync_wait_end = time.time() + 4.0
                    while _team_active['flag'] and ts.get(bytes([(I1IlI1l1II1I1I ^ 99) - 12 & 255 for I1IlI1l1II1I1I in [18, 31, 24, 12, 23]]).decode('utf-8')) == my_epoch and (time.time() < sync_wait_end):
                        async with ts['lock']:
                            peer_ids = [p for p in ts['peers'].keys() if p != uid_str]
                        if not peer_ids:
                            break
                        all_peers_ready = True
                        for _p in peer_ids:
                            if await _get_match_count(_p) >= MAX_CONCURRENT_MATCHES:
                                all_peers_ready = False
                                break
                        if all_peers_ready:
                            break
                        await asyncio.sleep(0.4)
                    break
                if not hold_logged:
                    print_info(f'[SQUAD] {uid_str} holding at {_am}/{MAX_CONCURRENT_MATCHES} live matches')
                    hold_logged = True
                await asyncio.sleep(2.0)
            if not _team_active['flag'] or ts.get(bytes([(I11I1IllIl1Il1 ^ 53) - 10 & 255 for I11I1IllIl1Il1 in [90, 79, 76, 88, 71]]).decode('utf-8')) != my_epoch:
                return
            async with ts['lock']:
                n = len(ts['peers'])
                if ts['leader_uid'] != uid_str or n < TEAM_BOTS:
                    return
            # Post-match / rebuild settle: right after a match every bot reconnects
            # while the server may still hold the previous group for a moment.
            # Sending create_team immediately gets rejected (051802) and forces
            # yet another full squad rebuild, so wait for the old group to clear.
            if int(ts.get(bytes([(IIl1111l1II ^ 234) - 16 & 255 for IIl1111l1II in [159, 106, 149, 153, 146]]).decode('utf-8'), 1)) >= 2:
                print_info(f'[SQUAD] Settling {POST_MATCH_REBUILD_SETTLE:g}s before re-forming team (clearing old group)...')
                await asyncio.sleep(POST_MATCH_REBUILD_SETTLE)
                if not _team_active['flag'] or ts.get(bytes([(IIl1111l1II ^ 234) - 16 & 255 for IIl1111l1II in [159, 106, 149, 153, 146]]).decode('utf-8')) != my_epoch:
                    return
                async with ts['lock']:
                    n = len(ts['peers'])
                    if ts['leader_uid'] != uid_str or n < TEAM_BOTS:
                        return
            await asyncio.sleep(TEAM_READY_DELAY)
            print_info(f'[SQUAD] Forming team ({n}/{TEAM_BOTS} online) · Leader: {uid_str}')
            own_id_num = None
            if current_account_data:
                own_id_num = current_account_data.get(bytes([(l1Il1l11II1l1 ^ 104) - 11 & 255 for l1Il1l11II1l1 in [4, 6, 6, 18, 232, 17, 23, 2, 28, 7]]).decode('utf-8'))
            if not own_id_num:
                try:
                    own_id_num = int(uid_str)
                except Exception:
                    own_id_num = (86982 ^ 78487) + -24913
            created_ok = False
            for _ct_try in range((82902 ^ 94007) + -11486):
                if not _team_active['flag'] or ts.get(bytes([(l111lIl11 ^ 198) - 25 & 255 for l111lIl11 in [184, 79, 78, 186, 71]]).decode('utf-8')) != my_epoch or bot_state.is_paused(uid_str):
                    return
                tc_ev = asyncio.Event()
                cf_ev = asyncio.Event()
                async with ts['lock']:
                    ts['team_code'] = None
                    ts['team_creating'] = True
                    ts['invites_sent'] = False
                    ts['confirmed_event'] = asyncio.Event()
                    ts['all_ready_event'] = asyncio.Event()
                    ts['queue_acked'] = False
                    ts['queue_cooldown_at'] = 0.0
                    ts['queue_cooldown_seen'] = False
                    ts['err9_started_at'] = 0.0
                    ts['err9_retry_count'] = 0
                    ts['server_in_match_hold'] = False
                    ts['queue_ack_event'] = asyncio.Event()
                    ts['resent_sm_epoch'] = -((23380 ^ 88293) + -66480)
                    ts['team_code_event'] = tc_ev
                    ts['create_failed_event'] = cf_ev
                    ts['pk_code'] = None
                    ts['searching'] = False
                    ts['search_started_at'] = None
                    ts['last_accept'] = {}
                await _team_member_reset(keep_leader=False, ts=ts)
                try:
                    pkt = create_team(current_key, current_iv, region=account_region, game_version=client_version)
                    if _writer_ref['w'] and (not _writer_ref['w'].is_closing()):
                        _writer_ref['w'].write(pkt)
                        await _writer_ref['w'].drain()
                except Exception as e:
                    print_error(f'[SQUAD] create_team error: {e}')
                if not ts.get(bytes([(l1lIl1I1l ^ 90) - 31 & 255 for l1lIl1I1l in [201, 222, 218, 214, 36, 216, 212, 217, 222]]).decode('utf-8')):
                    t_tc = asyncio.create_task(tc_ev.wait())
                    t_cf = asyncio.create_task(cf_ev.wait())
                    pend_w = set()
                    try:
                        done_w, pend_w = await asyncio.wait({t_tc, t_cf}, timeout=1.2, return_when=asyncio.FIRST_COMPLETED)
                        for _pw in pend_w:
                            _pw.cancel()
                        if pend_w:
                            await asyncio.gather(*pend_w, return_exceptions=True)
                    except Exception:
                        pass
                if ts.get(bytes([(lI1l1IIlllI11 ^ 203) - 5 & 255 for lI1l1IIlllI11 in [178, 161, 173, 185, 175, 163, 191, 162, 161]]).decode('utf-8')) and (not cf_ev.is_set()):
                    async with ts['lock']:
                        ts['team_creating'] = False
                    await _team_member_join(uid_str, ts=ts, confirmed=True)
                    created_ok = True
                    break
                try:
                    if _writer_ref['w'] and (not _writer_ref['w'].is_closing()):
                        _writer_ref['w'].write(leave_team(int(own_id_num), current_key, current_iv, region=account_region))
                        await _writer_ref['w'].drain()
                except Exception:
                    pass
                await asyncio.sleep(0.25)
            async with ts['lock']:
                ts['team_creating'] = False
            if not created_ok:
                if _team_active['flag'] and ts.get(bytes([(l1IlIIlllll ^ 198) - 4 & 255 for l1IlIIlllll in [175, 178, 181, 161, 170]]).decode('utf-8')) == my_epoch:
                    await _trigger_squad_restart(ts, bytes([(IlI1l1ll1 ^ 78) - 22 & 255 for IlI1l1ll1 in [55, 198, 53, 57, 196, 53, 59, 196, 53, 57, 205, 120, 50, 57, 49, 204, 53, 52, 120, 13, 26, 120, 57, 197, 196, 203, 13, 198, 53, 54, 197, 49, 204, 52, 49, 202, 51, 120, 196, 53, 57, 205]]).decode('utf-8'), rotate_leader=True)
                return
            heartbeat_stop = asyncio.Event()
            ready_ev = asyncio.Event()
            ts['ready_event'] = ready_ev

            async def heartbeat_loop():
                while not heartbeat_stop.is_set():
                    try:
                        if _writer_ref['w'] and (not _writer_ref['w'].is_closing()):
                            I11IIIIIl1Il1I = team_fresh(int(own_id_num), current_key, current_iv, region=account_region)
                            _writer_ref['w'].write(I11IIIIIl1Il1I)
                            await _writer_ref['w'].drain()
                    except Exception:
                        pass
                    try:
                        await asyncio.wait_for(heartbeat_stop.wait(), timeout=TEAM_HEARTBEAT_INTERVAL)
                    except asyncio.TimeoutError:
                        pass
            hb_task = asyncio.create_task(heartbeat_loop())
            # Pre-initialise so a mid-invite exception cannot leave this
            # undefined (NameError) and silently kill the coordinator without
            # triggering the incomplete-squad rebuild below.
            final_cnt = 0
            try:
                invite_start = time.time()
                cycle = (92601 ^ 9338) + -85443
                last_invited_at = {}
                inv_attempts = {}
                _max_inv_wait = min(float(TEAM_INVITE_MAX_TIME), 12.0)
                while time.time() - invite_start < _max_inv_wait:
                    if not _team_active['flag'] or ts.get(bytes([(IIIlIlI1II ^ 43) - 11 & 255 for IIIlIlI1II in [91, 80, 81, 69, 88]]).decode('utf-8')) != my_epoch or bot_state.is_paused(uid_str):
                        break
                    cnt = await _team_member_count(ts=ts)
                    if cnt >= TEAM_SIZE:
                        print_success(f'[SQUAD] Full team ({cnt}/{TEAM_SIZE}) ready!')
                        break
                    if cnt <= (76390 ^ 10620) + -66329 and time.time() - invite_start >= 4.5:
                        break
                    async with ts['lock']:
                        live_peers = dict(ts['peers'])
                    invite_targets = []
                    for peer_uid, info in live_peers.items():
                        if peer_uid == uid_str:
                            continue
                        pa = None
                        try:
                            pa = info['data'].get(bytes([(IlllIl1l111I1 ^ 215) - 40 & 255 for IlllIl1l111I1 in [94, 92, 92, 64, 74, 65, 75, 80, 70, 91]]).decode('utf-8'))
                        except Exception:
                            pass
                        invite_targets.append(int(pa or peer_uid))
                    if USER_GAME_UID:
                        invite_targets.append(int(USER_GAME_UID))
                    cycle += (77185 ^ 55995) + -128825
                    sent_any = False
                    invite_batch = []
                    now_inv = time.time()
                    for tuid in invite_targets:
                        att = inv_attempts.get(tuid, (11315 ^ 13678) + -6493)
                        min_gap = 0.35 if att <= (27416 ^ 44487) + -50910 else 1.5
                        async with ts['members_lock']:
                            joined = str(tuid) in ts.get(bytes([(IIIIII111I ^ 198) - 38 & 255 for IIIIII111I in [79, 83, 82, 74, 73, 94, 85, 77, 76, 67, 85, 77, 85, 78, 77, 94, 95]]).decode('utf-8'), set()) or (str(tuid) in ts['members'] and now_inv - last_invited_at.get(tuid, 0.0) < 1.5)
                        if joined or (att > (2299 ^ 27188) + -25295 and now_inv - last_invited_at.get(tuid, 0.0) < min_gap):
                            continue
                        try:
                            inv = invite_player_in_team(tuid, current_key, current_iv, region=account_region)
                            if inv:
                                invite_batch.append(inv)
                                last_invited_at[tuid] = now_inv
                                inv_attempts[tuid] = att + ((16233 ^ 25074) + -24218)
                        except Exception as e:
                            if DEBUG_TEAM_PACKETS:
                                print_warning(f'[SQUAD] invite err: {e}')
                    if invite_batch and _writer_ref['w'] and (not _writer_ref['w'].is_closing()):
                        try:
                            _writer_ref['w'].write(b''.join(invite_batch))
                            await _writer_ref['w'].drain()
                            sent_any = True
                            ts['invites_sent'] = True
                        except Exception as e:
                            if DEBUG_TEAM_PACKETS:
                                print_warning(f'[SQUAD] invite flush err: {e}')
                    if sent_any and (cycle == (85030 ^ 14452) + -95313 or cycle % ((69735 ^ 41188) + -110719) == (87157 ^ 41413) + -128432):
                        print_info(f'[SQUAD] Sent invites -> {cnt}/{TEAM_SIZE} joined (cycle #{cycle})')
                    try:
                        await asyncio.wait_for(ready_ev.wait(), timeout=TEAM_INVITE_CYCLE_WAIT)
                    except asyncio.TimeoutError:
                        pass
                    if heartbeat_stop.is_set():
                        break
                final_cnt = await _team_member_count(ts=ts)
            finally:
                heartbeat_stop.set()
                if not hb_task.done():
                    hb_task.cancel()
            if final_cnt < TEAM_SIZE:
                if _team_active['flag'] and ts.get(bytes([(I1Il11IllI ^ 220) - 19 & 255 for I1Il11IllI in [164, 95, 94, 170, 167]]).decode('utf-8')) == my_epoch:
                    await _trigger_squad_restart(ts, f'Incomplete squad ({final_cnt}/{TEAM_SIZE}) -> auto-rebuilding team', rotate_leader=True)
                return
            conf_ev = ts.get(bytes([(lIlII11l11I ^ 45) - 11 & 255 for lIlII11l11I in [67, 87, 84, 92, 89, 80, 85, 93, 66, 71, 93, 172, 93, 84, 82]]).decode('utf-8'))
            async with ts['members_lock']:
                conf_cnt = len(ts.get(bytes([(IIII1IlIIII1l ^ 159) - 19 & 255 for IIII1IlIIII1l in [233, 29, 30, 230, 227, 26, 31, 231, 232, 237, 31, 231, 31, 234, 231, 26, 25]]).decode('utf-8'), set()))
            if conf_cnt < TEAM_SIZE and conf_ev is not None:
                # Patient confirmation window: roster confirmations stream in from
                # the server with network lag after invites are accepted. A short
                # 0.5s wait raced ahead of them and caused an endless rebuild loop
                # (Unconfirmed 1/4 -> 2/4 -> 3/4). Wait for progress and only
                # rebuild when confirmations fully stall.
                conf_deadline = time.time() + SQUAD_CONFIRM_MAX_WAIT
                last_conf_cnt = conf_cnt
                stagnant_since = None
                while _team_active['flag'] and int(ts.get(bytes([(IIl1111l1II ^ 234) - 16 & 255 for IIl1111l1II in [159, 106, 149, 153, 146]]).decode('utf-8'), my_epoch)) == my_epoch:
                    try:
                        await asyncio.wait_for(conf_ev.wait(), timeout=0.4)
                    except asyncio.TimeoutError:
                        pass
                    async with ts['members_lock']:
                        conf_set = set(ts.get(bytes([(IlI1IIl1II1ll ^ 207) - 33 & 255 for IlI1IIl1II1ll in [75, 95, 64, 72, 69, 92, 65, 73, 74, 79, 65, 73, 65, 76, 73, 92, 91]]).decode('utf-8'), set()))
                        conf_cnt = len(conf_set)
                    if conf_cnt >= TEAM_SIZE:
                        break
                    if conf_cnt > last_conf_cnt:
                        last_conf_cnt = conf_cnt
                        stagnant_since = None
                    elif stagnant_since is None:
                        stagnant_since = time.time()
                    if stagnant_since is not None and time.time() - stagnant_since >= SQUAD_CONFIRM_STAGNANT_WAIT:
                        break
                    if time.time() >= conf_deadline:
                        break
                    await asyncio.sleep(0.3)
                async with ts['members_lock']:
                    conf_set = set(ts.get(bytes([(IlI1IIl1II1ll ^ 207) - 33 & 255 for IlI1IIl1II1ll in [75, 95, 64, 72, 69, 92, 65, 73, 74, 79, 65, 73, 65, 76, 73, 92, 91]]).decode('utf-8'), set()))
                    conf_cnt = len(conf_set)
                    if conf_cnt < TEAM_SIZE:
                        ts['members'] = set(conf_set)
                if conf_cnt < TEAM_SIZE:
                    if _team_active['flag'] and ts.get(bytes([(IIl1111l1II ^ 234) - 16 & 255 for IIl1111l1II in [159, 106, 149, 153, 146]]).decode('utf-8')) == my_epoch:
                        await _trigger_squad_restart(ts, f'Unconfirmed squad ({conf_cnt}/{TEAM_SIZE}) -> auto-rebuilding team', rotate_leader=True)
                    return
            search_logged = False
            _live_hold_logged = False
            incomplete_since = None
            last_start_sent_at = 0.0
            _stale_hold_since = None
            while _team_active['flag'] and ts.get(bytes([(l1I1III11l ^ 120) - 30 & 255 for l1I1III11l in [251, 246, 245, 249, 254]]).decode('utf-8')) == my_epoch:
                try:
                    if bot_state.is_paused(uid_str):
                        break
                    if MAX_CONCURRENT_MATCHES > (35008 ^ 16504) + -51384 and await _get_match_count(uid_str) >= MAX_CONCURRENT_MATCHES:
                        _search_started_at['t'] = None
                        search_logged = False
                        last_start_sent_at = 0.0
                        await asyncio.sleep(1.0)
                        continue
                    async with ts['lock']:
                        if ts['leader_uid'] != uid_str:
                            break
                    _tcnt = await _team_member_count(ts=ts)
                    if _tcnt < TEAM_SIZE:
                        if incomplete_since is None:
                            incomplete_since = time.time()
                        elif time.time() - incomplete_since >= 2.0:
                            await _trigger_squad_restart(ts, f'Member dropped ({_tcnt}/{TEAM_SIZE}) -> auto-rebuilding team')
                            break
                        await asyncio.sleep(0.5)
                        continue
                    incomplete_since = None
                    now_t = time.time()
                    # Hold-while-live-match (MAX_CONCURRENT_MATCHES == 0): after a
                    # match is dispatched the bots stay inside the live match for
                    # its full duration (~8-9 min). The server answers every
                    # start-match with err-9 while an account is occupied, and the
                    # escalation ladder used to spin that into leader rotations +
                    # 3 squad rebuilds + session refresh + repeat for the WHOLE
                    # match (9+ rebuild cycles in the field). Hold the search
                    # until every squad bot's live match has ended instead - the
                    # match-end path re-queues automatically right after.
                    if MAX_CONCURRENT_MATCHES <= 0:
                        _live_hold = await _get_match_count(uid_str) > 0
                        if not _live_hold:
                            async with ts['lock']:
                                _pids_h0 = list(ts['peers'].keys())
                            for _pq0 in _pids_h0:
                                if await _get_match_count(_pq0) > 0:
                                    _live_hold = True
                                    break
                        if _live_hold:
                            async with ts['lock']:
                                ts['searching'] = False
                                ts['search_started_at'] = None
                                ts['queue_cooldown_at'] = 0.0
                                ts['queue_cooldown_seen'] = False
                                _pids_h0 = list(ts['peers'].keys())
                            _search_started_at['t'] = None
                            search_logged = False
                            last_start_sent_at = 0.0
                            # Stale-hold escape: a counter > 0 with NO live match
                            # task alive for any squad bot means the dispatch task
                            # died before its cleanup could decrement (restart
                            # race / pending-task cancel / crashed session) and
                            # the hold would wait for a match that can never end
                            # -> squad stuck forever. Trust the hold only while a
                            # real match task is alive; otherwise clear the
                            # leaked counters and resume the search.
                            _live_uids = [str(uid_str)] + [str(_p) for _p in _pids_h0]
                            if not any(_active_match_tasks.get(_lu) for _lu in _live_uids):
                                if _stale_hold_since is None:
                                    _stale_hold_since = time.time()
                                elif time.time() - _stale_hold_since >= 12.0:
                                    _cleared = 0
                                    for _lu in _live_uids:
                                        for _ in range(5):
                                            if await _get_match_count(_lu) <= 0:
                                                break
                                            await _dec_match(_lu)
                                            _cleared += 1
                                    if _cleared:
                                        print_warning(f'[SQUAD] Stale live-match counter cleared ({_cleared} leaked) -> no live match task running, resuming search')
                                    _live_hold = False
                                    _stale_hold_since = None
                            else:
                                _stale_hold_since = None
                        else:
                            _stale_hold_since = None
                        if _live_hold:
                            if not _live_hold_logged:
                                print_info('[SQUAD] Squad busy in live match -> holding search until match ends (err-9 while busy is expected)...')
                                _live_hold_logged = True
                            await asyncio.sleep(2.0)
                            continue
                    _live_hold_logged = False
                    if not ts.get(bytes([(IIlIllI11ll ^ 155) - 40 & 255 for IIlIllI11ll in [0, 22, 18, 1, 16, 11, 10, 13, 20]]).decode('utf-8')):
                        oid = current_account_data.get(bytes([(l1Illl1I1l ^ 179) - 32 & 255 for l1Illl1I1l in [50, 48, 48, 60, 38, 61, 39, 204, 58, 55]]).decode('utf-8'), own_id_num) if current_account_data else own_id_num
                        try:
                            rdy = ready_for_game(int(oid), current_key, current_iv, region=account_region)
                            if _writer_ref['w'] and (not _writer_ref['w'].is_closing()):
                                _writer_ref['w'].write(rdy)
                                await _writer_ref['w'].drain()
                                await _team_member_mark_ready(uid_str, ts=ts)
                        except Exception as e:
                            if DEBUG_TEAM_PACKETS:
                                print_warning(f'[SQUAD] ready err: {e}')
                        _arev = ts.get(bytes([(IlI1IIl111I ^ 97) - 3 & 255 for IlI1IIl111I in [5, 14, 14, 3, 20, 9, 5, 6, 29, 3, 9, 24, 9, 16, 22]]).decode('utf-8'))
                        if _arev is not None and (not _arev.is_set()):
                            try:
                                await asyncio.wait_for(_arev.wait(), timeout=0.4)
                            except asyncio.TimeoutError:
                                pass
                        # Let the server fully register the squad & ready state
                        # before the first start-match (prevents instant err-9).
                        await asyncio.sleep(2.0)
                        if await _team_member_count(ts=ts) < TEAM_SIZE:
                            continue
                        async with ts['lock']:
                            ts['queue_acked'] = False
                            ts['queue_ack_event'] = asyncio.Event()
                            ts['sm_resend_count'] = 0
                            ts['ack_nudge_count'] = 0
                            ts['dispatch_wait_logged_at'] = 0.0
                        sm = start_match_team(int(oid), current_key, current_iv, region=account_region)
                        if _writer_ref['w'] and (not _writer_ref['w'].is_closing()):
                            _writer_ref['w'].write(sm)
                            await _writer_ref['w'].drain()
                            last_start_sent_at = time.time()
                            now_s = asyncio.get_running_loop().time()
                            if _search_started_at['t'] is None:
                                _search_started_at['t'] = now_s
                            async with ts['lock']:
                                ts['searching'] = True
                                if ts.get(bytes([(lIlIIl1lII1ll ^ 165) - 26 & 255 for lIlIIl1lII1ll in [40, 218, 222, 41, 216, 39, 220, 40, 43, 222, 41, 43, 218, 219, 220, 222, 43]]).decode('utf-8')) is None:
                                    ts['search_started_at'] = now_s
                            if not search_logged:
                                print_info(f'[SEARCH] [{_grp_lbl}] Searching BR Ranked match ({current_search_region}, 4/4 squad, {int(MATCH_SEARCH_TIMEOUT)}s timeout)...')
                                search_logged = True
                            try:
                                for _puid in list(ts['peers'].keys()):
                                    _pam = await _get_match_count(_puid)
                                    if MAX_CONCURRENT_MATCHES <= (21412 ^ 22547) + -2999 or _pam < MAX_CONCURRENT_MATCHES:
                                        bot_state.update_status(_puid, bytes([(l1111Il11I1 ^ 161) - 20 & 255 for l1111Il11I1 in [198, 248, 244, 199, 246, 253, 252, 195, 250]]).decode('utf-8'), _pam)
                            except Exception:
                                pass
                    elif MAX_CONCURRENT_MATCHES > (80589 ^ 97146) + -16823 and ts.get(bytes([(IIl1ll1IlI ^ 111) - 15 & 255 for IIl1ll1IlI in [237, 27, 238, 234, 27, 238, 1, 23, 18, 1, 19, 31, 236, 29, 24, 1, 24, 17, 20, 28]]).decode('utf-8')) and (not ts.get(bytes([(I1llI1llIIl1II ^ 207) - 12 & 255 for I1llI1llIIl1II in [179, 184, 164, 160, 180, 191, 190]]).decode('utf-8'))):
                        _am_hold = await _get_match_count(uid_str)
                        _search_started_at['t'] = None
                        async with ts['lock']:
                            ts['searching'] = False
                            ts['search_started_at'] = None
                        print_info(f'[SQUAD] Server reports active match (051809) -> holding cleanly ({_am_hold} live) until match finishes')
                        _saw_live = _am_hold > (43653 ^ 13207) + -39186
                        _probe_t = time.time()
                        while _team_active['flag'] and ts.get(bytes([(I1Il111l1l1 ^ 178) - 15 & 255 for I1Il111l1l1 in [198, 205, 204, 192, 197]]).decode('utf-8')) == my_epoch and (not bot_state.is_paused(uid_str)):
                            await asyncio.sleep(1.0 if _saw_live else 2.0)
                            async with ts['lock']:
                                _pids_h = list(ts['peers'].keys()) or [uid_str]
                            _any_live = False
                            for _pu in _pids_h:
                                if await _get_match_count(_pu) > (93024 ^ 70353) + -31153:
                                    _any_live = True
                                    break
                            if _any_live:
                                _saw_live = True
                                if MAX_CONCURRENT_MATCHES <= (65417 ^ 54577) + -10936 and time.time() - _probe_t >= 12.0:
                                    _probe_t = time.time()
                                    break
                                continue
                            break
                        async with ts['lock']:
                            ts['server_in_match_hold'] = False
                            ts['queue_acked'] = False
                            ts['queue_cooldown_at'] = 0.0
                            ts['resent_sm_epoch'] = -((87140 ^ 23069) + -69240)
                        if not _team_active['flag'] or ts.get(bytes([(lIIlI1I1l ^ 20) - 36 & 255 for lIIlI1I1l in [157, 128, 135, 147, 152]]).decode('utf-8')) != my_epoch or bot_state.is_paused(uid_str):
                            break
                        oid = current_account_data.get(bytes([(l1IlllIIl ^ 41) - 4 & 255 for l1IlllIIl in [76, 78, 78, 90, 80, 91, 81, 74, 68, 65]]).decode('utf-8'), own_id_num) if current_account_data else own_id_num
                        try:
                            if _writer_ref['w'] and (not _writer_ref['w'].is_closing()):
                                # Small settle gap before re-queueing after a match
                                await asyncio.sleep(2.0)
                                _writer_ref['w'].write(ready_for_game(int(oid), current_key, current_iv, region=account_region))
                                _writer_ref['w'].write(start_match_team(int(oid), current_key, current_iv, region=account_region))
                                await _writer_ref['w'].drain()
                                last_start_sent_at = time.time()
                                now_s2 = asyncio.get_running_loop().time()
                                _search_started_at['t'] = now_s2
                                async with ts['lock']:
                                    ts['searching'] = True
                                    ts['search_started_at'] = now_s2
                                print_info(f'[SEARCH] [{_grp_lbl}] Active match ended -> searching next BR Ranked match ({current_search_region}, 4/4 squad)...')
                        except Exception:
                            pass
                    elif not ts.get(bytes([(I11I1III11I ^ 171) - 20 & 255 for I11I1III11I in [46, 34, 210, 34, 210, 216, 222, 220, 212, 210, 211]]).decode('utf-8')) and (not ts.get(bytes([(lII1I11lll ^ 186) - 27 & 255 for lII1I11lll in [49, 60, 192, 196, 48, 197, 58]]).decode('utf-8'))) and (last_start_sent_at > 0.0):
                        _cd_at = float(ts.get(bytes([(lIIIIlIllIll ^ 229) - 33 & 255 for lIIIIlIllIll in [119, 115, 99, 115, 99, 101, 97, 117, 117, 104, 96, 117, 125, 106, 101, 103, 112]]).decode('utf-8'), 0.0) or 0.0)
                        _last_rx = float(ts.get(bytes([(l1IlllI1I1Il1l ^ 210) - 18 & 255 for l1IlllI1I1Il1l in [172, 161, 87, 84, 163, 167, 83, 83, 172, 164, 83, 91, 82, 163, 86, 88, 163, 161, 84]]).decode('utf-8'), 0.0) or 0.0)
                        _cd_seen = bool(ts.get(bytes([(lIlll1111Il ^ 94) - 4 & 255 for lIlll1111Il in [43, 39, 55, 39, 55, 61, 57, 45, 45, 46, 54, 45, 37, 44, 61, 41, 55, 55, 44]]).decode('utf-8'), False)) and (_last_rx > 0.0 and time.time() - _last_rx < 10.0)
                        _q_age = time.time() - last_start_sent_at
                        _any_live_match = await _get_match_count(uid_str) > (72785 ^ 39429) + -99924
                        if not _any_live_match:
                            async with ts['lock']:
                                _pids_q = list(ts['peers'].keys())
                            for _pq in _pids_q:
                                if await _get_match_count(_pq) > (51072 ^ 54862) + -4558:
                                    _any_live_match = True
                                    break
                        if _cd_at > 0.0 or (MAX_CONCURRENT_MATCHES <= (45152 ^ 55126) + -26422 and (_any_live_match or _cd_seen)):
                            _err9_t0 = float(ts.get('err9_started_at', 0.0) or 0.0)
                            _err9_age = (time.time() - _err9_t0) if (_cd_at > 0.0 and _err9_t0 > 0.0) else 0.0
                            if _cd_at > 0.0 and _err9_age >= 60.0:
                                if _any_live_match:
                                    # err-9 while the squad still has a live match
                                    # means the accounts are simply occupied in the
                                    # running match. Rotating leaders / rebuilding /
                                    # refreshing sessions cannot fix that and only
                                    # churns reconnects for the whole match duration
                                    # (defense-in-depth: the search-loop hold above
                                    # normally prevents ever reaching this point).
                                    # Reset the escalation window and wait - the
                                    # match-end path re-queues automatically.
                                    ts['err9_started_at'] = time.time()
                                    ts['err9_retry_count'] = 0
                                    if not ts.get('err9_live_hold_logged'):
                                        ts['err9_live_hold_logged'] = True
                                        print_info('[QUEUE] err-9 while squad busy in live match -> holding squad (no rebuild) until match ends...')
                                    await asyncio.sleep(2.0)
                                    continue
                                ts['err9_live_hold_logged'] = False
                                _rot9 = int(ts.get('err9_rotations', 0) or 0)
                                if _rot9 < 3:
                                    ts['err9_rotations'] = _rot9 + 1
                                    ts['err9_started_at'] = 0.0
                                    ts['err9_retry_count'] = 0
                                    print_warning(f"[QUEUE] Match server busy (err-9) for ~{int(_err9_age)}s -> rotating leader & rebuilding squad for a fresh attempt ({_rot9 + 1}/3)...")
                                    await _trigger_squad_restart(ts, 'Server busy (err-9) too long -> fresh squad attempt', rotate_leader=True)
                                    break
                                # 3 squad rebuilds already failed -> err-9 is stuck at
                                # session level. Drop cached logins for the whole squad
                                # and force a full session refresh (fresh logins).
                                print_warning(f"[QUEUE] err-9 persists ~{int(_err9_age)}s after {_rot9} squad rebuilds -> refreshing login session for the squad...")
                                try:
                                    async with ts['lock']:
                                        for _pinfo in ts['peers'].values():
                                            _pd = _pinfo.get('data') or {}
                                            for _ck in (_pd.get('auth_uid'), _pd.get('account_id')):
                                                if _ck:
                                                    cache_invalidate(str(_ck))
                                    if current_account_data:
                                        for _ck in (current_account_data.get('auth_uid'), current_account_data.get('account_id')):
                                            if _ck:
                                                cache_invalidate(str(_ck))
                                except Exception:
                                    pass
                                ts['err9_rotations'] = 0
                                await _trigger_squad_restart(ts, 'Server busy (err-9) stuck -> refreshing session', rotate_leader=True)
                                raise ConnectionError('Cache expired')
                            if _cd_at > 0.0 or _cd_seen:
                                # err-9 is a server-side matchmaking cooldown:
                                # retrying too fast keeps resetting it. Back off
                                # progressively instead of hammering.
                                _rc9 = int(ts.get('err9_retry_count', 0) or 0)
                                _ladder9 = (6.0, 10.0, 16.0, 25.0, 40.0, 60.0)
                                _poll_gap = _ladder9[min(_rc9, len(_ladder9) - 1)]
                            else:
                                _poll_gap = 3.0
                            if _q_age >= _poll_gap:
                                oid = current_account_data.get(bytes([(IlllI1ll1I1 ^ 203) - 19 & 255 for IlllI1ll1I1 in [191, 189, 189, 73, 67, 74, 76, 185, 183, 188]]).decode('utf-8'), own_id_num) if current_account_data else own_id_num
                                async with ts['lock']:
                                    ts['ready_seq'] = int(ts.get(bytes([(l11ll1lIll ^ 136) - 14 & 255 for l11ll1lIll in [8, 251, 231, 250, 15, 229, 9, 251, 247]]).decode('utf-8'), (6903 ^ 30787) + -25268)) + ((18090 ^ 81353) + -97122)
                                    ts['queue_cooldown_at'] = 0.0
                                    if _cd_at > 0.0 or _cd_seen:
                                        ts['err9_retry_count'] = int(ts.get('err9_retry_count', 0) or 0) + 1
                                    if not _any_live_match and _cd_at == 0.0 and (_last_rx > 0.0) and (time.time() - _last_rx >= 10.0):
                                        ts['queue_cooldown_seen'] = False
                                    # Episode truly ended: no err-9 for 90s (> max backoff
                                    # gap) -> re-arm the timer/counter for the next one.
                                    if not _any_live_match and _cd_at == 0.0 and (_last_rx > 0.0) and (time.time() - _last_rx >= 90.0):
                                        ts['err9_started_at'] = 0.0
                                        ts['err9_retry_count'] = 0
                                await asyncio.sleep(0.05)
                                try:
                                    if _writer_ref['w'] and (not _writer_ref['w'].is_closing()):
                                        _writer_ref['w'].write(ready_for_game(int(oid), current_key, current_iv, region=account_region))
                                        _writer_ref['w'].write(start_match_team(int(oid), current_key, current_iv, region=account_region))
                                        await _writer_ref['w'].drain()
                                except Exception:
                                    pass
                                if _cd_at > 0.0 or _cd_seen:
                                    print_info(f"[QUEUE] err-9 cooldown active -> retry #{int(ts.get('err9_retry_count', 0) or 0)} for {uid_str} (next attempt in ~{_poll_gap:.0f}s)...")
                                now_cd = asyncio.get_running_loop().time()
                                _search_started_at['t'] = now_cd
                                async with ts['lock']:
                                    ts['search_started_at'] = now_cd
                                last_start_sent_at = time.time()
                        elif 2.5 <= _q_age < 10.5 and int(ts.get('sm_resend_count', 0)) < 3:
                            ts['sm_resend_count'] = int(ts.get('sm_resend_count', 0)) + 1
                            ts['resent_sm_epoch'] = my_epoch
                            oid = current_account_data.get(bytes([(l1lIII11lI1IlI ^ 197) - 5 & 255 for l1lIII11lI1IlI in [163, 173, 173, 177, 191, 182, 188, 161, 171, 172]]).decode('utf-8'), own_id_num) if current_account_data else own_id_num
                            async with ts['lock']:
                                ts['ready_seq'] = int(ts.get(bytes([(l11ll1lIll ^ 136) - 14 & 255 for l11ll1lIll in [8, 251, 231, 250, 15, 229, 9, 251, 247]]).decode('utf-8'), 0)) + 1
                            try:
                                if _writer_ref['w'] and (not _writer_ref['w'].is_closing()):
                                    _writer_ref['w'].write(ready_for_game(int(oid), current_key, current_iv, region=account_region))
                                    _writer_ref['w'].write(start_match_team(int(oid), current_key, current_iv, region=account_region))
                                    await _writer_ref['w'].drain()
                                    print_info(f"[QUEUE] No server ACK yet -> re-sent ready+start-match ({ts.get('sm_resend_count', 0)}/3) [{uid_str}]")
                            except Exception:
                                pass
                            last_start_sent_at = time.time()
                        elif _q_age >= 10.5:
                            await _trigger_squad_restart(ts, bytes([(llIl1I11Il11 ^ 233) - 36 & 255 for llIl1I11Il11 in [155, 122, 173, 189, 190, 189, 189, 173, 124, 112, 96, 112, 96, 173, 140, 142, 134, 173, 184, 139, 173, 127, 96, 111, 112, 100, 121, 97, 100, 123, 98, 173, 113, 96, 108, 120]]).decode('utf-8'), rotate_leader=True)
                            break
                    elif TEAM_MODE and ts.get('queue_acked') and (not ts.get('pk_code')) and (last_start_sent_at > 0.0) and (time.time() - last_start_sent_at >= 20.0) and (int(ts.get('ack_nudge_count', 0)) < 2):
                        # Server ACKed the queue but no match dispatch arrived.
                        # Nudge with a fresh ready+start-match (bumps ready_seq so
                        # all members re-ready) instead of silently idling until
                        # the 45s watchdog rebuilds the whole squad.
                        ts['ack_nudge_count'] = int(ts.get('ack_nudge_count', 0)) + 1
                        oid = current_account_data.get('account_id', own_id_num) if current_account_data else own_id_num
                        async with ts['lock']:
                            ts['ready_seq'] = int(ts.get('ready_seq', 0)) + 1
                        try:
                            if _writer_ref['w'] and (not _writer_ref['w'].is_closing()):
                                _writer_ref['w'].write(ready_for_game(int(oid), current_key, current_iv, region=account_region))
                                _writer_ref['w'].write(start_match_team(int(oid), current_key, current_iv, region=account_region))
                                await _writer_ref['w'].drain()
                                last_start_sent_at = time.time()
                                print_info(f"[QUEUE] ACK ok but no dispatch in 20s -> nudged ready+start-match ({ts.get('ack_nudge_count', 0)}/2) [{uid_str}]")
                        except Exception:
                            pass
                except Exception as e:
                    if DEBUG_TEAM_PACKETS:
                        print_warning(f'[SQUAD] start err: {e}')
                await asyncio.sleep(0.2)
        except asyncio.CancelledError:
            raise
        except Exception as e:
            print_error(f'[SQUAD] coordinator error: {e}')

    async def _member_match_trigger(my_epoch: int, _team_active: dict=None):
        if 84 * 84 + 71 < 0:
            IIl1I1l11 = b'\xb5\xf5\x13\x08\x9a\x14\x9e\x0cU\xc1\x83YK\x9a\xb7\xc0\\\r'
        if _team_active is None:
            _team_active = {bytes([(l1l1ll1lII1 ^ 144) - 20 & 255 for l1l1ll1lII1 in [234, 16, 229, 235]]).decode('utf-8'): True}
        try:
            while _team_active['flag'] and ts.get(bytes([(Illll11l1Il ^ 205) - 14 & 255 for Illll11l1Il in [190, 179, 176, 188, 187]]).decode('utf-8')) == my_epoch:
                async with ts['lock']:
                    ll1l1I1I111 = ts['leader_uid'] == uid_str
                llI11Ill1IlI11 = await _get_match_count(uid_str)
                if not ll1l1I1I111 and (MAX_CONCURRENT_MATCHES <= (81680 ^ 40633) + -106921 or llI11Ill1IlI11 < MAX_CONCURRENT_MATCHES):
                    break
                await asyncio.sleep(0.15 if ll1l1I1I111 else 0.2)
            if not _team_active['flag'] or ts.get(bytes([(IIlIllIlII ^ 17) - 14 & 255 for IIlIllIlII in [98, 111, 108, 96, 103]]).decode('utf-8')) != my_epoch:
                return
            lllIllIlIll = current_account_data.get(bytes([(IIII1ll1I ^ 238) - 8 & 255 for IIII1ll1I in [135, 133, 133, 153, 147, 152, 146, 137, 159, 130]]).decode('utf-8'), uid_str) if current_account_data else uid_str
            IllIIII1Il1 = 0.0
            I1llllIllI = -((6373 ^ 69952) + -68004)
            while _team_active['flag'] and ts.get(bytes([(IIl111lIIl1 ^ 125) - 34 & 255 for IIl111lIIl1 in [250, 239, 236, 248, 247]]).decode('utf-8')) == my_epoch:
                try:
                    if bot_state.is_paused(uid_str):
                        break
                    async with ts['lock']:
                        if ts['leader_uid'] == uid_str:
                            await asyncio.sleep(0.5)
                            continue
                    if MAX_CONCURRENT_MATCHES > (1035 ^ 91165) + -90134 and await _get_match_count(uid_str) >= MAX_CONCURRENT_MATCHES:
                        _search_started_at['t'] = None
                        IllIIII1Il1 = 0.0
                        await asyncio.sleep(0.5)
                        continue
                    async with ts['members_lock']:
                        I1IIIl1I1I = len(ts.get(bytes([(IlllllIlII1 ^ 60) - 6 & 255 for IlllllIlII1 in [85, 73, 72, 80, 83, 68, 79, 87, 86, 89, 79, 87, 79, 84, 87, 68, 69]]).decode('utf-8'), set()))
                    if I1IIIl1I1I < TEAM_SIZE:
                        IllIIII1Il1 = 0.0
                        lIlIIlIlIIII1 = ts.get(bytes([(llll1ll1IlII1 ^ 217) - 36 & 255 for llll1ll1IlII1 in [94, 74, 75, 83, 84, 79, 72, 80, 81, 90, 80, 67, 80, 75, 65]]).decode('utf-8'))
                        if lIlIIlIlIIII1 is not None:
                            try:
                                await asyncio.wait_for(lIlIIlIlIIII1.wait(), timeout=0.2)
                            except asyncio.TimeoutError:
                                pass
                        else:
                            await asyncio.sleep(0.1)
                        continue
                    I1lIl1II1lI1 = time.time()
                    I1IlIllI1lllI = int(ts.get(bytes([(II11IllI11lIIl ^ 78) - 28 & 255 for II11IllI11lIIl in [192, 207, 51, 206, 219, 53, 193, 207, 195]]).decode('utf-8'), (53178 ^ 59582) + -9988))
                    if IllIIII1Il1 == 0.0 or I1IlIllI1lllI != I1llllIllI:
                        if _writer_ref['w'] and (not _writer_ref['w'].is_closing()):
                            try:
                                l1Ill1I111 = ready_for_game(int(lllIllIlIll), current_key, current_iv, region=account_region)
                                _writer_ref['w'].write(l1Ill1I111)
                                await _writer_ref['w'].drain()
                                IllIIII1Il1 = I1lIl1II1lI1
                                I1llllIllI = I1IlIllI1lllI
                                await _team_member_mark_ready(uid_str, ts=ts)
                                if ts.get(bytes([(l1llIlII1l11l ^ 222) - 32 & 255 for l1llIlII1l11l in [77, 91, 95, 76, 93, 86, 87, 80, 89]]).decode('utf-8')) and ts.get(bytes([(l1IlII1Il1I11 ^ 198) - 31 & 255 for l1IlII1Il1I11 in [84, 66, 70, 87, 68, 65, 184, 84, 85, 70, 87, 85, 66, 69, 184, 70, 85]]).decode('utf-8')):
                                    _search_started_at['t'] = ts.get(bytes([(I1lIl1IIl ^ 51) - 40 & 255 for I1lIl1IIl in [168, 190, 186, 169, 184, 163, 180, 168, 175, 186, 169, 175, 190, 191, 180, 186, 175]]).decode('utf-8'))
                                try:
                                    bot_state.update_status(uid_str, bytes([(ll11I1I11l ^ 55) - 9 & 255 for ll11I1I11l in [107, 121, 125, 108, 123, 102, 101, 96, 103]]).decode('utf-8'), await _get_match_count(uid_str))
                                except Exception:
                                    pass
                            except Exception as e:
                                if DEBUG_TEAM_PACKETS:
                                    print_warning(f'[SQUAD] member ready err: {e}')
                except Exception:
                    pass
                await asyncio.sleep(0.25)
        except asyncio.CancelledError:
            raise
        except Exception:
            pass
    try:
        while True:
            writer = None
            gateway_ping_task = None
            team_coord_task = None
            member_trigger_task = None
            conn_team_active = {bytes([(lll111I1IlI11 ^ 200) - 26 & 255 for lll111I1IlI11 in [72, 78, 179, 73]]).decode('utf-8'): True}
            try:
                if bot_state.is_paused(uid_str) or ts.get(bytes([(Il1l11II1lllll ^ 26) - 18 & 255 for Il1l11II1lllll in [159, 109, 105, 158, 111, 96, 107, 159, 156, 155, 152, 152, 109, 108]]).decode('utf-8')):
                    try:
                        bot_state.update_status(uid_str, bytes([(IIlII1lIll11I ^ 155) - 25 & 255 for IIlII1lIll11I in [242, 193, 245, 247, 197, 198]]).decode('utf-8'), await _get_match_count(uid_str))
                    except Exception:
                        pass
                    await asyncio.sleep(2.0)
                    continue
                if current_account_data:
                    fresh = None
                    lookup_uid = str(current_account_data.get(bytes([(I1llI1Il1 ^ 66) - 19 & 255 for I1llI1Il1 in [54, 202, 197, 57, 48, 202, 62, 53]]).decode('utf-8')) or current_account_data.get(bytes([(lI11II1llI ^ 148) - 15 & 255 for lI11II1llI in [16, 236, 231]]).decode('utf-8')) or '')
                    if lookup_uid:
                        fresh = cache_get(lookup_uid)
                    if not fresh and current_account_data.get(bytes([(lI1lllI1I1 ^ 182) - 32 & 255 for lI1lllI1I1 in [55, 35, 34, 62, 201, 34, 57, 61, 51, 56]]).decode('utf-8')):
                        fresh = cache_get(f"tok_{current_account_data['auth_token'][:20]}")
                    if not fresh and current_account_data.get(bytes([(I1lll1l11I1 ^ 80) - 6 & 255 for I1lll1l11I1 in [55, 57, 57, 37, 43, 36, 42, 53, 63, 58]]).decode('utf-8')):
                        fresh = cache_get(str(current_account_data['account_id']))
                    if fresh:
                        if time.time() - session_loaded_at >= TOKEN_CACHE_TTL:
                            print_warning(f'[FUNC] Session age >{TOKEN_CACHE_TTL}s for {uid_str} -> forcing fresh MajorLogin')
                            try:
                                if current_account_data.get(bytes([(IIIIIll1I1 ^ 110) - 31 & 255 for IIIIIll1I1 in [238, 250, 253, 233, 16, 250, 230, 237]]).decode('utf-8')):
                                    cache_invalidate(str(current_account_data['auth_uid']))
                                if current_account_data.get(bytes([(II11IIIlll111I ^ 74) - 32 & 255 for II11IIIlll111I in [203, 223, 222, 194, 53, 222, 197, 193, 207, 196]]).decode('utf-8')):
                                    cache_invalidate(f"tok_{current_account_data['auth_token'][:20]}")
                                if current_account_data.get(bytes([(l1lIIIllI11lll ^ 208) - 21 & 255 for l1lIIIllI11lll in [166, 168, 168, 84, 90, 83, 89, 164, 174, 169]]).decode('utf-8')):
                                    cache_invalidate(str(current_account_data['account_id']))
                            except Exception:
                                pass
                            raise ConnectionError(bytes([(l111I111lI ^ 127) - 33 & 255 for l111I111lI in [27, 253, 251, 246, 249, 62, 249, 230, 238, 245, 236, 249, 250]]).decode('utf-8'))
                        current_account_data = fresh
                        if fresh.get(bytes([(lIl1II1lI ^ 227) - 41 & 255 for lIl1II1lI in [108, 125, 116, 111, 126, 113, 123, 116, 105, 118, 107, 105, 110, 110, 120, 127]]).decode('utf-8')) and bytes([(IlII1llIllII1 ^ 34) - 34 & 255 for IlII1llIllII1 in [126]]).decode('utf-8') in str(fresh['functional_addrs']):
                            ip, port = str(fresh['functional_addrs']).split(bytes([(III1IIlIll1l1l ^ 35) - 40 & 255 for III1IIlIll1l1l in [65]]).decode('utf-8'), (89116 ^ 5526) + -84361)
                        current_key = fresh['aes_ak']
                        current_iv = fresh['iv_i']
                        _pkt_k = (str(fresh['account_id']), str(fresh['token']), int(fresh['server_time']), bytes(current_key), bytes(current_iv), str(fresh.get(bytes([(Il1I1l1lI1 ^ 80) - 9 & 255 for Il1I1l1lI1 in [43, 62, 32, 34, 40, 39]]).decode('utf-8'), account_region)))
                        if _tcp_pkt_cache and _tcp_pkt_cache[0] == _pkt_k:
                            current_token = _tcp_pkt_cache[1]
                            _tcp_pkt_bytes = _tcp_pkt_cache[2]
                        else:
                            current_token = await build_tcp_startup_packet(fresh['account_id'], fresh['token'], fresh['server_time'], current_key, current_iv, region=fresh.get(bytes([(Ill1l111IIll ^ 237) - 36 & 255 for Ill1l111IIll in [123, 100, 102, 96, 126, 127]]).decode('utf-8'), account_region), typ=bytes([(llllll1lI1I1l ^ 234) - 28 & 255 for llllll1lI1I1l in [129, 96, 130, 111, 96, 107]]).decode('utf-8'))
                            _tcp_pkt_bytes = bytes.fromhex(current_token)
                            _tcp_pkt_cache = (_pkt_k, current_token, _tcp_pkt_bytes)
                        session_loaded_at = time.time()
                        if reconnect_count_total > (89082 ^ 81750) + -25772 and NEW_MATCH_DELAY > (58846 ^ 77012) + -117002:
                            print_info(f'[TOKEN] {uid_str}: token reloaded (cached) -> reconnecting for next match')
                        try:
                            lv = int(fresh.get(bytes([(IlIll11ll1lll ^ 205) - 35 & 255 for IlIll11ll1lll in [66, 69, 84, 69, 66]]).decode('utf-8'), current_level) or current_level)
                            if lv != current_level:
                                current_level = lv
                        except Exception:
                            pass
                    elif not current_token or (reconnect_count_total > (29033 ^ 41880) + -54001 and time.time() - session_loaded_at >= TOKEN_CACHE_TTL):
                        print_warning(f'[FUNC] Cache miss/expired {uid_str} -> re-login')
                        try:
                            if current_account_data.get(bytes([(Il1I1ll11l ^ 181) - 32 & 255 for Il1I1ll11l in [52, 32, 33, 61, 202, 32, 60, 49]]).decode('utf-8')):
                                cache_invalidate(str(current_account_data['auth_uid']))
                            if current_account_data.get(bytes([(l11ll11lIIlIIl ^ 64) - 17 & 255 for l11ll11lIIlIIl in [50, 198, 197, 57, 48, 197, 192, 60, 54, 63]]).decode('utf-8')):
                                cache_invalidate(f"tok_{current_account_data['auth_token'][:20]}")
                        except Exception:
                            pass
                        raise ConnectionError(bytes([(I11l1lI1Il ^ 61) - 29 & 255 for I11l1lI1Il in [93, 67, 189, 184, 191, 0, 191, 168, 176, 187, 178, 191, 188]]).decode('utf-8'))
                try:
                    if uid_str in bot_state.accounts:
                        ll = int(bot_state.accounts[uid_str].get(bytes([(l1lII11I1IIlI ^ 83) - 16 & 255 for l1lII11I1IIlI in [47, 38, 213, 38, 47]]).decode('utf-8'), current_level) or current_level)
                        if ll != current_level:
                            print_info(f'[LEVEL] {uid_str}: {current_level} -> {ll}')
                            current_level = ll
                except Exception:
                    pass
                rip = await resolve_host_cloudflare(ip, fallback_tcp=True)
                reader, writer = await asyncio.wait_for(asyncio.open_connection(rip, int(port), family=socket.AF_INET), timeout=8.0)
                conn_opened_at = time.time()
                _writer_ref['w'] = writer
                raw_sock = writer.get_extra_info(bytes([(l111ll11I ^ 239) - 23 & 255 for l111ll11I in [101, 105, 149, 109, 147, 100]]).decode('utf-8'))
                if raw_sock:
                    optimize_tcp_socket(raw_sock)
                await asyncio.sleep(bypass_hello_delay())
                writer.write(_tcp_pkt_bytes or bytes.fromhex(current_token))
                await writer.drain()
                try:
                    ka = await send_keep_alive(account_region)
                    if ka and (not writer.is_closing()):
                        writer.write(ka)
                        await asyncio.wait_for(writer.drain(), timeout=(75987 ^ 49697) + -125679)
                except Exception:
                    pass

                async def func_gateway_keepalive():
                    if 49 * 49 + 67 < 0:
                        lI11II1lI1 = b'\xdc\xd3.\xc8\xf5\x8a]~,m'
                    lI11lIIII = await send_keep_alive(account_region)
                    while True:
                        await asyncio.sleep(bypass_ka_jitter(3.0))
                        try:
                            if writer and (not writer.is_closing()):
                                writer.write(lI11lIIII)
                                await writer.drain()
                        except Exception:
                            break
                gateway_ping_task = asyncio.create_task(func_gateway_keepalive())
                sent_reconnect_leave = False
                if TEAM_MODE and reconnect_count_total > (80716 ^ 25391) + -88163:
                    try:
                        _oid_pre = current_account_data.get(bytes([(I11l11l1Il1l ^ 85) - 30 & 255 for I11l11l1Il1l in [42, 212, 212, 216, 198, 217, 199, 40, 210, 215]]).decode('utf-8'), uid_str) if current_account_data else uid_str
                        writer.write(leave_team(int(_oid_pre), current_key, current_iv, region=account_region))
                        await asyncio.wait_for(writer.drain(), timeout=2.0)
                        sent_reconnect_leave = True
                        await asyncio.sleep(0.25)
                    except Exception:
                        pass
                connection_start_time = asyncio.get_running_loop().time()
                last_watchdog_check = connection_start_time
                _search_started_at['t'] = None
                search_attempts = (75766 ^ 42165) + -99139
                if account_region:
                    current_search_region = str(account_region).upper()
                elif reconnect_count_total > (64361 ^ 7622) + -59055 and reconnect_count_total % REGION_ROTATE_EVERY_N == (82555 ^ 92687) + -10356:
                    region_index = (region_index + ((5554 ^ 71297) + -66354)) % len(REGION_ROTATION_LIST)
                    current_search_region = REGION_ROTATION_LIST[region_index]
                    print_warning(f'[REGION ROTATE] {uid_str} -> {current_search_region}')
                else:
                    current_search_region = REGION_ROTATION_LIST[region_index]
                _conn_id = id(writer)
                async with ts['lock']:
                    my_epoch = int(ts.get(bytes([(ll11IIIIlII1Il ^ 183) - 18 & 255 for ll11IIIIlII1Il in [192, 53, 54, 194, 205]]).decode('utf-8'), (53641 ^ 36889) + -16784))
                    ts['peers'][uid_str] = {bytes([(ll1lIlI11IIl ^ 205) - 22 & 255 for ll1lIlI11IIl in [180, 72, 73, 73, 184, 178, 183]]).decode('utf-8'): _conn_id, bytes([(II11111II1 ^ 61) - 39 & 255 for II11111II1 in [177, 170, 171, 183, 178]]).decode('utf-8'): my_epoch, bytes([(Illll1ll1l ^ 151) - 33 & 255 for Illll1ll1l in [15, 4, 29, 2, 17, 4]]).decode('utf-8'): writer, bytes([(l1Il1I1lI ^ 227) - 25 & 255 for l1Il1I1lI in [158, 153, 110, 153]]).decode('utf-8'): current_account_data, bytes([(l1lII11IlIlIII ^ 230) - 24 & 255 for l1lII11IlIlIII in [101, 155, 119]]).decode('utf-8'): current_key, bytes([(lIl1lI11l11 ^ 19) - 39 & 255 for lIl1lI11l11 in [131, 142]]).decode('utf-8'): current_iv}
                    if len(ts['peers']) >= TEAM_BOTS:
                        _pev = ts.get(bytes([(llll11II11Il1 ^ 70) - 13 & 255 for llll11II11Il1 in [59, 52, 52, 57, 198, 42, 52, 197, 52, 61, 199]]).decode('utf-8'))
                        if _pev is not None:
                            _pev.set()
                    ts.setdefault(bytes([(llI1lll111l1 ^ 209) - 9 & 255 for llI1lll111l1 in [165, 166, 169, 81, 166, 185, 175, 163, 188, 173]]).decode('utf-8'), set()).add(uid_str)
                    if ts.get(bytes([(II1l1IIlIII ^ 166) - 22 & 255 for II1l1IIlIII in [218, 217, 40, 221, 220, 211, 36, 221, 209, 220, 221, 46]]).decode('utf-8')):
                        ts['leader_uid'] = ts['fixed_leader']
                    elif len(ts['known_uids']) >= TEAM_BOTS:
                        ts['fixed_leader'] = min(ts['known_uids'])
                        ts['leader_uid'] = ts['fixed_leader']
                    elif ts['leader_uid'] is None or uid_str < str(ts['leader_uid']):
                        ts['leader_uid'] = uid_str
                print_success(f'[ONLINE] {uid_str} connected (Lv.{current_level} · {current_search_region})')
                if TEAM_MODE:
                    team_coord_task = asyncio.create_task(_team_coordinator(my_epoch, conn_team_active))
                    member_trigger_task = asyncio.create_task(_member_match_trigger(my_epoch, conn_team_active))
                else:
                    await start_game_battle_royale(current_search_region, client_version, writer, current_key, current_iv)
                    _search_started_at['t'] = asyncio.get_running_loop().time()
                    print_info(f'[SEARCH] Solo BR Ranked searching ({current_search_region})...')
                recv_buf = bytearray()

                async def _read_next_frame():
                    if 74 * 74 + 14 < 0:
                        ll1l1II1l1lI1 = b'\x83\x9d\x1c\xa4"{\x83\x17+\x0by\xd7\x000'
                    while True:
                        if len(recv_buf) >= (6081 ^ 96027) + -90325:
                            if recv_buf[1] == (67705 ^ 20067) + -83482:
                                flen = int.from_bytes(recv_buf[2:5], bytes([(IIl1I1lllIlI ^ 148) - 19 & 255 for IIl1I1lllIlI in [225, 232, 238]]).decode('utf-8'))
                                total_len = (90511 ^ 3022) + -92732 + flen
                                if (90606 ^ 65266) + -106268 < flen <= (84877 ^ 22119) + -7658:
                                    while len(recv_buf) < total_len:
                                        more = await asyncio.wait_for(reader.read((8453 ^ 31733) + -15088), timeout=2.0)
                                        if not more:
                                            raise ConnectionError(bytes([(I1lI1lI1IlI ^ 145) - 40 & 255 for I1lI1lI1IlI in [26, 5, 6, 10, 28, 29]]).decode('utf-8'))
                                        recv_buf.extend(more)
                                    frame = bytes(recv_buf[:total_len])
                                    del recv_buf[:total_len]
                                    return frame
                            frame = bytes(recv_buf)
                            recv_buf.clear()
                            return frame
                        if recv_buf:
                            try:
                                more = await asyncio.wait_for(reader.read((81662 ^ 77528) + 4058), timeout=0.15)
                                if getattr(asyncio.current_task(), bytes([(lIIllI11lI ^ 123) - 30 & 255 for lIIllI11lI in [250, 4, 247, 250, 248, 241, 241, 252, 247, 254]]).decode('utf-8'), lambda: (21475 ^ 95704) + -75323)() > (99362 ^ 21372) + -120670:
                                    raise asyncio.CancelledError()
                                if not more:
                                    raise ConnectionError(bytes([(I11I1Ill1IlI1I ^ 192) - 12 & 255 for I11I1Ill1IlI1I in [175, 184, 187, 191, 177, 176]]).decode('utf-8'))
                                recv_buf.extend(more)
                                continue
                            except asyncio.TimeoutError:
                                if getattr(asyncio.current_task(), bytes([(l11llIl11I1I ^ 182) - 13 & 255 for l11llIl11I1I in [198, 216, 205, 198, 196, 207, 207, 192, 205, 194]]).decode('utf-8'), lambda: (99306 ^ 57881) + -90611)() > (47054 ^ 79051) + -99077:
                                    raise asyncio.CancelledError()
                                frame = bytes(recv_buf)
                                recv_buf.clear()
                                return frame
                        chunk = await asyncio.wait_for(reader.read((63594 ^ 50774) + -7740), timeout=1.0)
                        if getattr(asyncio.current_task(), bytes([(IIIIlllIII ^ 135) - 5 & 255 for IIIIlllIII in [239, 225, 244, 239, 237, 246, 246, 233, 244, 235]]).decode('utf-8'), lambda: (77932 ^ 26597) + -87945)() > (16806 ^ 12521) + -29007:
                            raise asyncio.CancelledError()
                        if not chunk:
                            raise ConnectionError(bytes([(Ill1II11lI11l ^ 54) - 21 & 255 for Ill1II11lI11l in [78, 183, 178, 190, 76, 79]]).decode('utf-8'))
                        recv_buf.extend(chunk)
                while True:
                    if getattr(asyncio.current_task(), bytes([(IIIlllllI1l1ll ^ 150) - 19 & 255 for IIIlllllI1l1ll in [224, 226, 23, 224, 238, 233, 233, 234, 23, 236]]).decode('utf-8'), lambda: (18189 ^ 11699) + -27326)() > (6865 ^ 97898) + -91323:
                        raise asyncio.CancelledError()
                    if ts.get(bytes([(Il1ll1lI11I11I ^ 112) - 18 & 255 for Il1ll1lI11I11I in [245, 7, 3, 244, 5, 10, 1, 245, 246, 241, 242, 242, 7, 6]]).decode('utf-8')):
                        raise ConnectionError(bytes([(lIIl1lll111lll ^ 18) - 10 & 255 for lIIl1lll111lll in [79, 125, 121, 110, 127, 96, 56, 111, 108, 107, 104, 104, 125, 124, 56, 110, 125, 111, 108, 121, 110, 108]]).decode('utf-8'))
                    if TEAM_MODE and int(ts.get(bytes([(I11IlI1ll1l1l1 ^ 109) - 22 & 255 for I11IlI1ll1l1l1 in [22, 235, 232, 20, 19]]).decode('utf-8'), (73786 ^ 12130) + -69464)) != my_epoch:
                        raise ConnectionError(bytes([(I1lllII111l ^ 164) - 35 & 255 for I1lllII111l in [210, 48, 60, 32, 35, 231, 34, 56, 34, 43, 44, 231, 49, 44, 50, 51, 32, 49, 51]]).decode('utf-8'))
                    play_matches[:] = [m for m in play_matches if not m.done()]
                    active = await _get_match_count(uid_str)
                    if bot_state.is_paused(uid_str):
                        try:
                            bot_state.update_status(uid_str, bytes([(IllI11llI1IIl ^ 120) - 34 & 255 for IllI11llI1IIl in [10, 27, 15, 13, 31, 30]]).decode('utf-8'), active)
                        except Exception:
                            pass
                        await asyncio.sleep(1.0)
                        last_watchdog_check = asyncio.get_running_loop().time()
                        no_response_count = (19751 ^ 66476) + -85643
                        continue
                    holding_max = MAX_CONCURRENT_MATCHES > (43139 ^ 30917) + -53318 and active >= MAX_CONCURRENT_MATCHES
                    forming_team = TEAM_MODE and await _team_member_count(ts=ts) < TEAM_SIZE
                    if TEAM_MODE and (not forming_team) and ts.get(bytes([(l1IIIl1I11I ^ 165) - 22 & 255 for l1IIIl1I11I in [44, 222, 210, 45, 220, 219, 218, 33, 216]]).decode('utf-8')) and (_search_started_at['t'] is None):
                        _search_started_at['t'] = ts.get(bytes([(I1I1lI1llIlI ^ 203) - 18 & 255 for I1I1lI1llIlI in [78, 188, 184, 79, 190, 177, 186, 78, 77, 184, 79, 77, 188, 189, 186, 184, 77]]).decode('utf-8')) or asyncio.get_running_loop().time()
                    if holding_max:
                        st_label = bytes([(l111I11l1Il1 ^ 219) - 23 & 255 for l111I11l1Il1 in [187, 190, 173, 191, 131, 176, 129, 132]]).decode('utf-8')
                    elif _search_started_at['t'] is not None or (TEAM_MODE and ts.get(bytes([(I1I1111II ^ 22) - 19 & 255 for I1I1111II in [144, 110, 98, 147, 96, 109, 106, 151, 108]]).decode('utf-8')) and (not forming_team)):
                        st_label = bytes([(Ill1IlIll ^ 52) - 18 & 255 for Ill1IlIll in [81, 99, 103, 80, 97, 110, 111, 84, 109]]).decode('utf-8')
                    elif active > (68988 ^ 95268) + -31064:
                        st_label = bytes([(lIlIIll11Il ^ 190) - 14 & 255 for lIlIIll11Il in [233, 226, 211, 229, 241, 220, 239, 232]]).decode('utf-8')
                    elif TEAM_MODE and forming_team:
                        st_label = bytes([(I1I11llIIIlIl ^ 114) - 32 & 255 for I1I11llIIIlIl in [27, 28, 13, 6, 23, 19, 31]]).decode('utf-8')
                    else:
                        st_label = bytes([(l1l111111Il1I1 ^ 208) - 19 & 255 for l1l111111Il1I1 in [178, 177, 143, 140, 177, 136]]).decode('utf-8')
                    try:
                        bot_state.update_status(uid_str, st_label, active)
                    except Exception:
                        pass
                    now = asyncio.get_running_loop().time()
                    any_peer_holding = False
                    if MAX_CONCURRENT_MATCHES > (89986 ^ 4975) + -85229 and TEAM_MODE and (forming_team or _search_started_at['t'] is None) and (not holding_max):
                        try:
                            async with ts['lock']:
                                _pids = list(ts['peers'].keys())
                            for _pid in _pids:
                                if await _get_match_count(_pid) >= MAX_CONCURRENT_MATCHES:
                                    any_peer_holding = True
                                    break
                        except Exception:
                            pass
                    waiting_peers = TEAM_MODE and len(ts['peers']) < TEAM_BOTS
                    any_peer_live = active > (6745 ^ 72998) + -67455
                    if not any_peer_live and MAX_CONCURRENT_MATCHES <= (44242 ^ 62350) + -24412 and TEAM_MODE:
                        try:
                            async with ts['lock']:
                                _pids_lv = list(ts['peers'].keys())
                            for _pid_lv in _pids_lv:
                                if await _get_match_count(_pid_lv) > (55780 ^ 13091) + -60103:
                                    any_peer_live = True
                                    break
                        except Exception:
                            pass
                    if holding_max or any_peer_holding or waiting_peers or (MAX_CONCURRENT_MATCHES <= (80472 ^ 51176) + -130480 and any_peer_live):
                        connection_start_time = now
                        last_watchdog_check = now
                        no_response_count = (80831 ^ 13230) + -67601
                    elif forming_team or _search_started_at['t'] is None:
                        no_response_count = (30897 ^ 57283) + -42866
                        if now - connection_start_time >= MATCH_SEARCH_TIMEOUT + 30.0:
                            await _trigger_squad_restart(ts, f'Team wait >{int(MATCH_SEARCH_TIMEOUT + ((77652 ^ 46170) + -105200))}s -> restarting squad', rotate_leader=True)
                            raise ConnectionError(bytes([(lllI11I1ll ^ 133) - 4 & 255 for lllI11I1ll in [221, 236, 224, 244, 161, 254, 224, 232, 253, 161, 243, 236, 242, 253, 224, 243, 253]]).decode('utf-8'))
                    elif now - last_watchdog_check >= MATCH_WATCHDOG_CHECK:
                        last_watchdog_check = now
                        search_attempts += (52919 ^ 61351) + -8463
                        s_start = ts.get(bytes([(l111lIIII ^ 91) - 17 & 255 for l111lIIII in [223, 45, 41, 216, 47, 34, 43, 223, 222, 41, 216, 222, 45, 46, 43, 41, 222]]).decode('utf-8')) if TEAM_MODE and ts.get(bytes([(IlIlIl1lIlI ^ 227) - 31 & 255 for IlIlIl1lIlI in [113, 103, 99, 114, 97, 100, 107, 110, 101]]).decode('utf-8')) else _search_started_at['t']
                        sd = now - s_start if s_start is not None else 0.0
                        is_leader_now = not TEAM_MODE or ts.get(bytes([(ll11I1ll1l1l ^ 194) - 11 & 255 for ll11I1ll1l1l in [181, 178, 174, 173, 178, 191, 168, 66, 182, 173]]).decode('utf-8')) == uid_str
                        if sd >= MATCH_SEARCH_TIMEOUT and is_leader_now:
                            print_info(f'[SEARCH] Still searching {int(sd)}s / {int(MATCH_SEARCH_TIMEOUT)}s...')
                        if TEAM_MODE and is_leader_now and ts.get('queue_acked') and (not ts.get('pk_code')):
                            _dwl = float(ts.get('dispatch_wait_logged_at', 0.0) or 0.0)
                            if sd >= 15.0 and (now - _dwl) >= 15.0:
                                ts['dispatch_wait_logged_at'] = now
                                print_info(f'[SEARCH] Server has the squad queued - waiting for match dispatch ({int(sd)}s)...')
                        if is_leader_now and (sd >= MATCH_SEARCH_TIMEOUT or search_attempts >= MAX_SEARCH_ATTEMPTS) or (not is_leader_now and sd >= MATCH_SEARCH_TIMEOUT + 15.0):
                            rotate_cycle = False
                            do_refresh = False
                            should_count = True
                            async with ts['lock']:
                                if TEAM_MODE and int(ts.get(bytes([(IIll1lll1I11 ^ 204) - 10 & 255 for IIll1lll1I11 in [186, 167, 177, 178, 165, 178, 191, 187, 163, 181, 179, 178, 165, 163, 182, 181, 161, 190]]).decode('utf-8'), -((47421 ^ 3787) + -47093))) == my_epoch:
                                    should_count = False
                                else:
                                    ts['last_timeout_epoch'] = my_epoch
                                    ts['consecutive_search_timeouts'] = int(ts.get(bytes([(l11l111Il ^ 116) - 3 & 255 for l11l111Il in [18, 6, 5, 2, 28, 18, 12, 3, 24, 13, 28, 22, 2, 28, 16, 1, 18, 31, 22, 3, 24, 4, 28, 6, 12, 3, 2]]).decode('utf-8'), (7184 ^ 6106) + -3018)) + ((54474 ^ 62107) + -9808)
                                c_timeouts = int(ts.get(bytes([(IlII11llI ^ 77) - 7 & 255 for IlII11llI in [39, 59, 56, 55, 33, 39, 49, 54, 61, 48, 33, 43, 55, 33, 37, 52, 39, 34, 43, 54, 61, 57, 33, 59, 49, 54, 55]]).decode('utf-8'), (52669 ^ 66228) + -118537))
                                r_cycles = int(ts.get(bytes([(llIl11IIllIl ^ 197) - 4 & 255 for llIl11IIllIl in [178, 172, 160, 179, 162, 169, 166, 179, 172, 175, 179, 172, 178, 169, 166, 162, 184, 162, 181, 172, 178]]).decode('utf-8'), (16108 ^ 9305) + -6837))
                                if should_count and c_timeouts >= (71841 ^ 25190) + -96965:
                                    if r_cycles >= (28932 ^ 77566) + -90105:
                                        rotate_cycle = True
                                        ts['search_refresh_cycles'] = (87321 ^ 10348) + -97653
                                        ts['consecutive_search_timeouts'] = (67745 ^ 66979) + -3330
                                        ts['search_stopped'] = False
                                    else:
                                        do_refresh = True
                                        ts['search_refresh_cycles'] = (60474 ^ 40808) + -29521
                                        ts['consecutive_search_timeouts'] = (43511 ^ 92565) + -114786
                            if not should_count:
                                if ts.get(bytes([(II1III1II ^ 192) - 22 & 255 for II1III1II in [73, 187, 183, 72, 185, 190, 181, 73, 74, 69, 70, 70, 187, 186]]).decode('utf-8')) or (TEAM_MODE and int(ts.get(bytes([(lIllIlllII ^ 44) - 40 & 255 for lIllIlllII in [161, 180, 187, 167, 188]]).decode('utf-8'), (28397 ^ 17696) + -11213)) != my_epoch):
                                    raise ConnectionError(bytes([(llII11lII ^ 173) - 12 & 255 for llII11lII in [242, 220, 192, 211, 194, 217, 129, 210, 45, 214, 209, 209, 220, 221, 129, 211, 220, 210, 45, 192, 211, 45]]).decode('utf-8') if ts.get(bytes([(lI11IlIIl1IIIl ^ 139) - 24 & 255 for lI11IlIIl1IIIl in [0, 246, 242, 1, 240, 11, 252, 0, 7, 12, 3, 3, 246, 247]]).decode('utf-8')) else bytes([(ll11IIlII1II1 ^ 125) - 22 & 255 for ll11IIlII1II1 in [20, 250, 246, 10, 7, 75, 4, 242, 4, 255, 6, 75, 245, 6, 244, 247, 10, 245, 247]]).decode('utf-8'))
                                continue
                            if rotate_cycle:
                                print_warning(f'[SEARCH] {c_timeouts}x search cycle reset -> rotating leader & rebuilding squad')
                                await _trigger_squad_restart(ts, f'Search cycle reset ({int(MATCH_SEARCH_TIMEOUT)}s) -> rotating leader', rotate_leader=True)
                                raise ConnectionError(bytes([(ll111lI1IIIl1I ^ 103) - 33 & 255 for ll111lI1IIIl1I in [19, 225, 229, 244, 227, 238, 38, 242, 237, 233, 225, 247, 241, 242, 38, 244, 247, 242, 229, 242, 225, 38, 244, 225, 243, 242, 229, 244, 242]]).decode('utf-8'))
                            if do_refresh:
                                print_warning(f'[SEARCH] {c_timeouts}x search timeouts -> refreshing login session for squad')
                                async with ts['lock']:
                                    for _pinfo in ts['peers'].values():
                                        _pd = _pinfo.get(bytes([(lIlI1lIIIllIl ^ 55) - 38 & 255 for lIlI1lIIIllIl in [189, 176, 173, 176]]).decode('utf-8')) or {}
                                        for _ck in (_pd.get(bytes([(l1II1I11Ill1 ^ 231) - 11 & 255 for l1II1I11Ill1 in [139, 103, 152, 148, 141, 103, 147, 136]]).decode('utf-8')), _pd.get(bytes([(IlI1lIlllIll1 ^ 118) - 38 & 255 for IlI1lIlllIll1 in [241, 255, 255, 227, 237, 226, 236, 243, 249, 252]]).decode('utf-8'))):
                                            if _ck:
                                                cache_invalidate(str(_ck))
                                if current_account_data:
                                    for _ck in (current_account_data.get(bytes([(IIlI1lIII11l ^ 52) - 32 & 255 for IIlI1lIII11l in [181, 161, 160, 188, 75, 161, 189, 176]]).decode('utf-8')), current_account_data.get(bytes([(llIII1lII ^ 88) - 17 & 255 for llIII1lII in [42, 44, 44, 216, 222, 39, 221, 40, 34, 45]]).decode('utf-8'))):
                                        if _ck:
                                            cache_invalidate(str(_ck))
                                await _trigger_squad_restart(ts, f'No match in {int(MATCH_SEARCH_TIMEOUT)}s x{c_timeouts} -> refreshing session', rotate_leader=True)
                                raise ConnectionError(bytes([(l1lIlIIl1 ^ 60) - 9 & 255 for l1lIlIIl1 in [112, 86, 80, 77, 82, 21, 82, 189, 69, 78, 71, 82, 81]]).decode('utf-8'))
                            await _trigger_squad_restart(ts, f'No match in {int(MATCH_SEARCH_TIMEOUT)}s -> restarting search', rotate_leader=True)
                            raise ConnectionError(bytes([(lIlIIIIlIlIl ^ 64) - 18 & 255 for lIlIIIIlIlIl in [37, 55, 51, 196, 53, 58, 114, 198, 59, 63, 55, 193, 199, 198, 114, 11, 2, 197, 114, 127, 114, 196, 55, 197, 198, 51, 196, 198]]).decode('utf-8'))
                    try:
                        data = await _read_next_frame()
                    except asyncio.TimeoutError:
                        if getattr(asyncio.current_task(), bytes([(IlIllll11l1l ^ 214) - 36 & 255 for IlIllll11l1l in [81, 83, 68, 81, 95, 70, 70, 91, 68, 93]]).decode('utf-8'), lambda: (30222 ^ 9660) + -21426)() > (64863 ^ 41535) + -24416:
                            raise asyncio.CancelledError()
                        if not holding_max and (not forming_team) and (_search_started_at['t'] is not None):
                            no_response_count += (46187 ^ 41655) + -5851
                            if TEAM_MODE:
                                if no_response_count > max((64277 ^ 39514) + -24881, int(TEAM_IDLE_ITERS_TEAM * 0.3)):
                                    raise ConnectionError(bytes([(lIII1I111lIII ^ 219) - 34 & 255 for lIII1I111lIII in [173, 92, 88, 84, 153, 80, 93, 85, 92, 153, 77, 80, 84, 92, 74, 76, 77]]).decode('utf-8'))
                            elif no_response_count > (92367 ^ 28485) + -67430:
                                raise ConnectionError(bytes([(IlIIIIllII ^ 148) - 40 & 255 for IlIIIIllII in [5, 24, 0, 25]]).decode('utf-8'))
                        continue
                    if not data:
                        raise ConnectionError(bytes([(ll1ll1IIlII1l ^ 180) - 16 & 255 for ll1ll1IIlII1l in [199, 200, 203, 55, 193, 192]]).decode('utf-8'))
                    hex_data = data.hex()
                    pl = len(data)
                    no_response_count = (12402 ^ 75554) + -71504
                    if DEBUG_TEAM_PACKETS and (not hex_data.startswith(bytes([(Illl1l1l1I ^ 167) - 4 & 255 for Illl1l1l1I in [147, 144, 147, 147]]).decode('utf-8'))) and (not hex_data.startswith(bytes([(Il1IlII1lIIllI ^ 159) - 6 & 255 for Il1IlII1lIIllI in [169, 163, 169, 169]]).decode('utf-8'))):
                        print_info(f'[RAW-IN {uid_str}] len={pl} prefix={hex_data[:24]}')
                    if hex_data.startswith(bytes([(IlII1IlIlIlll ^ 201) - 10 & 255 for IlII1IlIlIlll in [243, 165, 243, 243]]).decode('utf-8')) and pl >= (67153 ^ 37301) + -104414:
                        try:
                            _d0b = decode_protobuf_dict_safe(hex_data[10:]) if len(hex_data) > (67879 ^ 31144) + -94341 else {}
                            _kcode = _d0b.get(bytes([(I1I1llIIII ^ 22) - 25 & 255 for I1I1llIIII in [93]]).decode('utf-8'), {}).get(bytes([(I1l1l1l11I ^ 166) - 18 & 255 for I1l1l1l11I in [208, 213, 32, 213]]).decode('utf-8')) if isinstance(_d0b, dict) else None
                            if _kcode == (5454 ^ 62333) + -58920:
                                print_warning(f'[KICK] {uid_str}: server kick (0b00 code=11) -> invalidating cache & re-checking')
                                if current_account_data:
                                    for _ck in (current_account_data.get(bytes([(lII1II1II1l11 ^ 110) - 38 & 255 for lII1II1II1l11 in [233, 245, 244, 224, 235, 245, 225, 228]]).decode('utf-8')), current_account_data.get(bytes([(I111II11l111 ^ 179) - 17 & 255 for I111II11l111 in [193, 199, 199, 51, 53, 204, 54, 195, 201, 198]]).decode('utf-8'))):
                                        if _ck:
                                            cache_invalidate(str(_ck))
                                raise ConnectionError(bytes([(l1l111IIll1II1 ^ 108) - 15 & 255 for l1l111IIll1II1 in [62, 28, 30, 27, 24, 67, 24, 235, 19, 20, 237, 24, 31]]).decode('utf-8'))
                        except ConnectionError:
                            raise
                        except Exception:
                            pass
                        continue
                    if hex_data.startswith(bytes([(ll1IlI11l ^ 88) - 28 & 255 for ll1IlI11l in [20, 10, 20, 20]]).decode('utf-8')) and pl > (6368 ^ 75649) + -81741:
                        await _process_social_packet(data, current_account_data, tag=bytes([(lIIl1llIl1lI ^ 167) - 37 & 255 for lIIl1llIl1lI in [213, 193, 201, 212]]).decode('utf-8'))
                        continue
                    if hex_data.startswith(bytes([(lI1Il1l1I111lI ^ 220) - 19 & 255 for lI1Il1l1I111lI in [152, 152, 159, 159]]).decode('utf-8')) and pl > (15841 ^ 69688) + -77233:
                        if TEAM_MODE and (not sent_reconnect_leave) and (not ts.get(bytes([(lIII1I11Il1 ^ 143) - 25 & 255 for lIII1I11Il1 in [2, 241, 245, 9, 247, 243, 7, 242, 241]]).decode('utf-8'))) and (not ts.get(bytes([(l1I1lllIl1 ^ 39) - 24 & 255 for l1I1lllIl1 in [171, 90, 94, 162, 80, 92, 173, 90, 94, 171, 166, 161, 88]]).decode('utf-8'))) and (not ts.get(bytes([(ll1llll11lI1 ^ 83) - 29 & 255 for ll1llll11lI1 in [213, 216, 192, 213, 194, 209, 195, 47, 195, 209, 216, 194]]).decode('utf-8'))):
                            try:
                                _oid17 = current_account_data.get(bytes([(lI1llllIIll ^ 174) - 14 & 255 for lI1llllIIll in [193, 223, 223, 211, 45, 210, 44, 195, 217, 220]]).decode('utf-8'), uid_str) if current_account_data else uid_str
                                if writer and (not writer.is_closing()):
                                    writer.write(leave_team(int(_oid17), current_key, current_iv, region=account_region))
                                    await writer.drain()
                                    sent_reconnect_leave = True
                                    if DEBUG_TEAM_PACKETS:
                                        print_info(f'[TEAM-CLEAN {uid_str}] Left stale server team on cmd=17')
                            except Exception:
                                pass
                        continue
                    if hex_data.startswith(bytes([(lIIIIlIllI11l ^ 238) - 11 & 255 for lIIIIlIllI11l in [213, 174]]).decode('utf-8')) and pl > (87394 ^ 4123) + -83311:
                        await _handle_team_invite(hex_data, pl, uid_str, current_account_data, current_key, current_iv, writer, ts=ts, expected_epoch=my_epoch)
                        continue
                    if hex_data.startswith(bytes([(IlllIlI1lIII1 ^ 77) - 35 & 255 for IlllIlI1lIII1 in [30, 27, 30, 30]]).decode('utf-8')) and (89420 ^ 65263) + -107417 < pl < (46573 ^ 46411) + -126:
                        try:
                            _d03 = decode_protobuf_dict_safe(hex_data[10:])
                            _f3 = _d03.get(bytes([(I1111IllII1l1I ^ 83) - 24 & 255 for I1111IllII1l1I in [24]]).decode('utf-8'), {}).get(bytes([(I1l1ll1Ill ^ 62) - 40 & 255 for I1l1ll1Ill in [178, 183, 162, 183]]).decode('utf-8')) if isinstance(_d03, dict) else None
                            _f4 = _d03.get(bytes([(l1lI111I1l ^ 209) - 24 & 255 for l1lI111I1l in [157]]).decode('utf-8'), {}).get(bytes([(IllII1I111II1l ^ 139) - 19 & 255 for IllII1I111II1l in [252, 255, 12, 255]]).decode('utf-8')) if isinstance(_d03, dict) else None
                            if TEAM_MODE:
                                if isinstance(_d03, dict) and (bytes([(IlIl1I1I1I1II ^ 137) - 40 & 255 for IlIl1I1I1I1II in [213]]).decode('utf-8') in _d03 or bytes([(l1I1I11l1 ^ 176) - 31 & 255 for l1I1I11l1 in [228]]).decode('utf-8') in _d03):
                                    if not ts.get('queue_acked'):
                                        print_info(f'[QUEUE] Server ACK received - {uid_str} squad queued, waiting for match dispatch...')
                                    ts['queue_acked'] = True
                                    ts['queue_cooldown_at'] = 0.0
                                    ts['err9_started_at'] = 0.0
                                    ts['err9_retry_count'] = 0
                                    ts['err9_rotations'] = 0
                                    _qaev = ts.get(bytes([(Illl11l11Il ^ 124) - 25 & 255 for Illl11l11Il in [246, 242, 2, 242, 2, 4, 6, 0, 248, 4, 2, 243, 2, 251, 241]]).decode('utf-8'))
                                    if _qaev is not None:
                                        _qaev.set()
                                elif _f3 is not None and _f4 is None:
                                    _now_qcd2 = time.time()
                                    ts['queue_cooldown_at'] = _now_qcd2
                                    ts['last_cooldown_rx_at'] = _now_qcd2
                                    ts['queue_acked'] = False
                                    ts['ack_nudge_count'] = 0
                                    ts['sm_resend_count'] = 0
                                    if not ts.get('err9_started_at'):
                                        print_info(f'[QUEUE] Server busy (queue cooldown) - {uid_str} will retry automatically...')
                                        ts['err9_started_at'] = _now_qcd2
                                    ts['queue_cooldown_seen'] = True
                            elif _f3 is not None and _f4 is None:
                                await asyncio.sleep(0.8)
                                if writer and (not writer.is_closing()):
                                    await start_game_battle_royale(current_search_region, client_version, writer, current_key, current_iv)
                                    _search_started_at['t'] = asyncio.get_running_loop().time()
                        except Exception:
                            pass
                        continue
                    if hex_data.startswith(bytes([(ll1lIIIllll1 ^ 176) - 33 & 255 for ll1lIIIllll1 in [225, 228, 225, 225]]).decode('utf-8')) and pl >= (14573 ^ 42481) + -40070:
                        try:
                            res = {}
                            try:
                                res = decode_protobuf_dict_safe(hex_data[10:])
                            except Exception:
                                res = {}
                            if not isinstance(res, dict) or (bytes([(llIIll1ll ^ 145) - 25 & 255 for llIIll1ll in [223]]).decode('utf-8') not in res and bytes([(I11lII1l1 ^ 23) - 7 & 255 for I11lII1l1 in [44, 46]]).decode('utf-8') not in res):
                                for _moff in ((34800 ^ 93847) + -125277, (88719 ^ 52369) + -103958, (46389 ^ 20841) + -58454, (86737 ^ 13658) + -92031, (53515 ^ 54934) + -1945, (92579 ^ 63783) + -102532):
                                    if _moff >= len(hex_data):
                                        continue
                                    try:
                                        _cand = decode_protobuf_dict_safe(hex_data[_moff:])
                                        if not (isinstance(_cand, dict) and (bytes([(IIIl1l1I1II ^ 136) - 28 & 255 for IIIl1l1I1II in [217]]).decode('utf-8') in _cand or bytes([(llIl1lIIl1IIll ^ 49) - 38 & 255 for llIl1lIIl1IIll in [107, 105]]).decode('utf-8') in _cand)):
                                            _cand = _recursive_dict(Parser().parse(hex_data[_moff:]))
                                        if isinstance(_cand, dict) and (bytes([(IlIlllIIIlll1I ^ 44) - 34 & 255 for IlIlllIIIlll1I in [123]]).decode('utf-8') in _cand or bytes([(l11Il11IlIll1 ^ 76) - 41 & 255 for l11Il11IlIll1 in [17, 23]]).decode('utf-8') in _cand):
                                            res = _cand
                                            break
                                    except Exception:
                                        pass
                            token = udp_key = match_code = server_ip_port = None
                            match_account_id = block_val = None
                            if bytes([(ll11lIIII ^ 19) - 14 & 255 for ll11lIIII in [81, 83]]).decode('utf-8') in res and bytes([(l1lIlI1I1ll1Il ^ 219) - 35 & 255 for l1lIlI1I1ll1Il in [92, 95, 76, 95]]).decode('utf-8') in res['42']:
                                match_code = res['42']['data']
                            if bytes([(IlIllI1lI1 ^ 81) - 26 & 255 for IlIllI1lI1 in [30]]).decode('utf-8') in res and bytes([(lI11I1I1I1l ^ 137) - 34 & 255 for lI11I1I1I1l in [15, 10, 31, 10]]).decode('utf-8') in res['5']:
                                r5 = res['5']['data']
                                server_ip_port = r5.get(bytes([(I1IIIl1II11I1I ^ 184) - 4 & 255 for I1IIIl1II11I1I in [142]]).decode('utf-8'), {}).get(bytes([(IlI1I1lIllIIl ^ 174) - 21 & 255 for IlI1I1lIllIIl in [215, 216, 39, 216]]).decode('utf-8'))
                                udp_key = r5.get(bytes([(l1I1111l11 ^ 41) - 6 & 255 for l1I1111l11 in [16]]).decode('utf-8'), {}).get(bytes([(lI1IIlllI ^ 212) - 25 & 255 for lI1IIlllI in [169, 174, 89, 174]]).decode('utf-8'))
                                token = r5.get(bytes([(ll1llll1l ^ 202) - 9 & 255 for ll1llll1l in [247]]).decode('utf-8'), {}).get(bytes([(l111lIl11I ^ 214) - 30 & 255 for l111lIl11I in [84, 169, 68, 169]]).decode('utf-8'))
                                if bytes([(lIIl1lIIll1III ^ 165) - 37 & 255 for lIIl1lIIll1III in [252, 242]]).decode('utf-8') in r5:
                                    match_code = r5['42']['data']
                            if bytes([(I11I11I1ll1II ^ 42) - 30 & 255 for I11I11I1ll1II in [101]]).decode('utf-8') in res and bytes([(I1lI1ll1I1 ^ 79) - 27 & 255 for I1lI1ll1I1 in [48, 51, 192, 51]]).decode('utf-8') in res['1']:
                                match_account_id = res['1']['data']
                            if bytes([(llIlIllII1II ^ 159) - 3 & 255 for llIlIllII1II in [167]]).decode('utf-8') in res and bytes([(lIll1I111 ^ 17) - 16 & 255 for lIll1I111 in [101, 96, 149, 96]]).decode('utf-8') in res['5']:
                                block_val = res['5']['data'].get(bytes([(Il1lIlIIlIl ^ 227) - 40 & 255 for Il1lIlIIlIl in [186]]).decode('utf-8'), {}).get(bytes([(lll1l1I11 ^ 171) - 34 & 255 for lll1l1I11 in [45, 40, 61, 40]]).decode('utf-8'))
                            effective = match_account_id or account_id or bytes([(IlIIIlIll1I ^ 113) - 38 & 255 for IlIIIlIll1I in [25, 27, 244, 25, 4, 11]]).decode('utf-8')
                            if not (token and udp_key and match_code and server_ip_port):
                                print_warning(f'[MATCH?] Dispatch packet skipped - missing fields (code={bool(match_code)}, ip={bool(server_ip_port)}, key={bool(udp_key)}, token={bool(token)}, len={pl})')
                            if token and udp_key and match_code and server_ip_port:
                                print_success(f'[MATCH FOUND] [{_grp_lbl}] {uid_str} ({current_search_region}) -> connecting UDP...')
                                async with ts['lock']:
                                    ts['searching'] = False
                                    ts['search_started_at'] = None
                                    ts['consecutive_search_timeouts'] = (37545 ^ 30882) + -59915
                                    ts['search_refresh_cycles'] = (17694 ^ 27294) + -12160
                                    ts['last_timeout_epoch'] = -((34826 ^ 9386) + -44191)
                                    ts['queue_cooldown_at'] = 0.0
                                    ts['queue_cooldown_seen'] = False
                                    ts['err9_started_at'] = 0.0
                                    ts['err9_rotations'] = 0
                                    ts['err9_retry_count'] = 0
                                    ts['pk_code'] = str(match_code)
                                _search_started_at['t'] = None
                                for tk in (team_coord_task, member_trigger_task):
                                    if tk and (not tk.done()):
                                        tk.cancel()
                                team_coord_task = None
                                member_trigger_task = None
                                conn_team_active['flag'] = False
                                if DEBUG_TEAM_PACKETS:
                                    print_colored(f'[PK] Room={match_code} Server={server_ip_port} Key={udp_key}', Colors.MAGENTA)
                                acc_tok = current_account_data.get(bytes([(IlI1Il11III ^ 184) - 13 & 255 for IlI1Il11III in [214, 200, 200, 202, 56, 56, 212, 57, 196, 192, 202, 195]]).decode('utf-8'), '') if current_account_data else ''
                                mid, mp = (BR_MODE_ID, BR_MAP_ID)
                                tag = bytes([(l1lI1II1lI ^ 120) - 9 & 255 for l1lI1II1lI in [51, 50, 37, 37, 45, 54, 16, 35, 32, 26, 50, 45, 54]]).decode('utf-8')
                                _prof = _get_region_profile(account_region)
                                _cvc = str((current_account_data or {}).get(bytes([(lI1l1111l ^ 22) - 6 & 255 for lI1l1111l in [127, 100, 121, 125, 98, 108, 115, 106, 125, 110, 111, 121, 99, 98, 115, 127, 99, 124, 125]]).decode('utf-8')) or _prof.get(bytes([(I11llI111I1I ^ 118) - 25 & 255 for I11llI111I1I in [10, 243, 244, 8, 241, 251, 14, 249, 8, 253, 250, 244, 254, 241, 14, 10, 254, 11, 8]]).decode('utf-8')) or bytes([(l11IlI1lIIl ^ 85) - 40 & 255 for l11IlI1lIIl in [15, 13, 12, 52, 12, 15, 12, 9, 53, 52]]).decode('utf-8'))
                                thunder, sharma = await build_match_startup_packets(token, udp_key, match_code, effective, block_val or (73717 ^ 3902) + -69835, server_ip=server_ip_port, region=account_region, client_version=client_version, client_version_code=_cvc, access_token=acc_tok, mode_id=mid, map_id=mp)
                                match_index = await _inc_match(uid_str)
                                try:
                                    bot_state.increment_match_started()
                                except Exception:
                                    pass
                                if ENABLE_UDP_SHARDING:
                                    new_match = asyncio.create_task(udp_shard_pool.run_match(server_ip_port, thunder, sharma, udp_key, match_code, effective, current_search_region, client_version, current_key, current_iv, match_index=match_index, on_match_complete=trigger_post_match_refresh, bot_uid=uid_str))
                                else:
                                    new_match = asyncio.create_task(play_game(server_ip_port, thunder, sharma, udp_key, match_code, effective, current_search_region, client_version, current_key, current_iv, match_index=match_index, on_match_complete=trigger_post_match_refresh, bot_uid=uid_str))

                                def _on_match_task_done(_fut, _ts=ts):
                                    _ts['search_stopped'] = False
                                    _ts['consecutive_search_timeouts'] = (66382 ^ 19210) + -84036
                                    _ts['search_refresh_cycles'] = (90014 ^ 63748) + -108186
                                    _ts['last_timeout_epoch'] = -((6847 ^ 49937) + -55725)
                                    _ts['queue_cooldown_at'] = 0.0
                                    _ts['queue_cooldown_seen'] = False
                                    _ts['err9_started_at'] = 0.0
                                    _ts['err9_rotations'] = 0
                                    _ts['err9_retry_count'] = 0
                                    _ts['err9_live_hold_logged'] = False
                                    _ts['server_in_match_hold'] = False
                                new_match.add_done_callback(_on_match_task_done)
                                register_match_task(uid_str, new_match)
                                if current_account_data and current_account_data.get(bytes([(Il1IllIl1 ^ 209) - 23 & 255 for Il1IllIl1 in [169, 93, 90, 174, 167, 93, 81, 170]]).decode('utf-8')):
                                    register_match_task(str(current_account_data['auth_uid']), new_match)
                                play_matches.append(new_match)
                                consecutive_parse_failures = (45989 ^ 92605) + -121368
                                active_now = match_index
                                try:
                                    bot_state.update_status(uid_str, bytes([(llII1l1llIIII ^ 104) - 15 & 255 for llII1l1llIIII in [48, 53, 6, 52, 56, 11, 58, 63]]).decode('utf-8'), active_now)
                                except Exception:
                                    pass
                                _mcap = f'{active_now}/{MAX_CONCURRENT_MATCHES}' if MAX_CONCURRENT_MATCHES > (90729 ^ 98891) + -57378 else f'{active_now} live'
                                _tot_live = await _get_total_match_count()
                                _delay_s = max(0.0, float(NEW_MATCH_DELAY or (29076 ^ 81779) + -85735))
                                _reconn_lbl = f'Next match in {_delay_s:g}s' if _delay_s > (64956 ^ 81756) + -115424 else bytes([(I111II11l ^ 55) - 5 & 255 for I111II11l in [121, 68, 79, 78, 81, 68, 78, 18, 64, 93, 95, 67, 68, 68, 93, 95, 78]]).decode('utf-8')
                                print_success(f'[MATCH FOUND] [{_grp_lbl}] {uid_str} ({current_search_region}) -> {server_ip_port} | Bot #{match_index} ({_mcap}) | Live Total: {_tot_live} · {_reconn_lbl}')
                                async with ts['lock']:
                                    if (ts['peers'].get(uid_str) or {}).get(bytes([(ll111ll1I ^ 218) - 17 & 255 for ll111ll1I in [174, 90, 165, 165, 170, 160, 175]]).decode('utf-8')) == _conn_id:
                                        ts['peers'].pop(uid_str, None)
                                await _team_member_leave(uid_str, ts=ts)
                                await _close_writer_fast(writer)
                                if _delay_s > (5635 ^ 59688) + -65323:
                                    print_info(f'[DELAY] {uid_str}: waiting {_delay_s:g}s before reloading token...')
                                    await asyncio.sleep(_delay_s)
                                reconnects = (98396 ^ 67673) + -34821
                                reconnect_count_total += (7052 ^ 97303) + -92058
                                break
                            else:
                                consecutive_parse_failures += (11338 ^ 45970) + -40919
                                print_warning(f'[FUNC] Non-match big pkt #{consecutive_parse_failures}')
                                if consecutive_parse_failures >= MAX_CONSECUTIVE_PARSE_FAILURES:
                                    consecutive_parse_failures = (4777 ^ 98209) + -93448
                                await _close_writer_fast(writer)
                                await asyncio.sleep(NON_MATCH_RECONNECT_DELAY)
                                break
                        except Exception as e:
                            print_error(f'[FUNC] Match parse: {e}')
                            consecutive_parse_failures += (25163 ^ 79215) + -87843
                            await _close_writer_fast(writer)
                            await asyncio.sleep(NON_MATCH_RECONNECT_DELAY)
                            break
                    if (25225 ^ 94632) + -70403 <= pl <= (36084 ^ 7671) + -37083:
                        continue
            except asyncio.CancelledError:
                print_warning(f'[FUNC] Cancelled — cancel {len(play_matches)} UDP')
                conn_team_active['flag'] = False
                for tk in (team_coord_task, member_trigger_task, gateway_ping_task):
                    if tk and (not tk.done()):
                        tk.cancel()
                for m in play_matches:
                    if not m.done():
                        m.cancel()
                if play_matches:
                    await asyncio.gather(*play_matches, return_exceptions=True)
                play_matches.clear()
                raise
            except Exception as e:
                if gateway_ping_task:
                    gateway_ping_task.cancel()
                err_s = str(e)
                is_clean_restart = bytes([(IIl1llII111l1 ^ 33) - 18 & 255 for IIl1llII111l1 in [165, 86, 164, 167, 82, 165, 167]]).decode('utf-8') in err_s.lower() or bytes([(I111llll11 ^ 136) - 12 & 255 for I111llll11 in [247, 249, 229, 246, 231, 252, 164, 8, 253, 241, 249, 243, 9, 8]]).decode('utf-8') in err_s.lower()
                if not is_clean_restart:
                    print_warning(f'[RECONNECT] {uid_str}: {err_s}')
                play_matches[:] = [m for m in play_matches if not m.done()]
                await _close_writer_fast(writer)
                if bytes([(Ill11ll11III ^ 130) - 12 & 255 for Ill11ll11III in [205, 239, 237, 246, 243, 174, 243, 6, 254, 247, 252, 243, 242]]).decode('utf-8') in err_s:
                    print_warning(f'[LOGIN] Refreshing session for {uid_str}')
                    break
                if conn_opened_at and time.time() - conn_opened_at < 4.0 and (not is_clean_restart):
                    instant_drops += (27181 ^ 71284) + -97368
                    if instant_drops >= (38152 ^ 49811) + -22424:
                        print_warning(f'[LOGIN] {uid_str} dropped immediately {instant_drops}x -> invalidating cache & re-logging in')
                        try:
                            if current_account_data:
                                for ck in (current_account_data.get(bytes([(l11IIl11Il1 ^ 87) - 28 & 255 for l11IIl11Il1 in [42, 198, 199, 211, 44, 198, 210, 215]]).decode('utf-8')), current_account_data.get(bytes([(I1I11l11lI1l ^ 69) - 29 & 255 for I1I11l11lI1l in [59, 197, 197, 201, 215, 206, 212, 57, 195, 196]]).decode('utf-8'))):
                                    if ck:
                                        cache_invalidate(str(ck))
                        except Exception:
                            pass
                        break
                elif conn_opened_at and time.time() - conn_opened_at >= 10.0:
                    instant_drops = (88518 ^ 7619) + -82949
                if is_clean_restart:
                    reconnects = (17047 ^ 51838) + -35049
                    await asyncio.sleep(0.1)
                    continue
                reconnect_count_total += (86153 ^ 3841) + -89991
                reconnects += (86185 ^ 82548) + -4828
                if reconnects > max_reconnects:
                    reconnects = (20952 ^ 84219) + -71971
                    await asyncio.sleep(0.5)
                    continue
                await asyncio.sleep(bypass_human_reconnect_delay(reconnects))
            finally:
                conn_team_active['flag'] = False
                for tk in (team_coord_task, member_trigger_task, gateway_ping_task):
                    if tk and (not tk.done()):
                        tk.cancel()
                await _close_writer_fast(writer)
                async with ts['lock']:
                    if (ts['peers'].get(uid_str) or {}).get(bytes([(lI1l1IIll ^ 29) - 6 & 255 for lI1l1IIll in [116, 104, 105, 105, 120, 114, 119]]).decode('utf-8')) == id(writer):
                        ts['peers'].pop(uid_str, None)
                    if not ts.get(bytes([(l1lll1lIl1lII1 ^ 90) - 19 & 255 for l1lll1lIl1lII1 in [35, 38, 209, 34, 45, 40, 37, 34, 46, 45, 34, 223]]).decode('utf-8')) and ts['leader_uid'] == uid_str:
                        ts['leader_uid'] = min(ts['peers'].keys()) if ts['peers'] else None
                        if DEBUG_TEAM_PACKETS and ts['leader_uid']:
                            print_info(f"[TEAM] new leader: {ts['leader_uid']}")
                await _team_member_leave(uid_str, ts=ts)
    except asyncio.CancelledError:
        for m in play_matches:
            if not m.done():
                m.cancel()
        if play_matches:
            await asyncio.gather(*play_matches, return_exceptions=True)
        play_matches.clear()
        raise

async def informational(addrs, starter_packet, key, iv, region='ID', max_reconnects=3):
    reconnects = (79313 ^ 66795) + -12602
    if not addrs or bytes([(lIIII1l111I ^ 211) - 41 & 255 for lIIII1l111I in [176]]).decode('utf-8') not in str(addrs):
        return
    ip, port = addrs.split(bytes([(I11lIllIIIIlI ^ 80) - 31 & 255 for I11lIllIIIIlI in [9]]).decode('utf-8'))
    if str(port) == bytes([(I1ll1llIl11l ^ 107) - 14 & 255 for I1ll1llIl11l in [42, 44, 47, 44, 44]]).decode('utf-8'):
        return
    while True:
        writer = None
        ping_task = None
        try:
            rip = await resolve_host_cloudflare(ip, fallback_tcp=True)
            reader, writer = await asyncio.wait_for(asyncio.open_connection(rip, int(port), family=socket.AF_INET), timeout=8.0)
            rs = writer.get_extra_info(bytes([(Il1lIIIlIl ^ 66) - 30 & 255 for Il1lIIIlIl in [211, 207, 195, 203, 193, 208]]).decode('utf-8'))
            if rs:
                optimize_tcp_socket(rs)
            writer.write(bytes.fromhex(starter_packet))
            await writer.drain()
            reconnects = (18850 ^ 20146) + -1808
            try:
                ka = await send_keep_alive(region)
                if ka and (not writer.is_closing()):
                    writer.write(ka)
                    await asyncio.wait_for(writer.drain(), timeout=(83696 ^ 11295) + -92908)
            except Exception:
                pass

            async def info_ka():
                if 51 * 51 + 35 < 0:
                    IlIlI1III11 = b'|\x98z\x16\xcd\x19\x07h\x0ba)\xbb\xfb\xaa\xa9`'
                lII1I11llI11l1 = await send_keep_alive(region)
                while True:
                    await asyncio.sleep(bypass_ka_jitter(8.0))
                    try:
                        if writer and (not writer.is_closing()):
                            writer.write(lII1I11llI11l1)
                            await writer.drain()
                    except Exception:
                        break
            ping_task = asyncio.create_task(info_ka())
            while True:
                data = await reader.read((62450 ^ 65071) + 4643)
                if not data:
                    raise ConnectionError(bytes([(IIlIIlll1lIlll ^ 210) - 33 & 255 for IIlIIlll1lIlll in [86, 95, 66, 70, 84, 87]]).decode('utf-8'))
        except asyncio.CancelledError:
            if ping_task:
                ping_task.cancel()
            if writer:
                try:
                    writer.close()
                    await writer.wait_closed()
                except Exception:
                    pass
            raise
        except Exception:
            if ping_task:
                ping_task.cancel()
            if writer:
                try:
                    writer.close()
                    await writer.wait_closed()
                except Exception:
                    pass
            reconnects += (96735 ^ 42926) + -122480
            if reconnects > max_reconnects:
                await asyncio.sleep((3868 ^ 24355) + -20540)
                reconnects = (20310 ^ 53266) + -40772
            else:
                await asyncio.sleep((60330 ^ 63247) + -7332)

def _register_credentials(ad):
    try:
        l1lI11lllIIII = str(ad['account_id'])
        bot_state.account_credentials[l1lI11lllIIII] = ad
        if ad.get(bytes([(III1l1l11lI ^ 124) - 32 & 255 for III1l1l11lI in [253, 233, 232, 244, 3, 233, 245, 248]]).decode('utf-8')):
            bot_state.account_credentials[str(ad['auth_uid'])] = ad
        if ad.get(bytes([(l11l11Il1IlI ^ 48) - 19 & 255 for l11l11Il1IlI in [68, 184, 183, 75, 66, 183, 178, 78, 72, 177]]).decode('utf-8')):
            bot_state.account_credentials[f"tok_{ad['auth_token'][:20]}"] = ad
    except Exception:
        pass

async def refresh_account_profile(ad_or_uid):
    if 59 * 59 + 44 < 0:
        ll1I1lIII1 = b'\x9b\x02\xf4z\xaaJ\xc7d\xd6%'
    try:
        if isinstance(ad_or_uid, str):
            uid = str(ad_or_uid)
            ad = bot_state.account_credentials.get(uid)
        else:
            ad = ad_or_uid
            uid = str(ad.get(bytes([(lIlIIIl1l1l ^ 43) - 25 & 255 for lIlIIIl1l1l in [81, 87, 87, 163, 165, 172, 166, 83, 169, 86]]).decode('utf-8'))) if ad else bytes([(lIlll1111 ^ 158) - 37 & 255 for lIlll1111 in [250]]).decode('utf-8')
        if not ad:
            return
        url = ad.get(bytes([(lIl1lI1Il111I ^ 203) - 34 & 255 for lIl1lI1Il111I in [94, 76, 95, 83, 76, 95, 74, 92, 95, 69]]).decode('utf-8'))
        token = ad.get(bytes([(ll1II1II111lI1 ^ 215) - 16 & 255 for ll1II1II111lI1 in [83, 168, 172, 162, 169]]).decode('utf-8'))
        rel = ad.get(bytes([(lIIl1Il11111 ^ 95) - 3 & 255 for lIIl1Il11111 in [42, 55, 48, 55, 59, 41, 55, 61, 38, 55, 42, 41, 51, 45, 46]]).decode('utf-8'))
        payload = ad.get(bytes([(lIl111lI1I11Il ^ 31) - 29 & 255 for lIl111lI1I11Il in [150, 147, 155, 153, 148, 99, 146, 97, 137, 150, 147, 97, 158, 99, 158, 97, 142, 97]]).decode('utf-8'))
        if not (url and token and rel and payload):
            return
        res = await send_getlogin(payload, url, token, rel)
        if not res:
            return
        rp, dd = res

        def _si(v, d):
            if 61 * 61 + 52 < 0:
                I1I111II1 = b'\x1a\xf7\x01\xe7\x80:\x18\xe4w\x1f\x04\xccG'
            try:
                if v is None or v == '':
                    return d
                return int(v)
            except Exception:
                return d
        level = _si(get_proto_field(dd, (3542 ^ 72500) + -71388, None), None)
        exp = _si(get_proto_field(dd, (46987 ^ 62725) + -17031, None), None)
        likes = _si(get_proto_field(dd, (75986 ^ 85761) + -26571, None), None)
        try:
            nick = rp.nickname or get_proto_field(dd, (34356 ^ 79833) + -111081, '') or ''
        except Exception:
            nick = ''
        if level is None and exp is None:
            return
        level = level if level is not None else (20462 ^ 91291) + -76660
        exp = exp if exp is not None else (44025 ^ 7360) + -46905
        likes = likes if likes is not None else (38217 ^ 19347) + -57050
        acc_id = str(ad['account_id'])
        old_lv = (26246 ^ 99418) + -123612
        old_ex = (30392 ^ 44833) + -55705
        try:
            if acc_id in bot_state.accounts:
                old_lv = int(bot_state.accounts[acc_id].get(bytes([(IlIlll1I1IlI ^ 142) - 3 & 255 for IlIlll1I1IlI in [225, 230, 247, 230, 225]]).decode('utf-8'), (59311 ^ 42206) + -17265) or (74043 ^ 25559) + -82668)
                old_ex = int(bot_state.accounts[acc_id].get(bytes([(Illl1ll1lIll ^ 204) - 13 & 255 for Illl1ll1lIll in [190, 73, 177]]).decode('utf-8'), (6178 ^ 82194) + -88368) or (34987 ^ 29568) + -64299)
        except Exception:
            pass
        try:
            bot_state.update_exp(acc_id, exp, level)
        except Exception:
            pass
        if likes > (7307 ^ 82666) + -89697 and acc_id in bot_state.accounts:
            bot_state.accounts[acc_id]['likes'] = likes
        if nick and acc_id in bot_state.accounts:
            bot_state.accounts[acc_id]['nickname'] = nick
        _update_cache_profile(ad, level, exp)
        ad['level'] = level
        ad['exp'] = exp
        if likes > (25591 ^ 62371) + -36948:
            ad['likes'] = likes
        if nick:
            ad['nickname'] = nick
        pass
    except Exception:
        pass

async def process_account_uid_pass(uid, password, region_hint=None):
    if 45 * 45 + 84 < 0:
        l11lII1I1111 = b'\x90+\xf6\xd6n\x8bSY,\x8dS\xf8'
    Illl111l1Il1l = cache_get(uid)
    if Illl111l1Il1l and Illl111l1Il1l.get(bytes([(lIllI1lI1IIlI ^ 135) - 21 & 255 for lIllI1lI1IIlI in [14, 3, 7, 253, 4]]).decode('utf-8')) and Illl111l1Il1l.get(bytes([(l1l1111I11lI ^ 237) - 30 & 255 for l1l1111I11lI in [146, 108, 108, 110, 124, 124, 144, 127, 96, 100, 110, 97]]).decode('utf-8')):
        if DEBUG_TEAM_PACKETS:
            print_success(f'[CACHE] {uid} loaded')
        lII11I1Il = str(Illl111l1Il1l['account_id'])
        bot_state.register_account(uid=lII11I1Il, nickname=Illl111l1Il1l.get(bytes([(III1Il1IlIlI ^ 127) - 32 & 255 for III1Il1IlIlI in [241, 246, 252, 244, 241, 254, 242, 250]]).decode('utf-8'), f'Player_{lII11I1Il}'), region=Illl111l1Il1l.get(bytes([(lIlII1IIll1 ^ 72) - 19 & 255 for lIlII1IIll1 in [205, 48, 50, 52, 202, 201]]).decode('utf-8'), bytes([(IlIl11I11 ^ 200) - 10 & 255 for IlIl11I11 in [132, 134]]).decode('utf-8')), level=Illl111l1Il1l.get(bytes([(I1I1I11Ill1lI ^ 134) - 3 & 255 for I1I1I11Ill1lI in [233, 238, 255, 238, 233]]).decode('utf-8'), (38859 ^ 93876) + -129406), exp=Illl111l1Il1l.get(bytes([(l11111Il1111 ^ 182) - 5 & 255 for l11111Il1111 in [220, 203, 195]]).decode('utf-8'), (82723 ^ 82041) + -858), likes=Illl111l1Il1l.get(bytes([(llI11111I111Il ^ 24) - 26 & 255 for llI11111I111Il in [158, 155, 157, 103, 149]]).decode('utf-8'), (86397 ^ 73781) + -29000), token=Illl111l1Il1l.get(bytes([(IIlIIllIl ^ 141) - 8 & 255 for IIlIIllIl in [241, 250, 254, 224, 251]]).decode('utf-8')), auth_uid=str(uid))
        _register_credentials(Illl111l1Il1l)
        return Illl111l1Il1l
    print_info(f'[LOGIN] UID {uid}...')
    try:
        region_hint = str(region_hint or bytes([(l1I1llIIllllll ^ 239) - 20 & 255 for l1I1llIIllllll in [185, 183]]).decode('utf-8')).upper()
        IlI1l1111lll1 = REGION_LANG.get(region_hint, bytes([(IIlll1I1lIl ^ 158) - 31 & 255 for IIlll1I1lIl in [26, 19]]).decode('utf-8'))
        lIII1ll11llI = await version_config(region_hint)
        if not lIII1ll11llI:
            return None
        II11l11llI1, lI1l1llI1IIl1, IIlIIlI1I1, IlIIll1llIl, I1ll1I1lIl1I1 = lIII1ll11llI
        I1II1l1I1Illl = II11l11llI1 or bytes([(lI111II1ll ^ 107) - 26 & 255 for lI111II1ll in [2, 55, 36, 59]]).decode('utf-8')
        I111IIIl1I111 = bytes([(Il1IIIlI1II1Il ^ 33) - 33 & 255 for Il1IIIlI1II1Il in [115, 110, 115, 117, 119, 110, 117]]).decode('utf-8')
        ll1lIIIl1I = _get_region_profile(region_hint)['client_version_code']
        lI11l1lllIlI1 = await get_access_token(uid, password)
        if lI11l1lllIlI1 == bytes([(ll1Ill1I111 ^ 172) - 21 & 255 for ll1Ill1I111 in [251, 250, 207, 207, 246, 245]]).decode('utf-8'):
            return bytes([(IIll11IlII11l ^ 226) - 8 & 255 for IIll11IlII11l in [168, 171, 180, 180, 175, 174]]).decode('utf-8')
        if not lI11l1lllIlI1:
            return None
        IIII11IIl1I, I1l1II11l111, IlIIlIll1 = lI11l1lllIlI1
        I1llI1ll1lII = get_device_for_account(uid)
        I1Ill1Ill1Il1 = None
        try:
            l1I1IlIII, l11IlIIII1llI1 = await get_payload(I1l1II11l111, IIII11IIl1I, str(IlIIlIll1), I111IIIl1I111, lang_code=IlI1l1111lll1, region=region_hint, uid_hint=uid, client_version_code=ll1lIIIl1I)
            I11IlIlll = l1I1IlIII
            I1Ill1Ill1Il1 = l11IlIIII1llI1
        except Exception:
            I11IlIlll = await build_majorlogin_payload(IIII11IIl1I, I1l1II11l111, IlIIlIll1, I111IIIl1I111, I1llI1ll1lII, region=region_hint, client_version_code=ll1lIIIl1I)
        if not I11IlIlll:
            return None
        l1Il1II1IIl1Il = await send_majorlogin(I11IlIlll, I1II1l1I1Illl, IIlIIlI1I1)
        if l1Il1II1IIl1Il == bytes([(IIllllIlIII11 ^ 170) - 13 & 255 for IIllllIlIII11 in [229, 228, 241, 241, 248, 251]]).decode('utf-8'):
            return bytes([(lI1lIIlI1IlI ^ 105) - 6 & 255 for lI1lIIlI1IlI in [33, 46, 61, 61, 34, 35]]).decode('utf-8')
        if l1Il1II1IIl1Il is None:
            return None
        IlIll1lI11l1l = l1Il1II1IIl1Il.region or region_hint or get_proto_field(None, (28701 ^ 31762) + -3084, bytes([(IllIlI11I1lI1 ^ 69) - 40 & 255 for IllIlI11I1lI1 in [52, 41]]).decode('utf-8'))
        llI1lIIllI = _normalize_server_url(l1Il1II1IIl1Il.url, IlIll1lI11l1l)
        IIlI1l1lllll1I = await send_getlogin(I1Ill1Ill1Il1 or I11IlIlll, llI1lIIllI, l1Il1II1IIl1Il.token, I1II1l1I1Illl)
        if IIlI1l1lllll1I is None:
            return None
        ll1111I1lI1II, lIIIl11I1lI = IIlI1l1lllll1I
        lII11I1Il = str(l1Il1II1IIl1Il.account_id)
        I11Illl1lIllI1 = int(get_proto_field(lIIIl11I1lI, (72643 ^ 70146) + -2491, (26092 ^ 47579) + -56374) or (56065 ^ 56420) + -1892)
        IllllllI11ll = int(get_proto_field(lIIIl11I1lI, (67066 ^ 94246) + -30165, (66541 ^ 63494) + -130027) or (65901 ^ 70406) + -4715)
        lIll1IIlI = int(get_proto_field(lIIIl11I1lI, (40456 ^ 9363) + -47763, (63228 ^ 73315) + -125087) or (98237 ^ 88611) + -9630)
        l1IIlll1I1llI = ll1111I1lI1II.nickname or get_proto_field(lIIIl11I1lI, (95408 ^ 62631) + -98323, f'Player_{lII11I1Il}')
        lI1llIlIl11IIl = l1Il1II1IIl1Il.region or get_proto_field(lIIIl11I1lI, (39944 ^ 20454) + -54251, bytes([(I1III11ll ^ 159) - 19 & 255 for I1III11ll in [195, 200]]).decode('utf-8'))
        llI1lIIllI = _normalize_server_url(llI1lIIllI, lI1llIlIl11IIl)
        bot_state.register_account(uid=lII11I1Il, nickname=l1IIlll1I1llI, region=lI1llIlIl11IIl, level=I11Illl1lIllI1, exp=IllllllI11ll, likes=lIll1IIlI, token=l1Il1II1IIl1Il.token, auth_uid=str(uid))
        print_success(f'[OK] {lII11I1Il} | {l1IIlll1I1llI} | Lvl{I11Illl1lIllI1} | BATTLE ROYALE')
        IIllllIIlI = _HTTP_REL_OVERRIDE.get(llI1lIIllI.replace(bytes([(IlIllIllllI1l ^ 134) - 31 & 255 for IlIllIllllI1l in [1, 21, 21, 9, 20, 223, 200, 200]]).decode('utf-8'), '').replace(bytes([(IlI1l111lI ^ 121) - 13 & 255 for IlI1l111lI in [12, 248, 248, 4, 62, 69, 69]]).decode('utf-8'), '').split(bytes([(l1I111lIlI1lI1 ^ 175) - 10 & 255 for l1I111lIlI1lI1 in [150]]).decode('utf-8'))[0]) or I1II1l1I1Illl
        II1l11II11Il = {bytes([(lI1lI1I11IlI ^ 84) - 27 & 255 for lI1lI1I11IlI in [40, 42, 42, 222, 196, 221, 219, 46, 208, 43]]).decode('utf-8'): l1Il1II1IIl1Il.account_id, bytes([(lIIll11llI ^ 185) - 29 & 255 for lIIll11llI in [50, 63, 57, 49, 50, 199, 51, 59]]).decode('utf-8'): l1IIlll1I1llI, bytes([(IlII11lII ^ 233) - 19 & 255 for IlII11lII in [108, 145, 147, 149, 107, 104]]).decode('utf-8'): lI1llIlIl11IIl, bytes([(Ill11IlII1 ^ 201) - 22 & 255 for Ill11IlII1 in [75, 178, 69, 178, 75]]).decode('utf-8'): I11Illl1lIllI1, bytes([(Ill1lII111l1I1 ^ 174) - 12 & 255 for Ill1lII111l1I1 in [223, 42, 210]]).decode('utf-8'): IllllllI11ll, bytes([(IIll1I1ll ^ 157) - 20 & 255 for IIll1I1ll in [29, 224, 226, 228, 26]]).decode('utf-8'): lIll1IIlI, bytes([(l1lll1I11Ill1 ^ 99) - 39 & 255 for l1lll1I11Ill1 in [245, 244, 239, 246, 229, 243, 232]]).decode('utf-8'): IIII11IIl1I, bytes([(l1lIIllIll1II ^ 83) - 9 & 255 for l1lIIllIll1II in [57, 63, 63, 61, 47, 47, 59, 46, 43, 39, 61, 36]]).decode('utf-8'): I1l1II11l111, bytes([(llllIlII1Il ^ 137) - 5 & 255 for llllIlII1Il in [252, 248, 239, 240, 226, 253, 254, 251]]).decode('utf-8'): str(IlIIlIll1), bytes([(I1lIlllIlIl11I ^ 45) - 12 & 255 for I1lIlllIlIl11I in [173, 86, 90, 92, 87]]).decode('utf-8'): l1Il1II1IIl1Il.token, bytes([(lIl1III1I1I1 ^ 226) - 15 & 255 for lIl1III1I1I1 in [96, 150, 99, 103, 150, 99, 140, 97, 154, 158, 150]]).decode('utf-8'): l1Il1II1IIl1Il.server_time, bytes([(lIl11I11I1I ^ 228) - 13 & 255 for lIl11I11I1I in [138, 150, 100, 136, 138, 156]]).decode('utf-8'): l1Il1II1IIl1Il.aes_ak, bytes([(lI11l11I11Il ^ 198) - 5 & 255 for lI11l11I11Il in [168, 189, 162, 168]]).decode('utf-8'): l1Il1II1IIl1Il.iv_i, bytes([(IlllIIlI11l1I ^ 89) - 31 & 255 for IlllIIlI11l1I in [220, 205, 212, 219, 202, 209, 215, 212, 217, 210, 39, 217, 218, 218, 200, 203]]).decode('utf-8'): ll1111I1lI1II.functional_addrs or get_proto_field(lIIIl11I1lI, (35853 ^ 61519) + -31796), bytes([(I11ll1IlIl1 ^ 137) - 9 & 255 for I11ll1IlIl1 in [251, 254, 230, 241, 242, 255, 227, 244, 251, 241, 254, 227, 252, 225, 227, 228, 228, 242, 245]]).decode('utf-8'): ll1111I1lI1II.informational_addrs or get_proto_field(lIIIl11I1lI, (2155 ^ 35380) + -33343), bytes([(Il111I111I ^ 19) - 24 & 255 for Il111I111I in [153, 110, 151, 110, 106, 152, 110, 100, 157, 110, 153, 152, 146, 148, 149]]).decode('utf-8'): IIllllIIlI, bytes([(I1l1IlI111llI ^ 163) - 6 & 255 for I1l1IlI111llI in [202, 209, 204, 200, 215, 217, 198, 223, 200, 219, 218, 204, 214, 215]]).decode('utf-8'): I111IIIl1I111, bytes([(Il11111ll11ll ^ 236) - 25 & 255 for Il11111ll11ll in [144, 105, 110, 146, 107, 97, 148, 99, 146, 103, 96, 110, 100, 107, 148, 144, 100, 145, 146]]).decode('utf-8'): ll1lIIIl1I, bytes([(lII1I1llI ^ 63) - 27 & 255 for lII1I1llI in [177, 191, 178, 174, 191, 178, 69, 175, 178, 184]]).decode('utf-8'): llI1lIIllI, bytes([(IIlIl11l1II11l ^ 171) - 8 & 255 for IIlIl11l1II11l in [223, 220, 196, 218, 221, 204, 219, 220, 208, 215]]).decode('utf-8'): str(IIlIIlI1I1), bytes([(l1I111llI ^ 165) - 10 & 255 for l1I111llI in [211, 220, 212, 214, 221, 204, 223, 206, 38, 211, 220, 206, 203, 204, 203, 206, 219, 206]]).decode('utf-8'): I1Ill1Ill1Il1 or I11IlIlll, bytes([(lllIl1llI1 ^ 192) - 20 & 255 for lllIl1llI1 in [181, 73, 72, 188, 179, 72, 77, 68, 185]]).decode('utf-8'): bytes([(ll11Il1I111II ^ 152) - 30 & 255 for ll11Il1I111II in [29, 11, 27, 9, 10]]).decode('utf-8'), bytes([(IIIllIIIII ^ 99) - 21 & 255 for IIIllIIIII in [21, 233, 234, 30, 23, 233, 29, 26]]).decode('utf-8'): uid, bytes([(lI1IlI1II1II1I ^ 44) - 40 & 255 for lI1IlI1II1II1I in [165, 177, 176, 188, 171, 180, 165, 183, 183, 179, 187, 182, 160]]).decode('utf-8'): password}
        _register_credentials(II1l11II11Il)
        cache_set(uid, II1l11II11Il)
        return II1l11II11Il
    except Exception as e:
        print_error(f'process_account_uid_pass: {e}')
        traceback.print_exc()
        return None

async def process_account_token(access_token):
    IIll1Il1llIl1 = f'tok_{access_token[:20]}'
    I1I1IlI1Il111 = cache_get(IIll1Il1llIl1)
    if I1I1IlI1Il111:
        lI1II1l1lI1I11 = str(I1I1IlI1Il111['account_id'])
        bot_state.register_account(uid=lI1II1l1lI1I11, nickname=I1I1IlI1Il111.get(bytes([(IIII11IlI11lII ^ 144) - 24 & 255 for IIII11IlI11lII in [22, 17, 235, 19, 22, 233, 21, 237]]).decode('utf-8'), f'Player_{lI1II1l1lI1I11}'), region=I1I1IlI1Il111.get(bytes([(I1I1lI1Il ^ 202) - 26 & 255 for I1I1lI1Il in [70, 181, 75, 73, 67, 66]]).decode('utf-8'), bytes([(lII11ll1IlIlll ^ 68) - 14 & 255 for lII11ll1IlIlll in [19, 22]]).decode('utf-8')), level=I1I1IlI1Il111.get(bytes([(II11lIlI11 ^ 168) - 32 & 255 for II11lIlI11 in [36, 45, 62, 45, 36]]).decode('utf-8'), (16098 ^ 39602) + -42063), exp=I1I1IlI1Il111.get(bytes([(lIl1I11IllII1I ^ 19) - 5 & 255 for lIl1I11IllII1I in [121, 110, 102]]).decode('utf-8'), (78576 ^ 73024) + -12208), likes=I1I1IlI1Il111.get(bytes([(IIlllIIIIl ^ 155) - 35 & 255 for IIlllIIIIl in [20, 23, 21, 19, 13]]).decode('utf-8'), (10243 ^ 81045) + -70806))
        _register_credentials(I1I1IlI1Il111)
        return I1I1IlI1Il111
    print_info(bytes([(l11lIl1II ^ 187) - 24 & 255 for l11lIl1II in [200, 223, 220, 228, 218, 221, 206, 131, 215, 60, 56, 198, 61, 253, 253, 253]]).decode('utf-8'))
    try:
        III111I1ll1lI = await version_config()
        if not III111I1ll1lI:
            return None
        I1I111l1IlIll, ll1lll11lI1l, Ill1lIlI1lIII, IIIlll11l, IIll1IIl11 = III111I1ll1lI
        import requests
        IlIIIII11lIIl1 = f'https://100067.connect.garena.com/oauth/token/inspect?token={access_token}'
        IlI1ll1ll111Il = {bytes([(l1l111I1II ^ 26) - 41 & 255 for l1l111I1II in [100, 134, 148, 129, 76, 112, 138, 148, 141, 135]]).decode('utf-8'): bytes([(Il1I1IIIll1l ^ 225) - 15 & 255 for Il1I1IIIll1l in [183, 145, 96, 149, 156, 145, 189, 131, 178, 187, 223, 162, 220, 222, 220, 161, 169, 190, 162, 214, 183, 222, 161, 161, 177, 206, 171, 177, 156, 146, 96, 159, 153, 146, 206, 169, 171, 149, 156, 171, 133, 131, 171, 217]]).decode('utf-8')}
        l1l111lI1l = await asyncio.to_thread(requests.get, IlIIIII11lIIl1, headers=IlI1ll1ll111Il, timeout=(80611 ^ 77060) + -6109)
        IIll1IlIIl = l1l111lI1l.json()
        if bytes([(Il1l1I1IIlIl ^ 103) - 31 & 255 for Il1l1I1IIlIl in [227, 246, 246, 233, 246]]).decode('utf-8') in IIll1IlIIl:
            return None
        IlIIll1llI = IIll1IlIIl.get(bytes([(lIIlII111l ^ 90) - 4 & 255 for lIIlII111l in [41, 46, 51, 40, 57, 55, 50]]).decode('utf-8'))
        lIl1I1II1l1II1 = IIll1IlIIl.get(bytes([(IIl11llIlll1l ^ 136) - 39 & 255 for IIl11llIlll1l in [31, 27, 0, 19, 5, 30, 17, 28]]).decode('utf-8'), (17344 ^ 96915) + -80207)
        if not IlIIll1llI:
            return None
        lI11II1lll = get_device_for_account(IlIIll1llI)
        IIIl1I11Ill, IIIll11l1l1II = await get_payload(access_token, IlIIll1llI, str(lIl1I1II1l1II1), ll1lll11lI1l, region=bytes([(IlIllllII11 ^ 108) - 13 & 255 for IlIllllII11 in [58, 61]]).decode('utf-8'), uid_hint=IlIIll1llI)
        if not IIIl1I11Ill:
            return None
        III1lI1l1 = await send_majorlogin(IIIl1I11Ill, I1I111l1IlIll, Ill1lIlI1lIII)
        if III1lI1l1 == bytes([(ll11Il1II1I ^ 228) - 39 & 255 for ll11Il1II1I in [141, 140, 145, 145, 136, 143]]).decode('utf-8'):
            return bytes([(lI11llI1lI11 ^ 154) - 8 & 255 for lI11llI1lI11 in [208, 211, 204, 204, 215, 214]]).decode('utf-8')
        if III1lI1l1 is None:
            return None
        IlI11I1Il = await send_getlogin(IIIll11l1l1II or IIIl1I11Ill, III1lI1l1.url, III1lI1l1.token, I1I111l1IlIll)
        if IlI11I1Il is None:
            return None
        lI11lII1I1, l111Il11IllII1 = IlI11I1Il
        lI1II1l1lI1I11 = str(III1lI1l1.account_id)
        llIl11Il1l11l = int(get_proto_field(l111Il11IllII1, (34592 ^ 15358) + -48344, (8584 ^ 76187) + -67602) or (79991 ^ 7431) + -75119)
        Il1IIl11lI1 = int(get_proto_field(l111Il11IllII1, (4531 ^ 37359) + -32853, (73097 ^ 13193) + -77312) or (18100 ^ 16170) + -31134)
        I1I1II1llI1 = int(get_proto_field(l111Il11IllII1, (55784 ^ 63191) + -12087, (47082 ^ 31005) + -52983) or (23639 ^ 40669) + -49802)
        lI11ll111 = lI11lII1I1.nickname or get_proto_field(l111Il11IllII1, (59618 ^ 39456) + -29374, f'Player_{lI1II1l1lI1I11}')
        I1ll111ll1I = III1lI1l1.region or get_proto_field(l111Il11IllII1, (79493 ^ 1801) + -78217, bytes([(III1111I1lIll ^ 210) - 34 & 255 for III1111I1lIll in [185, 180]]).decode('utf-8'))
        bot_state.register_account(uid=lI1II1l1lI1I11, nickname=lI11ll111, region=I1ll111ll1I, level=llIl11Il1l11l, exp=Il1IIl11lI1, likes=I1I1II1llI1, token=III1lI1l1.token)
        I1l11II1lll1l1 = {bytes([(IlIIl11lll1 ^ 118) - 31 & 255 for IlIIl11lll1 in [246, 244, 244, 248, 226, 251, 229, 8, 254, 245]]).decode('utf-8'): III1lI1l1.account_id, bytes([(I11lll1Il11Il ^ 224) - 23 & 255 for I11lll1Il11Il in [101, 96, 154, 98, 101, 152, 100, 156]]).decode('utf-8'): lI11ll111, bytes([(l1I1lI11Il ^ 37) - 9 & 255 for l1I1lI11Il in [94, 75, 85, 87, 93, 82]]).decode('utf-8'): I1ll111ll1I, bytes([(llIIIlI1llIll ^ 64) - 36 & 255 for llIIIlI1llIll in [208, 201, 218, 201, 208]]).decode('utf-8'): llIl11Il1l11l, bytes([(IIllI1l1I1 ^ 181) - 8 & 255 for IIllI1l1I1 in [216, 53, 205]]).decode('utf-8'): Il1IIl11lI1, bytes([(l11lIlllll1 ^ 66) - 10 & 255 for l11lIlllll1 in [52, 49, 55, 45, 63]]).decode('utf-8'): I1I1II1llI1, bytes([(l1II1Illl11Il ^ 234) - 27 & 255 for l1II1Illl11Il in [96, 97, 106, 99, 144, 110, 149]]).decode('utf-8'): IlIIll1llI, bytes([(Il1II11l111 ^ 161) - 5 & 255 for Il1II11l111 in [199, 201, 201, 203, 217, 217, 197, 216, 213, 209, 203, 210]]).decode('utf-8'): access_token, bytes([(IllIlI11I1l ^ 159) - 35 & 255 for IllIlI11I1l in [12, 16, 27, 8, 22, 13, 10, 15]]).decode('utf-8'): str(lIl1I1II1l1II1), bytes([(I1lI11l1l1llll ^ 186) - 27 & 255 for I1lI11l1l1llll in [53, 48, 60, 58, 51]]).decode('utf-8'): III1lI1l1.token, bytes([(I1II1lII1 ^ 174) - 9 & 255 for I1II1lII1 in [210, 192, 213, 209, 192, 213, 198, 211, 220, 216, 192]]).decode('utf-8'): III1lI1l1.server_time, bytes([(lIll11IIl11I ^ 32) - 31 & 255 for lIll11IIl11I in [160, 164, 178, 94, 160, 170]]).decode('utf-8'): III1lI1l1.aes_ak, bytes([(I11III11l1 ^ 187) - 33 & 255 for I11III11l1 in [49, 44, 59, 49]]).decode('utf-8'): III1lI1l1.iv_i, bytes([(I1111lIl1lIIII ^ 211) - 8 & 255 for I1111lIl1lIIII in [189, 174, 165, 184, 175, 162, 164, 165, 186, 167, 180, 186, 191, 191, 169, 168]]).decode('utf-8'): lI11lII1I1.functional_addrs or get_proto_field(l111Il11IllII1, (70878 ^ 13718) + -74042), bytes([(l1II1II111l111 ^ 91) - 14 & 255 for l1II1II111l111 in [44, 39, 47, 38, 219, 32, 52, 217, 44, 38, 39, 52, 33, 54, 52, 41, 41, 219, 218]]).decode('utf-8'): lI11lII1I1.informational_addrs or get_proto_field(l111Il11IllII1, (57007 ^ 72370) + -115709), bytes([(II1lIlIIII ^ 62) - 8 & 255 for II1lIlIIII in [68, 83, 74, 83, 87, 69, 83, 89, 64, 83, 68, 69, 79, 73, 72]]).decode('utf-8'): I1I111l1IlIll, bytes([(I1ll11I1l1 ^ 76) - 40 & 255 for I1ll11I1l1 in [199, 216, 221, 193, 218, 208, 203, 210, 193, 214, 215, 221, 219, 218]]).decode('utf-8'): ll1lll11lI1l, bytes([(I1lIlllIIII1I1 ^ 136) - 37 & 255 for I1lIlllIIII1I1 in [16, 2, 31, 19, 2, 31, 12, 18, 31, 25]]).decode('utf-8'): III1lI1l1.url, bytes([(I1III1II11ll11 ^ 219) - 16 & 255 for I1III1II11ll11 in [167, 164, 172, 162, 165, 180, 91, 170, 82, 167, 164, 170, 175, 180, 175, 170, 95, 170]]).decode('utf-8'): IIIl1I11Ill, bytes([(l1Ill11ll ^ 62) - 4 & 255 for l1Ill11ll in [91, 71, 70, 82, 93, 70, 67, 74, 87]]).decode('utf-8'): bytes([(llIlllI1lIl1l ^ 185) - 27 & 255 for llIlllI1lIl1l in [54, 51, 63, 57, 48]]).decode('utf-8'), bytes([(ll1III111lI1I ^ 173) - 16 & 255 for ll1III111lI1I in [220, 40, 41, 213, 194, 41, 210, 214, 216, 211]]).decode('utf-8'): access_token}
        _register_credentials(I1l11II1lll1l1)
        cache_set(IIll1Il1llIl1, I1l11II1lll1l1)
        return I1l11II1lll1l1
    except Exception as e:
        print_error(f'process_account_token: {e}')
        return None

async def run_account_worker(ad, label, group_id=None, clan_id=None):
    if 31 * 31 + 77 < 0:
        I1llllllII1 = b'\xffr\xf0\x8d\xfa\xe3\x8a=\xcc\xb8I\xaaJ\xec'
    acc_id = str(ad['account_id'])
    info_task = None
    exp_task = None
    ping_task = None
    cap_task = None
    if not ad.get(bytes([(llIIlIIl1II ^ 165) - 31 & 255 for llIIlIIl1II in [54, 43, 47, 33, 40]]).decode('utf-8')):
        print_warning(f'[CACHE] {label} missing JWT token -> re-login')
        cache_invalidate(str(ad.get(bytes([(Ill11IllIll1I1 ^ 239) - 33 & 255 for Ill11IllIll1I1 in [109, 121, 122, 102, 111, 121, 101, 106]]).decode('utf-8')) or label))
        return
    try:
        reg = ad.get(bytes([(l1Il11llI ^ 67) - 25 & 255 for l1Il11llI in [200, 61, 195, 193, 203, 196]]).decode('utf-8'), bytes([(l11111ll111lI ^ 173) - 10 & 255 for l11111ll111lI in [254, 227]]).decode('utf-8'))
        ad['server_url'] = _normalize_server_url(ad.get(bytes([(l1ll111II1Ill ^ 100) - 38 & 255 for l1ll111II1Ill in [253, 239, 252, 248, 239, 252, 225, 255, 252, 246]]).decode('utf-8')), reg)
        _target_clan = str(clan_id or CLAN_ID or '').strip()
        if (AUTO_JOIN_CLAN or bool(clan_id)) and _target_clan:
            _auid = str(ad.get(bytes([(IIl11lI1111 ^ 174) - 29 & 255 for IIl11lI1111 in [208, 60, 63, 43, 210, 60, 40, 47]]).decode('utf-8')) or acc_id)
            with _clan_file_lock:
                _done = set()
                if os.path.exists(CLAN_STATE_FILE):
                    try:
                        with open(CLAN_STATE_FILE, bytes([(IIIl1llllIIl ^ 231) - 5 & 255 for IIIl1llllIIl in [144]]).decode('utf-8'), encoding=bytes([(IlIl11III1 ^ 149) - 36 & 255 for IlIl11III1 in [12, 13, 31, 196, 201]]).decode('utf-8')) as _cf:
                            _done = set(json.load(_cf))
                    except Exception:
                        _done = set()
            if _auid in _done:
                print_info(f'[CLAN] {_auid} already in clan (saved) - skip')
            else:
                _okj = False
                for _ct in range((36850 ^ 80335) + -112187):
                    try:
                        await asyncio.sleep(0.3 if _ct == (91382 ^ 2984) + -94046 else 8.0)
                        _okj, _errj = await join_clan(ad['token'], _target_clan, region_hint=reg, server_url=ad.get(bytes([(lII1111I1 ^ 176) - 5 & 255 for lII1111I1 in [200, 218, 199, 203, 218, 199, 212, 202, 199, 193]]).decode('utf-8')), release_version=ad.get(bytes([(lI11lI1l1lI111 ^ 95) - 26 & 255 for lI11lI1l1lI111 in [211, 32, 217, 32, 36, 210, 32, 38, 207, 32, 211, 210, 220, 214, 215]]).decode('utf-8')))
                        if _okj:
                            break
                        if bytes([(IlIIIIlIl ^ 234) - 41 & 255 for IlIIIIlIl in [128, 159, 145, 132, 128, 135, 104, 98, 152, 157]]).decode('utf-8') in str(_errj).upper():
                            print_info(f'[CLAN] {_auid} already in a clan - done')
                            _okj = True
                            break
                        if bytes([(lll11llI111I ^ 88) - 21 & 255 for lll11llI111I in [61, 63, 60, 49, 60, 0, 60, 57, 44, 59, 60, 49, 44, 14, 51, 14, 6, 57, 14, 15, 57, 2]]).decode('utf-8') in str(_errj).upper() or bytes([(ll111lI1Ill ^ 212) - 6 & 255 for ll111lI1Ill in [157, 134, 147, 128, 177, 155, 141, 177, 152, 143, 134, 134]]).decode('utf-8') in str(_errj).upper():
                            break
                    except Exception as _ce:
                        print_warning(f'[CLAN] {_ce}')
                if _okj:
                    with _clan_file_lock:
                        _done2 = set()
                        if os.path.exists(CLAN_STATE_FILE):
                            try:
                                with open(CLAN_STATE_FILE, bytes([(l1lI1II111I1l1 ^ 61) - 23 & 255 for l1lI1II111I1l1 in [180]]).decode('utf-8'), encoding=bytes([(II1l11IlI1lII ^ 31) - 27 & 255 for II1l11IlI1lII in [143, 144, 158, 87, 76]]).decode('utf-8')) as _cf:
                                    _done2 = set(json.load(_cf))
                            except Exception:
                                _done2 = set()
                        _done2.add(_auid)
                        try:
                            with open(CLAN_STATE_FILE, bytes([(lI1I1l1I11 ^ 48) - 40 & 255 for lI1I1l1I11 in [175]]).decode('utf-8'), encoding=bytes([(llIll1IlI ^ 217) - 31 & 255 for llIll1IlI in [77, 74, 92, 149, 142]]).decode('utf-8')) as _cf:
                                json.dump(sorted(_done2), _cf)
                        except Exception:
                            pass
        tcp_online = await build_tcp_startup_packet(ad['account_id'], ad['token'], ad['server_time'], ad['aes_ak'], ad['iv_i'], region=reg, typ=bytes([(III11lllI ^ 159) - 8 & 255 for III11lllI in [200, 233, 203, 238, 233, 242]]).decode('utf-8'))
        tcp_chat = await build_tcp_startup_packet(ad['account_id'], ad['token'], ad['server_time'], ad['aes_ak'], ad['iv_i'], region=reg, typ=bytes([(lIlIII1I11Il1l ^ 90) - 16 & 255 for lIlIII1I11Il1l in [9, 34, 43, 62]]).decode('utf-8'))
        if USER_GAME_UID:

            async def _cap_friend_loop():
                if 55 * 55 + 11 < 0:
                    I1lI1llI1 = b'\x96\xfc\x97\xe29\xa4/\x9b1\x16g\xbf\xc5U@\x0f'
                while True:
                    await asyncio.sleep((51948 ^ 47669) + -28869)
                    try:
                        lIlIl1l11l1llI = f"{ad['server_url'].rstrip(bytes([(Il1I1llIIll ^ 36) - 28 & 255 for Il1I1llIIll in [111]]).decode('utf-8'))}/ConfirmFriendRequest"
                        IIllIlIIllIl = bytes.fromhex(encrypt_api(create_proto({bytes([(l1Ill1I1lI ^ 136) - 36 & 255 for l1Ill1I1lI in [221]]).decode('utf-8'): int(USER_GAME_UID), bytes([(I1I1I1II11 ^ 24) - 11 & 255 for I1I1I1II11 in [37]]).decode('utf-8'): int(acc_id)}).hex()))
                        l1I1lIllII = {bytes([(llllIIIl1 ^ 239) - 28 & 255 for llllIIIl1 in [146, 126, 127, 107, 100, 97, 106, 121, 146, 127, 106, 100, 101]]).decode('utf-8'): f"Bearer {ad['token']}", bytes([(lII1l11111lll ^ 203) - 35 & 255 for lII1l11111lll in [64, 89, 93, 92]]).decode('utf-8'): ad['server_url'].replace(bytes([(Il1llI1llIlI ^ 133) - 35 & 255 for Il1llI1llIlI in [14, 18, 18, 22, 19, 216, 215, 215]]).decode('utf-8'), '').split(bytes([(lll1l11lIl ^ 207) - 35 & 255 for lll1l11lIl in [157]]).decode('utf-8'))[0], bytes([(llI111IIlI ^ 137) - 5 & 255 for llI111IIlI in [244, 187, 229, 239]]).decode('utf-8'): bytes([(ll111llI11I ^ 71) - 13 & 255 for ll111llI11I in [196, 121, 106, 121]]).decode('utf-8'), bytes([(l1I1111l111I1 ^ 177) - 22 & 255 for l1I1111l111I1 in [200, 52, 53, 59, 202, 53, 59, 242, 59, 62, 55, 202]]).decode('utf-8'): bytes([(I1IllIlI11lI ^ 177) - 37 & 255 for I1IllIlI11lI in [55, 36, 36, 32, 63, 57, 55, 40, 63, 37, 34, 229, 44, 227, 45, 45, 45, 227, 58, 37, 38, 35, 227, 43, 38, 32, 59, 34, 57, 37, 56, 59, 56]]).decode('utf-8'), bytes([(lIlIIIIl11IlI1 ^ 186) - 23 & 255 for lIlIIIIl11IlI1 in [194, 192, 192, 198, 61, 49, 254, 198, 63, 192, 60, 193, 58, 63, 196]]).decode('utf-8'): bytes([(IIl1I1lllI11Il ^ 53) - 6 & 255 for IIl1I1lllI11Il in [95, 94, 89, 71, 82, 79, 94, 7, 19, 88, 181, 90, 67]]).decode('utf-8'), bytes([(IIl111lIlII1I ^ 24) - 4 & 255 for IIl111lIlII1I in [110, 113, 104, 113, 125, 111, 113, 98, 113, 110, 111, 117, 107, 106]]).decode('utf-8'): str(ad.get(bytes([(llllI11Il1I ^ 136) - 7 & 255 for llllI11Il1I in [241, 228, 251, 228, 224, 242, 228, 238, 245, 228, 241, 242, 248, 254, 253]]).decode('utf-8'), bytes([(lIl11lI11ll ^ 98) - 12 & 255 for lIl11lI11ll in [57, 44, 35, 32]]).decode('utf-8'))), bytes([(I11l1l1I11 ^ 59) - 21 & 255 for I11l1l1I11 in [177, 179, 65, 188, 121, 77, 71, 65, 184, 178]]).decode('utf-8'): bytes([(lllll1llIl1l ^ 128) - 5 & 255 for lllll1llIl1l in [218, 243, 238, 249, 254, 213, 241, 230, 254, 234, 247, 180, 183, 181, 182, 189, 179, 185, 179, 182, 183, 235, 182, 165, 173, 218, 243, 238, 249, 254, 220, 234, 231, 215, 234, 246, 250, 234, 248, 249, 180, 182, 179, 181, 177, 165, 241, 238, 231, 232, 250, 247, 241, 180, 189, 179, 186, 179, 181, 178, 201, 202, 219, 174]]).decode('utf-8'), bytes([(lIllIIIIll111 ^ 25) - 35 & 255 for lIllIIIIll111 in [157, 159, 159, 145, 138, 142]]).decode('utf-8'): bytes([(lIl111llII ^ 121) - 39 & 255 for lIl111llII in [40, 47, 40]]).decode('utf-8'), bytes([(IllllI1l1I1l ^ 191) - 16 & 255 for IllllI1l1I1l in [55, 130, 58, 193, 198, 59, 54, 130, 57, 202, 61, 60, 198, 192, 193]]).decode('utf-8'): bytes([(II1I1l1IIll ^ 236) - 4 & 255 for II1I1l1IIll in [218, 216, 217, 208, 222, 212, 222, 217, 218, 134, 217]]).decode('utf-8')}
                        await client.post(lIlIl1l11l1llI, headers=l1I1lIllII, content=IIllIlIIllIl, timeout=8.0)
                    except Exception:
                        pass
            cap_task = asyncio.create_task(_cap_friend_loop())
        info_task = None
        if ad.get(bytes([(I1l1Il1l11l ^ 121) - 22 & 255 for I1l1Il1l11l in [6, 253, 5, 252, 241, 250, 14, 243, 6, 252, 253, 14, 251, 12, 14, 3, 3, 241, 240]]).decode('utf-8')) and ad['informational_addrs'] != ad.get(bytes([(IlI1llIlll ^ 134) - 38 & 255 for IlI1llIlll in [10, 29, 18, 15, 28, 9, 19, 18, 1, 20, 3, 1, 12, 12, 30, 31]]).decode('utf-8')):
            try:
                info_task = asyncio.create_task(informational(ad['informational_addrs'], tcp_chat, ad['aes_ak'], ad['iv_i'], region=reg))
            except Exception:
                info_task = None
        if ENABLE_HTTP_PING:
            _phost = str(ad.get(bytes([(IlII1llIlI111 ^ 48) - 3 & 255 for IlII1llIlI111 in [95, 66, 90, 92, 65, 82, 91, 66, 70, 71]]).decode('utf-8')) or PING_URL).rstrip(bytes([(IIIllI11111 ^ 185) - 21 & 255 for IIIllI11111 in [253]]).decode('utf-8'))
            _purl = _phost if _phost.endswith(bytes([(l1Il1111Ill1l ^ 124) - 40 & 255 for l1Il1111Ill1l in [43, 4, 237, 234, 243]]).decode('utf-8')) else _phost + bytes([(ll1lI11IIll1lI ^ 203) - 8 & 255 for ll1lI11IIll1lI in [252, 147, 186, 189, 164]]).decode('utf-8')
            ping_task = asyncio.create_task(ping_worker(acc_id, ad['token'], ad.get(bytes([(I1l1IIIl11ll ^ 160) - 18 & 255 for I1l1IIIl11ll in [36, 215, 222, 215, 211, 37, 215, 209, 40, 215, 36, 37, 219, 33, 32]]).decode('utf-8'), bytes([(I1Il1l1IIll11l ^ 25) - 40 & 255 for I1Il1l1IIll11l in [110, 115, 68, 71]]).decode('utf-8')), region=reg, ping_url=_purl))
            if DEBUG_TEAM_PACKETS:
                print_success(f'[PING] Started {acc_id}')

        async def exp_refresher():
            try:
                ll11lIIIl1 = bot_state.account_credentials.get(acc_id)
                if ll11lIIIl1:
                    await refresh_account_profile(ll11lIIIl1)
            except Exception:
                pass
            while True:
                await asyncio.sleep(EXP_REFRESH_INTERVAL + random.uniform(-3.0, 3.0))
                try:
                    ll11lIIIl1 = bot_state.account_credentials.get(acc_id)
                    if ll11lIIIl1:
                        await refresh_account_profile(ll11lIIIl1)
                except Exception:
                    pass
        exp_task = asyncio.create_task(exp_refresher())
        await functional_battle_royale(ad['functional_addrs'], tcp_online, ad.get(bytes([(llllI11II1II ^ 36) - 6 & 255 for llllI11II1II in [92, 79, 73, 75, 81, 80]]).decode('utf-8'), bytes([(I111I1IIll1I1 ^ 102) - 20 & 255 for I111I1IIll1I1 in [48, 62]]).decode('utf-8')), ad.get(bytes([(lIlll11II1lIl1 ^ 177) - 39 & 255 for lIlll11II1lIl1 in [59, 34, 33, 61, 36, 42, 55, 44, 61, 40, 43, 33, 39, 36]]).decode('utf-8'), bytes([(II1IIIlIIll1l1 ^ 63) - 25 & 255 for II1IIIlIIll1l1 in [117, 120, 117, 115, 113, 120, 115]]).decode('utf-8')), ad['aes_ak'], ad['iv_i'], account_id=acc_id, account_data=ad, account_level=int(ad.get(bytes([(lIlI1I1Il1llI ^ 169) - 30 & 255 for lIlI1I1Il1llI in [35, 42, 61, 42, 35]]).decode('utf-8'), (28250 ^ 52191) + -42371) or (12380 ^ 48732) + -36350), group_id=group_id)
    except asyncio.CancelledError:
        raise
    except Exception as e:
        print_error(f'run_account_worker {label}: {e}')
    finally:
        _bg_tasks = [t for t in (info_task, exp_task, ping_task, cap_task) if t]
        for t in _bg_tasks:
            if not t.done():
                t.cancel()
        if _bg_tasks:
            await asyncio.gather(*_bg_tasks, return_exceptions=True)

async def account_loop_guest(uid, password, region_override=None, clan_override=None, group_id=None):
    if 73 * 73 + 81 < 0:
        I1lllIIl1I = b'\xa4\xda\x8c4\xa0{x\xc1\x19;\xa8\xbd>Qn'
    while True:
        try:
            print_info(f'[LOGIN] Guest {uid}...')
            try:
                bot_state.update_status(str(uid), bytes([(lll1llI11 ^ 35) - 34 & 255 for lll1llI11 in [70, 82, 83, 83, 68, 70, 85, 72, 83, 74]]).decode('utf-8'), None)
            except Exception:
                pass
            Il1l1IIl11I1l = await process_account_uid_pass(uid, password, region_hint=region_override)
            if Il1l1IIl11I1l == bytes([(lIIIIIllIIl ^ 105) - 8 & 255 for lIIIIIllIIl in [35, 32, 63, 63, 36, 37]]).decode('utf-8'):
                print_error(f'[BANNED] Account {uid} permanently banned — stopping worker')
                try:
                    bot_state.update_status(str(uid), bytes([(IIIl1ll11I1 ^ 20) - 4 & 255 for IIIl1ll11I1 in [93, 66, 66, 71, 66]]).decode('utf-8'))
                except Exception:
                    pass
                break
            if not Il1l1IIl11I1l:
                print_error(f'Login failed {uid}, retry 2s')
                try:
                    bot_state.update_status(str(uid), bytes([(ll1I1II11lI ^ 172) - 19 & 255 for ll1I1II11lI in [244, 201, 201, 206, 201]]).decode('utf-8'))
                except Exception:
                    pass
                await asyncio.sleep((84964 ^ 54938) + -105852)
                continue
            if region_override:
                Il1l1IIl11I1l['region'] = region_override
            if Il1l1IIl11I1l.get(bytes([(Il11l1lIIIll1 ^ 29) - 35 & 255 for Il11l1lIIIll1 in [153, 155, 155, 143, 133, 140, 138, 159, 145, 154]]).decode('utf-8')):
                bot_state.register_account(uid=str(Il1l1IIl11I1l['account_id']), nickname=Il1l1IIl11I1l.get(bytes([(Ill1l111llIIl1 ^ 199) - 39 & 255 for Ill1l111llIIl1 in [82, 87, 77, 85, 82, 79, 83, 75]]).decode('utf-8'), f"Player_{Il1l1IIl11I1l['account_id']}"), region=Il1l1IIl11I1l.get(bytes([(lIIIIIIIIl1III ^ 162) - 36 & 255 for lIIIIIIIIl1III in [52, 43, 41, 47, 49, 48]]).decode('utf-8'), bytes([(ll1llIIlIl11l ^ 213) - 8 & 255 for ll1llIIlIl11l in [159, 153]]).decode('utf-8')), level=Il1l1IIl11I1l.get(bytes([(IIl1I1IlI ^ 217) - 7 & 255 for IIl1I1IlI in [170, 181, 164, 181, 170]]).decode('utf-8'), (28519 ^ 14534) + -22432), exp=Il1l1IIl11I1l.get(bytes([(IIl1ll1IlIIl1 ^ 136) - 39 & 255 for IIl1ll1IlIIl1 in [4, 23, 31]]).decode('utf-8'), (17161 ^ 10274) + -27435), likes=Il1l1IIl11I1l.get(bytes([(lllI1lIII ^ 89) - 26 & 255 for lllI1lIII in [223, 218, 220, 38, 212]]).decode('utf-8'), (64096 ^ 86466) + -109474), token=Il1l1IIl11I1l.get(bytes([(l11I1lIl11lII ^ 115) - 23 & 255 for l11I1lIl11lII in [248, 245, 241, 15, 246]]).decode('utf-8')), auth_uid=str(uid))
            await run_account_worker(Il1l1IIl11I1l, uid, group_id=group_id, clan_id=clan_override)
            print_warning(f'Session end {uid}, reconnect 0.15s')
            await asyncio.sleep(0.15)
        except asyncio.CancelledError:
            print_warning(f'Worker {uid} stopped')
            cancel_matches_for_uid(uid, force=False)
            try:
                bot_state.update_status(str(uid), bytes([(l1I11lIIl1lII ^ 200) - 14 & 255 for l1I11lIIl1lII in [149, 156, 156, 146, 159, 148, 155]]).decode('utf-8'), (71386 ^ 97187) + -28025)
            except Exception:
                pass
            break
        except Exception as e:
            print_error(f'Error {uid}: {e}, retry 1.5s')
            await asyncio.sleep(1.5)

async def account_loop_token(token):
    II11lII1l1 = token[:10]
    while True:
        try:
            l1II1llllI = await process_account_token(token)
            if not l1II1llllI:
                print_error(bytes([(l1lIllI1lll1 ^ 83) - 5 & 255 for l1lIllI1lll1 in [2, 39, 63, 61, 32, 118, 42, 39, 35, 57, 32, 118, 56, 53, 61, 34, 98, 118, 36, 57, 42, 36, 45, 118, 100, 43]]).decode('utf-8'))
                await asyncio.sleep((64701 ^ 23895) + -41448)
                continue
            l1lI1ll1III = str(l1II1llllI['account_id'])
            await run_account_worker(l1II1llllI, l1lI1ll1III)
            await asyncio.sleep(0.15)
        except asyncio.CancelledError:
            print_warning(f'Token {II11lII1l1} stopped')
            break
        except Exception as e:
            print_error(f'Token error: {e}, retry 1.5s')
            await asyncio.sleep(1.5)

def load_accounts():
    llIIlIIl11Il1 = []
    if os.path.exists(ACCOUNTS_FILE):
        try:
            with open(ACCOUNTS_FILE, bytes([(I11llIIII1111l ^ 27) - 3 & 255 for I11llIIII1111l in [110]]).decode('utf-8'), encoding=bytes([(Il111II1III1I ^ 225) - 20 & 255 for Il111II1III1I in [104, 105, 155, 160, 173]]).decode('utf-8')) as lIIllI111lIIIl:
                Ill1IlIllI = json.load(lIIllI111lIIIl)
                if isinstance(Ill1IlIllI, list):
                    llIIlIIl11Il1 = Ill1IlIllI
        except Exception as e:
            print_error(f'load: {e}')
    if not llIIlIIl11Il1 and FALLBACK_UID and FALLBACK_PASSWORD:
        llIIlIIl11Il1.append({bytes([(I1I1I1Ill11 ^ 190) - 26 & 255 for I1I1I1Ill11 in [49, 61, 192]]).decode('utf-8'): FALLBACK_UID, bytes([(I1llIIlIl ^ 230) - 23 & 255 for I1llIIlIl in [97, 158, 108, 108, 104, 96, 111, 157]]).decode('utf-8'): FALLBACK_PASSWORD})
    return llIIlIIl11Il1

async def main():
    if 18 * 18 + 56 < 0:
        I1l1l1ll1lI11 = b' 6jW\xeeDX\x9eD0\xce\xa3\x99'
    global TEAM_BOTS, USER_GAME_UID, CLAN_ID, AUTO_JOIN_CLAN, GEN_NAME_PREFIX
    print_colored("DZ BR RANK GLORY BOT")
    loop = asyncio.get_running_loop()

    async def _ask(prompt: str) -> str:
        if 27 * 27 + 15 < 0:
            IIlIll111I1ll = b'\xee\xab~\x8b\xa2\x14\xfb<='
        return (await loop.run_in_executor(None, input, prompt)).strip()
    print_info(bytes([(II11l1Il1lI ^ 228) - 4 & 255 for II11l1Il1lI in [209, 201, 192, 181, 141, 146, 141, 192, 147, 129, 129, 156, 136, 192, 139, 136, 141, 148, 151, 192, 192, 192, 200, 211, 192, 130, 151, 156, 147, 192, 203, 192, 156, 157, 149, 192, 213, 192, 142, 146, 137, 141, 150, 140, 192, 146, 141, 145, 157, 141, 147, 156, 192, 203, 192, 137, 150, 158, 137, 156, 141, 201]]).decode('utf-8'))
    print_info(bytes([(I1lIl1lIIIll1I ^ 212) - 37 & 255 for I1lIl1lIIIll1I in [131, 154, 145, 167, 64, 67, 70, 82, 69, 145, 145, 145, 145, 145, 145, 145, 145, 145, 145, 145, 145, 145, 153, 141, 145, 83, 64, 77, 76, 145, 82, 82, 65, 82, 76, 145, 70, 94, 90, 71, 145, 68, 89, 94, 69, 94, 71, 88, 94, 154]]).decode('utf-8'))
    _mode = (await _ask(bytes([(l1ll1Il11I1II ^ 74) - 9 & 255 for l1ll1Il11I1II in [18, 51, 55, 56, 50, 61, 99, 38, 59, 52, 61, 50, 99, 123, 112, 114, 113, 120, 9, 99]]).decode('utf-8'))).lower()
    if _mode.startswith(bytes([(lI1l11l111111 ^ 216) - 28 & 255 for lI1l11l111111 in [149]]).decode('utf-8')) or bytes([(llII1Il1I1II1 ^ 101) - 15 & 255 for llII1Il1I1II1 in [25, 17, 228, 17]]).decode('utf-8') in _mode or bytes([(ll1I1lIl1ll ^ 194) - 16 & 255 for ll1I1lIl1ll in [191, 183]]).decode('utf-8') == _mode:
        TEAM_BOTS = (51805 ^ 5646) + -56400
        USER_GAME_UID = await _ask(bytes([(ll1l1IIl1lll1 ^ 101) - 5 & 255 for ll1l1IIl1lll1 in [35, 16, 22, 3, 64, 9, 3, 23, 15, 64, 63, 43, 44, 64, 12, 17, 90, 64]]).decode('utf-8'))
        if not USER_GAME_UID.isdigit():
            print_warning(bytes([(Il11I11I1II ^ 35) - 35 & 255 for Il11I11I1II in [91, 79, 68, 96, 181, 167, 168, 175, 96, 178, 167, 168, 175, 96, 115, 96, 178, 177, 182, 179, 167, 172, 96, 179, 177, 164, 171, 96, 104, 116, 96, 166, 177, 180, 181, 111]]).decode('utf-8'))
            TEAM_BOTS, USER_GAME_UID = ((91513 ^ 15175) + -89658, '')
        else:
            print_success(f'[MODE] 3 bots + captain {USER_GAME_UID}')
            print_info(bytes([(lIlII1lIIlI1 ^ 179) - 37 & 255 for lIlII1lIIlI1 in [51, 61, 49, 246, 235, 246, 52, 39, 42, 43, 246, 35, 39, 246, 56, 36, 61, 57, 32, 58, 246, 36, 57, 37, 41, 57, 43, 42, 246, 52, 62, 57, 60, 39, 246, 225, 246, 47, 39, 246, 53, 41, 42, 39, 225, 53, 59, 59, 57, 38, 42, 246, 35, 53, 36, 57, 32, 63, 57]]).decode('utf-8'))
    else:
        TEAM_BOTS = (59293 ^ 38491) + -29122
        print_success(bytes([(I1l1I1ll11l1l ^ 121) - 15 & 255 for I1l1I1ll11l1l in [19, 37, 39, 42, 45, 21, 86, 4, 7, 248, 5, 9, 2, 86, 69, 86, 58, 86, 8, 7, 250, 251]]).decode('utf-8'))
    _clan = await _ask(bytes([(IIIIlIlIlII ^ 129) - 22 & 255 for IIIIlIlIlII in [216, 3, 246, 5, 183, 234, 222, 219, 183, 191, 0, 255, 246, 3, 254, 183, 210, 183, 8, 0, 254, 7, 190, 209, 183]]).decode('utf-8'))
    if _clan.isdigit():
        CLAN_ID, AUTO_JOIN_CLAN = (_clan, True)
        print_success(f'[CLAN] clan {_clan} set - sab bots join karenge')
    print_info(f'Match interval: {START_MATCH_INTERVAL}s | Offline: {NEW_MATCH_DELAY}s')
    print_info(bytes([(II1lIIllI1I ^ 217) - 13 & 255 for II1lIIllI1I in [131, 165, 168, 171, 158, 244, 150, 151, 184, 184, 128, 139, 244, 134, 133, 191, 151, 128, 139, 244, 133, 130, 128, 191]]).decode('utf-8'))
    print_info(f'GLORY counter resumed: {GLORY_COUNT}')
    _accs = load_accounts()
    if len(_accs) < TEAM_BOTS:
        _need = TEAM_BOTS - len(_accs)
        _pfx = await _ask("Bot naam prefix (khali = DZ_): ")
        if _pfx:
            GEN_NAME_PREFIX = _pfx if _pfx.endswith(bytes([(lII1Il1lIIIl ^ 179) - 31 & 255 for lII1Il1lIIIl in [205]]).decode('utf-8')) else _pfx + bytes([(l11Il1lll ^ 202) - 13 & 255 for l11Il1lll in [166]]).decode('utf-8')
        print_info(f'[GEN] accounts {len(_accs)}/{TEAM_BOTS} - {_need} naye {GEN_NAME_PREFIX}xxxx accounts ban rahe...')
        try:
            _gen = await auto_generate_accounts(_need)
            print_success(f'[GEN] {_gen}/{_need} accounts save hue')
        except Exception as _ge:
            print_warning(f'[GEN] fail: {_ge}')
    _accs = load_accounts()[:TEAM_BOTS]

    async def on_account_added(data):
        if bytes([(l11l1ll1lIlI1I ^ 170) - 3 & 255 for l11l1ll1lIlI1I in [221, 216, 196, 194, 219]]).decode('utf-8') in data and data['token']:
            I1I1lll1II = str(data['token']).strip()
            I1lI1IlI1IIIIl = asyncio.create_task(account_loop_token(I1I1lll1II))
            bot_state.account_workers[I1I1lll1II[:10]] = I1lI1IlI1IIIIl
        elif bytes([(lIll11I1lII ^ 91) - 16 & 255 for lIll11I1lII in [222, 34, 47]]).decode('utf-8') in data and bytes([(IIIl1llII ^ 51) - 31 & 255 for IIIl1llII in [188, 179, 161, 161, 165, 189, 162, 176]]).decode('utf-8') in data:
            I1Il11I1I = str(data['uid']).strip()
            l11lII11l1l11 = str(data['password']).strip()
            I1lI1IlI1IIIIl = asyncio.create_task(account_loop_guest(I1Il11I1I, l11lII11l1l11))
            bot_state.account_workers[I1Il11I1I] = I1lI1IlI1IIIIl

    async def on_refresh_account(uid):
        await refresh_account_profile(uid)
    try:
        bot_state.refresh_callbacks['on_account_added'] = on_account_added
        bot_state.refresh_callbacks['on_refresh_account'] = on_refresh_account
    except Exception:
        pass
    if not _accs:
        print_warning(f'No accounts in {ACCOUNTS_FILE}.')
    for acc in _accs:
        if acc.get(bytes([(l1lI1lI1lllIl ^ 154) - 39 & 255 for l1lI1lI1lllIl in [1, 12, 8, 22, 15]]).decode('utf-8')):
            t = asyncio.create_task(account_loop_token(acc['token']))
            bot_state.account_workers[acc['token'][:10]] = t
        elif acc.get(bytes([(l1lll1lI1II ^ 192) - 35 & 255 for l1lll1lI1II in [88, 76, 71]]).decode('utf-8')) and acc.get(bytes([(ll1I11l11IIIl ^ 104) - 38 & 255 for ll1I11l11IIIl in [254, 239, 241, 241, 245, 253, 240, 226]]).decode('utf-8')):
            u = str(acc['uid'])
            t = asyncio.create_task(account_loop_guest(u, acc['password']))
            bot_state.account_workers[u] = t
    try:
        while True:
            await asyncio.sleep((2174 ^ 82401) + -84382)
    except (KeyboardInterrupt, asyncio.CancelledError):
        print_warning(bytes([(l1Il1II11 ^ 193) - 38 & 255 for l1Il1II11 in [184, 79, 90, 91, 91, 78, 85, 76, 135, 75, 84, 92, 85, 149, 149, 149]]).decode('utf-8'))
        for t in list(bot_state.account_workers.values()):
            t.cancel()
        await asyncio.gather(*bot_state.account_workers.values(), return_exceptions=True)
        print_success(bytes([(llII1II1I1 ^ 59) - 9 & 255 for llII1II1I1 in [119, 78, 67, 71, 85, 86, 12]]).decode('utf-8'))
if __name__ == bytes([(ll1lIII1I1I1 ^ 233) - 15 & 255 for ll1lIII1I1I1 in [135, 135, 149, 153, 145, 148, 135, 135]]).decode('utf-8'):
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print_warning(bytes([(ll1l1IIllIIlI ^ 52) - 32 & 255 for ll1l1IIllIIlI in [167, 160, 187, 164, 164, 177, 176]]).decode('utf-8'))