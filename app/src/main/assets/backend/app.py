import asyncio
import base64
import hashlib
import hmac
import itertools
import json
import os
import random
import re
import secrets
import socket
import ssl
import string
import struct
import sys
import time
import traceback
import uuid
import warnings
from datetime import datetime
from typing import Any, Dict, List, Optional, Tuple
if sys.platform == bytes([(IIllII1lllII ^ 130) - 39 & 255 for IIllII1lllII in [28, 18, 23, 216, 219]]).decode('utf-8'):
    try:
        if hasattr(sys.stdout, bytes([(lI1lI1I1lIl11l ^ 32) - 41 & 255 for lI1lI1I1lIl11l in [187, 174, 172, 184, 183, 175, 178, 176, 190, 187, 174]]).decode('utf-8')):
            sys.stdout.reconfigure(encoding=bytes([(I11lIIIl1l ^ 26) - 27 & 255 for I11lIIIl1l in [138, 149, 155, 82, 73]]).decode('utf-8'), errors=bytes([(lll11IlI1111I ^ 31) - 35 & 255 for lll11IlI1111I in [138, 151, 140, 144, 155, 153, 151]]).decode('utf-8'))
            sys.stderr.reconfigure(encoding=bytes([(ll11llIIIl11II ^ 220) - 18 & 255 for ll11llIIIl11II in [91, 90, 164, 227, 150]]).decode('utf-8'), errors=bytes([(l1II1lIIllI ^ 28) - 38 & 255 for l1II1lIIllI in [132, 151, 138, 142, 155, 149, 151]]).decode('utf-8'))
    except Exception:
        pass
else:
    try:
        import resource
        _soft_fd, _hard_fd = resource.getrlimit(resource.RLIMIT_NOFILE)
        _target_fd = min((32747 ^ 38459) + 5679, _hard_fd) if _hard_fd and _hard_fd > (29990 ^ 20719) + -9673 else (5650 ^ 25535) + 35410
        if _soft_fd < _target_fd:
            resource.setrlimit(resource.RLIMIT_NOFILE, (_target_fd, _hard_fd))
    except Exception:
        pass
    try:
        import uvloop
        uvloop.install()
    except Exception:
        pass
warnings.filterwarnings(bytes([(IIl11ll1Il ^ 181) - 20 & 255 for IIl11ll1Il in [200, 206, 55, 54, 51, 204]]).decode('utf-8'))
try:
    import urllib3
    urllib3.disable_warnings()
except Exception:
    pass
import aiohttp
import aiohttp.web
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
import httpx
from protobuf_decoder.protobuf_decoder import Parser
import JXEFF_pb2
import JXETeam_pb2
import thunderFF_pb2
import StartMatch_pb2
import reqClan_pb2
import infoClan_pb2
from message_ids import MESSAGE_ID_TO_NAME
from guest_generator import AccountGenerator, build_login_and_data_payloads
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
WEB_HOST = bytes([(ll1IIIIII1II ^ 60) - 38 & 255 for ll1IIIIII1II in [106, 104, 106, 104, 106, 104, 106]]).decode('utf-8')
WEB_PORT = int(os.environ.get(bytes([(ll11Illl1III ^ 239) - 12 & 255 for ll11Illl1III in [179, 180, 177, 143]]).decode('utf-8'), (81467 ^ 90572) + -4567))
ACCOUNTS_FILE = os.path.join(CURRENT_DIR, bytes([(lllIlI1III1lII ^ 233) - 34 & 255 for lllIlI1III1lII in [106, 108, 108, 120, 126, 121, 127, 124, 185, 101, 124, 120, 121]]).decode('utf-8'))
TOKEN_CACHE_FILE = os.path.join(CURRENT_DIR, bytes([(l1I11I1ll11ll1 ^ 56) - 17 & 255 for l1I11I1ll11ll1 in [189, 184, 68, 78, 71, 72, 76, 74, 76, 65, 78, 7, 67, 188, 184, 71]]).decode('utf-8'))
DEVICES_FILE = os.path.join(CURRENT_DIR, bytes([(lllIllI1IIll ^ 117) - 14 & 255 for lllIllI1IIll in [7, 6, 241, 2, 4, 6, 244, 73, 13, 244, 8, 9]]).decode('utf-8'))
GLORY_FILE = os.path.join(CURRENT_DIR, bytes([(II11l1IIlll1I ^ 20) - 35 & 255 for II11l1IIlll1I in [158, 155, 134, 129, 136, 69, 153, 130, 134, 133]]).decode('utf-8'))
CLAN_HISTORY_FILE = os.path.join(CURRENT_DIR, bytes([(IlIIlI1ll ^ 221) - 10 & 255 for IlIIlI1ll in [176, 171, 182, 165, 180, 175, 174, 160, 163, 164, 161, 94, 229, 169, 160, 164, 165]]).decode('utf-8'))
USERS_FILE = os.path.join(CURRENT_DIR, bytes([(lIl1lIII11 ^ 133) - 31 & 255 for lIl1lIII11 in [17, 23, 1, 20, 23, 200, 12, 23, 11, 8]]).decode('utf-8'))
COUPONS_FILE = os.path.join(CURRENT_DIR, bytes([(I1ll11I1ll1lI ^ 71) - 23 & 255 for I1ll11I1ll1lI in [61, 193, 203, 192, 193, 194, 205, 2, 198, 205, 193, 194]]).decode('utf-8'))
NOTICES_FILE = os.path.join(CURRENT_DIR, bytes([(l1I1I111II ^ 171) - 15 & 255 for l1I1I111II in [214, 213, 40, 211, 217, 223, 41, 150, 210, 41, 213, 214]]).decode('utf-8'))
TEAMS_DIR = os.path.join(CURRENT_DIR, bytes([(IIlll1IlI111l ^ 133) - 28 & 255 for IIlll1IlI111l in [21, 4, 248, 12, 10]]).decode('utf-8'))
TEMPLATES_DIR = os.path.join(CURRENT_DIR, bytes([(llIlllII1I1l ^ 70) - 14 & 255 for llIlllII1I1l in [196, 53, 61, 56, 60, 41, 196, 53, 199]]).decode('utf-8'))
ASSETS_DIR = os.path.join(CURRENT_DIR, bytes([(IlI111IIlllll1 ^ 144) - 27 & 255 for IlI111IIlllll1 in [236, 30, 30, 16, 31, 30]]).decode('utf-8'))
os.makedirs(TEAMS_DIR, exist_ok=True)
os.makedirs(TEMPLATES_DIR, exist_ok=True)
os.makedirs(ASSETS_DIR, exist_ok=True)
TOKEN_CACHE_TTL = (13799 ^ 19714) + -9349
ADMIN_PASSWORD = os.environ.get(bytes([(IIII11IIII1l ^ 40) - 23 & 255 for IIII11IIII1l in [112, 115, 76, 72, 77, 94, 79, 112, 66, 66, 70, 78, 65, 115]]).decode('utf-8'), bytes([(l1I1lI111llII ^ 51) - 11 & 255 for l1I1lI111llII in [102, 80, 99]]).decode('utf-8'))
BR_MODE_ID = (17074 ^ 11384) + -28361
BR_MAP_ID = (10995 ^ 84248) + -91114
TEAM_MODE = True
TEAM_SIZE = (81665 ^ 52935) + -127426
TEAM_BOTS = (6436 ^ 60002) + -62274
START_MATCH_INTERVAL = 0.15
NEW_MATCH_DELAY = (13678 ^ 78738) + -67322
MAX_MATCH_DURATION = (56374 ^ 60865) + -11291
MATCH_IDLE_TIMEOUT = 30.0
TEAM_PEER_WAIT_TIMEOUT = 10.0
TEAM_CREATE_WAIT = 0.2
TEAM_INVITE_CYCLE_WAIT = 0.2
TEAM_INVITE_MAX_TIME = 30.0
TEAM_HEARTBEAT_INTERVAL = 0.8
TEAM_IDLE_ITERS_TEAM = (80123 ^ 48179) + -99408
TEAM_MEMBER_START_DELAY = 0.15
TEAM_FINAL_WAIT = 0.1
TEAM_READY_DELAY = 0.1
AES_KEY = b'4>!?DMF*4U+:T$.4'
AES_IV = b'tru1*eN!tIC.b}j~'
KEYSTREAM = bytes([(90447 ^ 27890) + -69005, (4595 ^ 97786) + -93145, (82091 ^ 56925) + -106182, (11820 ^ 82154) + -93844, (36681 ^ 77194) + -107155, (20418 ^ 83286) + -68195, (10411 ^ 1634) + -11922, (86618 ^ 83222) + -5916, (28572 ^ 41881) + -52181, (99721 ^ 49040) + -80361, (49323 ^ 47568) + -31051, (67035 ^ 99719) + -32812, (52552 ^ 99925) + -84715, (21249 ^ 59551) + -47982, (1810 ^ 56526) + -56235, (98241 ^ 84700) + -13542, (31660 ^ 38528) + -60668, (44841 ^ 61017) + -16704, (54170 ^ 92424) + -113250, (92821 ^ 23659) + -79566, (49641 ^ 53314) + -4475, (83442 ^ 92170) + -11718, (62779 ^ 98726) + -95341, (21864 ^ 10679) + -31918, (15899 ^ 69274) + -77898, (86284 ^ 59218) + -112174, (26090 ^ 91774) + -66404, (2115 ^ 48421) + -46390, (85834 ^ 45408) + -130554, (54923 ^ 94493) + -108390, (92281 ^ 67974) + -25037, (27094 ^ 84467) + -73717])
HEX_KEY = bytes([(I1III1I1I1l ^ 63) - 8 & 255 for I1III1I1I1l in [5, 82, 82, 3, 3, 127, 6, 126, 82, 126, 85, 3, 2, 126, 127, 127, 3, 2, 6, 3, 6, 7, 1, 0, 85, 5, 127, 6, 1, 5, 6, 127, 0, 3, 83, 7, 83, 2, 83, 0, 86, 81, 126, 83, 127, 81, 0, 82, 7, 7, 84, 6, 82, 2, 3, 0, 6, 2, 85, 0, 83, 6, 82, 4]]).decode('utf-8')
API_KEY = HEX_KEY.encode()
REGION_LANG = {bytes([(lI1Il1lll11l ^ 207) - 12 & 255 for lI1Il1lll11l in [150, 158]]).decode('utf-8'): bytes([(lII1l1lI111l ^ 175) - 30 & 255 for lII1l1lI111l in [208, 63]]).decode('utf-8'), bytes([(lIlI1l1I1Il ^ 25) - 6 & 255 for lIlI1l1I1Il in [86, 77, 83]]).decode('utf-8'): bytes([(Il1IIl11IlI1I ^ 105) - 19 & 255 for Il1IIl11IlI1I in [18, 21]]).decode('utf-8'), bytes([(IIIIIl11llIl1I ^ 151) - 19 & 255 for IIIIIl11llIl1I in [203, 192]]).decode('utf-8'): bytes([(Ill1llllI1lIll ^ 42) - 32 & 255 for Ill1llllI1lIll in [163, 174]]).decode('utf-8'), bytes([(lII1II1l11l11 ^ 30) - 9 & 255 for lII1II1l11l11 in [65, 73]]).decode('utf-8'): bytes([(IlllIIllI ^ 48) - 13 & 255 for IlllIIllI in [179, 70]]).decode('utf-8'), bytes([(Il11I1I11ll ^ 132) - 13 & 255 for Il11I1I11ll in [229, 209]]).decode('utf-8'): bytes([(Ill1ll1l11Il ^ 27) - 32 & 255 for Ill1ll1l11Il in [143, 147]]).decode('utf-8'), bytes([(II1Ill1I1I ^ 191) - 24 & 255 for II1Ill1I1I in [229, 227]]).decode('utf-8'): bytes([(Il11l1I1IIl ^ 27) - 22 & 255 for Il11l1I1IIl in [99, 159]]).decode('utf-8'), bytes([(I11I1lllll1l ^ 119) - 7 & 255 for I11I1lllll1l in [32, 37]]).decode('utf-8'): bytes([(I1IlllI1ll11 ^ 83) - 22 & 255 for I1IlllI1ll11 in [216, 219]]).decode('utf-8'), bytes([(llIlII11l1 ^ 205) - 13 & 255 for llIlII11l1 in [172, 169]]).decode('utf-8'): bytes([(II1I1IllI1l ^ 176) - 39 & 255 for II1I1IllI1l in [17, 63]]).decode('utf-8'), bytes([(lllIl11Il1llll ^ 20) - 41 & 255 for lllIl11Il1llll in [111, 106]]).decode('utf-8'): bytes([(ll11IlIll1lIl ^ 198) - 18 & 255 for ll11IlIll1lIl in [66, 65]]).decode('utf-8'), bytes([(llI1II1IIIl ^ 113) - 11 & 255 for llI1II1IIIl in [47, 61, 63]]).decode('utf-8'): bytes([(Il1lI11lll ^ 85) - 34 & 255 for Il1lI11lll in [210, 192]]).decode('utf-8'), bytes([(IllIllll1lIIl1 ^ 58) - 28 & 255 for IllIllll1lIIl1 in [100, 84]]).decode('utf-8'): bytes([(llI1IIIIIl ^ 55) - 37 & 255 for llI1IIIIIl in [162, 174]]).decode('utf-8'), bytes([(lIll1lllI ^ 64) - 25 & 255 for lIll1lllI in [39, 26]]).decode('utf-8'): bytes([(I1ll1IIlII1Il ^ 185) - 6 & 255 for I1ll1IIlII1Il in [210, 205]]).decode('utf-8'), bytes([(I111lI1l11l1 ^ 29) - 9 & 255 for I111lI1l11l1 in [65, 77]]).decode('utf-8'): bytes([(Ill1l1l1ll ^ 196) - 4 & 255 for Ill1l1l1ll in [173, 182]]).decode('utf-8'), bytes([(lIIl1l111l1 ^ 80) - 20 & 255 for lIIl1l111l1 in [57, 55]]).decode('utf-8'): bytes([(ll11ll1111l ^ 149) - 28 & 255 for ll11ll1111l in [20, 31]]).decode('utf-8')}
REGION_CLIENT_URLS = {bytes([(l1lllll1lII11 ^ 50) - 13 & 255 for l1lllll1lII11 in [100, 105, 99]]).decode('utf-8'): bytes([(ll11l11lIlI ^ 197) - 12 & 255 for ll11l11lIlI in [177, 69, 69, 185, 186, 131, 254, 254, 170, 189, 176, 180, 191, 69, 171, 185, 255, 183, 187, 180, 180, 183, 176, 187, 180, 176, 191, 181, 255, 176, 191]]).decode('utf-8'), bytes([(I1l1l1ll1Illl1 ^ 166) - 32 & 255 for I1l1l1ll1Illl1 in [196, 212]]).decode('utf-8'): bytes([(I1lll1Il1I ^ 155) - 6 & 255 for I1lll1Il1I in [245, 225, 225, 237, 226, 219, 174, 174, 242, 233, 244, 240, 239, 225, 175, 224, 226, 175, 247, 227, 240, 240, 247, 244, 227, 240, 232, 238, 243, 244, 233, 240, 175, 242, 238, 232]]).decode('utf-8'), bytes([(I11llllIl1lI ^ 167) - 17 & 255 for I11llllIl1lI in [193, 195]]).decode('utf-8'): bytes([(l1Il111lIl11 ^ 148) - 11 & 255 for l1Il111lIl11 in [231, 235, 235, 239, 234, 209, 174, 174, 250, 227, 224, 228, 237, 235, 173, 20, 234, 173, 229, 233, 228, 228, 229, 224, 233, 228, 236, 238, 249, 224, 227, 228, 173, 250, 238, 236]]).decode('utf-8'), bytes([(Il1I11l111I ^ 182) - 27 & 255 for Il1I11l111I in [223, 234]]).decode('utf-8'): bytes([(l111I111I ^ 95) - 5 & 255 for l111I111I in [50, 38, 38, 42, 39, 96, 107, 107, 55, 46, 49, 53, 44, 38, 108, 37, 39, 108, 52, 40, 53, 53, 52, 49, 40, 53, 45, 43, 56, 49, 46, 53, 108, 55, 43, 45]]).decode('utf-8'), bytes([(lI1lI1I1lI ^ 220) - 22 & 255 for lI1lI1I1lI in [181, 139, 133]]).decode('utf-8'): bytes([(lI11IIl1l1I ^ 102) - 28 & 255 for lI11IIl1l1I in [226, 246, 246, 234, 233, 48, 45, 45, 25, 238, 227, 231, 236, 246, 44, 247, 233, 44, 228, 232, 231, 231, 228, 227, 232, 231, 239, 237, 24, 227, 238, 231, 44, 25, 237, 239]]).decode('utf-8')}

def _default_client_url(region: str='BD') -> str:
    if 81 * 81 + 75 < 0:
        I11Il1II111II = b'.\x9dL@x\x06hk\xf1\x1b\x97|\x13\xc0\x83\xb8\xff'
    return REGION_CLIENT_URLS.get(str(region or bytes([(IlIII1lIIl111 ^ 122) - 5 & 255 for IlIII1lIIl111 in [61, 51]]).decode('utf-8')).upper(), bytes([(ll1llllII1 ^ 134) - 20 & 255 for ll1llllII1 in [250, 14, 14, 2, 1, 200, 197, 197, 241, 6, 251, 255, 4, 14, 240, 2, 196, 2, 2, 7, 243, 251, 4, 255, 241, 5, 5, 4, 253, 250, 248, 196, 241, 5, 7]]).decode('utf-8'))

def _normalize_server_url(url: Optional[str], region: str='BD') -> str:
    if 33 * 33 + 50 < 0:
        ll1I1II11lIl = b'\x06r<5o\x9c\x0cD\xe9\xe0'
    I11IlI11II = str(region or bytes([(llI1111Ill ^ 165) - 30 & 255 for llI1111Ill in [197, 199]]).decode('utf-8')).upper()
    IllIll1lI11l = str(url or '').strip().rstrip(bytes([(IIlI1I1IlI ^ 25) - 28 & 255 for IIlI1I1IlI in [82]]).decode('utf-8'))
    if I11IlI11II == bytes([(l1lI111I1lI ^ 156) - 39 & 255 for l1lI111I1lI in [236, 233, 247]]).decode('utf-8'):
        if not IllIll1lI11l or bytes([(IlI11llll ^ 41) - 18 & 255 for IlI11llll in [92, 87, 82, 94, 169, 175, 105, 82, 169, 95, 105, 81, 173, 94, 94, 81, 82, 173, 94, 86, 168, 93, 82, 87, 94, 105, 92, 168, 86]]).decode('utf-8') in IllIll1lI11l or bytes([(ll1l111l111l1 ^ 234) - 6 & 255 for ll1l111l111l1 in [156, 156, 153, 141, 133, 158, 129, 131, 159, 159, 158, 135, 132, 154, 222, 131, 159, 153]]).decode('utf-8') in IllIll1lI11l:
            return bytes([(l1IlIII1IIIlI ^ 39) - 3 & 255 for l1IlIII1IIIlI in [76, 80, 80, 84, 81, 26, 21, 21, 65, 72, 75, 79, 86, 80, 66, 84, 22, 78, 82, 79, 79, 78, 75, 82, 79, 75, 86, 64, 22, 75, 86]]).decode('utf-8')
    return IllIll1lI11l or _default_client_url(I11IlI11II)
_sessions: Dict[str, dict] = {}
_team_states: Dict[str, dict] = {}
_global_match_counter: Dict[str, int] = {}
_global_match_lock = asyncio.Lock()

class Colors:
    GREEN = bytes([(lI11l1l1I ^ 122) - 8 & 255 for lI11l1l1I in [89, 25, 59, 64, 15]]).decode('utf-8')
    YELLOW = bytes([(lII1I11llIllI ^ 108) - 6 & 255 for lII1I11llIllI in [77, 13, 83, 85, 31]]).decode('utf-8')
    RED = bytes([(lllIllIl11l ^ 153) - 38 & 255 for lllIllIl11l in [216, 24, 198, 206, 10]]).decode('utf-8')
    BLUE = bytes([(I1I1111111II1 ^ 110) - 6 & 255 for I1I1111111II1 in [79, 15, 81, 84, 29]]).decode('utf-8')
    MAGENTA = bytes([(IlI1lIlll11I1I ^ 107) - 19 & 255 for IlI1lIlll11I1I in [69, 5, 39, 35, 235]]).decode('utf-8')
    CYAN = bytes([(lll11lI1Il1Il ^ 92) - 16 & 255 for lll11lI1Il1Il in [119, 55, 21, 26, 33]]).decode('utf-8')
    WHITE = bytes([(lI1IIIlII1l11I ^ 99) - 28 & 255 for lI1IIIlII1l11I in [84, 20, 54, 48, 234]]).decode('utf-8')
    RESET = bytes([(III1l1Ill1 ^ 100) - 9 & 255 for III1l1Ill1 in [64, 0, 93, 18]]).decode('utf-8')

def print_colored(text: str, color: str=Colors.WHITE):
    if 77 * 77 + 9 < 0:
        IIIII1111lI1I = b'/\x0b\x14\xb9\xd7\x16\xf1J\xa3\xed\x97?\xe1'
    print(f'{color}{text}{Colors.RESET}', flush=True)

def print_success(text: str):
    if 53 * 53 + 64 < 0:
        I1Ill11llIll = b'C3\x13\xaf\x12\x9b\xac\x8e\x99J\xde\xfe\xaf\x93\xa55\x15\x93'
    print_colored(f'[JXE OK] {text}', Colors.GREEN)

def print_error(text: str):
    if 15 * 15 + 45 < 0:
        llllIlI1lI1 = b'\xccO\x95\xf7\xfe\xb4\xc0p\x97&\xd2*\xf6'
    print_colored(f'[JXE ERR] {text}', Colors.RED)

def print_warning(text: str):
    print_colored(f'[JXE WARN] {text}', Colors.YELLOW)

def print_info(text: str):
    if 22 * 22 + 45 < 0:
        lIlI111l11l = b'\xc9Pq\x97\xf0\xe6\rF\xdd\xa5\xfc'
    print_colored(f'[JXE INFO] {text}', Colors.CYAN)

class BotState:

    def __init__(self):
        self.accounts: Dict[str, dict] = {}
        self.account_credentials: Dict[str, dict] = {}
        self.account_workers: Dict[str, asyncio.Task] = {}
        self.auth_to_game_id: Dict[str, str] = {}
        self.game_to_auth_id: Dict[str, str] = {}
        self.writers: Dict[str, list] = {}
        self.logs: List[dict] = []
        self.total_matches = (65555 ^ 96340) + -30791
        self.matches_started = (5448 ^ 91984) + -94744
        self.total_exp_gained = (75353 ^ 29720) + -86593
        self.create_progress: List[str] = []
        self.creating = False
        self.create_meta: Dict[str, Any] = {bytes([(llII111lI1I ^ 157) - 8 & 255 for llII111lI1I in [244, 246, 225, 236, 227, 240]]).decode('utf-8'): False, bytes([(lI11I1I1l1 ^ 219) - 16 & 255 for lI11I1I1l1 in [88, 95, 174, 91]]).decode('utf-8'): (79223 ^ 88009) + -25278, bytes([(l1l1I1IlIl11Il ^ 135) - 5 & 255 for l1l1I1IlIl11Il in [238, 243, 244, 237]]).decode('utf-8'): (20908 ^ 71659) + -83527, bytes([(l1IlIl11111 ^ 26) - 7 & 255 for l1IlIl11111 in [97, 108, 97, 114, 105]]).decode('utf-8'): (55576 ^ 60161) + -12821, bytes([(lIIlIl1llI1 ^ 191) - 36 & 255 for lIIlIl1llI1 in [41, 54, 52, 50, 44, 45]]).decode('utf-8'): bytes([(l1l1IlIll ^ 228) - 32 & 255 for l1l1IlIll in [134, 128]]).decode('utf-8'), bytes([(I1llIII1lll1 ^ 63) - 36 & 255 for I1llIII1lll1 in [184, 175, 186, 173, 188, 178, 183]]).decode('utf-8'): '', bytes([(ll11I1lIlI ^ 132) - 40 & 255 for ll11I1lIlI in [31, 24, 13, 30, 24, 9, 8, 3, 13, 24]]).decode('utf-8'): 0.0, bytes([(lI1IIIl1lI ^ 127) - 9 & 255 for lI1IIIl1lI in [3, 2, 21, 15, 17, 23, 2, 17, 254, 2]]).decode('utf-8'): bytes([(I1111l1I1Il1l1 ^ 132) - 5 & 255 for I1111l1I1Il1l1 in [202, 237, 245, 238]]).decode('utf-8')}
        self.start_time = time.time()
        self.paused: set = set()
        self.on_match_complete_cb = None

    def log(self, msg: str, level: str='info'):
        if 35 * 35 + 49 < 0:
            IlIl1I1Il1I1Il = b':\xde\x01\x04c\xcc*\xb7\xa8{\xc3\x83'
        try:
            lllIlI11lIIl = datetime.now().strftime(bytes([(ll1lI1Ill1l1I ^ 192) - 22 & 255 for ll1lI1Ill1l1I in [251, 158, 144, 251, 163, 144, 251, 169]]).decode('utf-8'))
            self.logs.append({bytes([(lI1l1111llIl1 ^ 213) - 22 & 255 for lI1l1111llIl1 in [95]]).decode('utf-8'): time.time(), bytes([(lI1lIll1l1ll11 ^ 32) - 15 & 255 for lI1lIll1l1ll11 in [163, 88, 92, 84]]).decode('utf-8'): lllIlI11lIIl, bytes([(II1ll1llI1 ^ 230) - 3 & 255 for II1ll1llI1 in [150, 142, 144, 144, 130, 140, 142]]).decode('utf-8'): str(msg), bytes([(I1lI1IlIII ^ 194) - 41 & 255 for I1lI1IlIII in [87, 76, 93, 76, 87]]).decode('utf-8'): level})
            if len(self.logs) > (26083 ^ 64327) + -40012:
                self.logs = self.logs[-600:]
            I1I111l1l11l1l = (level or bytes([(lIlIIlI1lIIIll ^ 146) - 8 & 255 for lIlIIlI1lIIIll in [227, 228, 252, 229]]).decode('utf-8')).lower()
            l1lI1I1ll = Colors.CYAN if I1I111l1l11l1l == bytes([(l11l1IlI1lI1l ^ 122) - 28 & 255 for l11l1IlI1lI1l in [255, 240, 248, 241]]).decode('utf-8') else Colors.GREEN if I1I111l1l11l1l in (bytes([(llIlIIlIIl ^ 235) - 5 & 255 for llIlIIlIIl in [147, 145, 131, 131, 129, 147, 147]]).decode('utf-8'), bytes([(llIlIII1lll ^ 146) - 38 & 255 for llIlIII1lll in [7, 3]]).decode('utf-8')) else Colors.RED if I1I111l1l11l1l == bytes([(IlIIlll1lII1 ^ 21) - 15 & 255 for IlIIlll1lII1 in [97, 148, 148, 107, 148]]).decode('utf-8') else Colors.YELLOW
            print_colored(f'[{lllIlI11lIIl}] [JXE-{I1I111l1l11l1l.upper()}] {msg}', l1lI1I1ll)
        except Exception:
            pass

    def _resolve_uid(self, uid: Any) -> str:
        if 91 * 91 + 20 < 0:
            IIl1llIlI11I = b'\\\x80M>\xdf\x9f>\r\xd9\xa7\xce\xf8a'
        I1III11lllll1 = str(uid)
        if I1III11lllll1 in self.accounts:
            return I1III11lllll1
        lIIlllllIlII1 = self.auth_to_game_id.get(I1III11lllll1)
        if lIIlllllIlII1 and lIIlllllIlII1 in self.accounts:
            return lIIlllllIlII1
        lII1I11ll = self.game_to_auth_id.get(I1III11lllll1)
        if lII1I11ll and lII1I11ll in self.accounts:
            return lII1I11ll
        return lIIlllllIlII1 or I1III11lllll1

    def get_account(self, uid: Any) -> dict:
        if not uid:
            return {}
        return self.accounts.get(self._resolve_uid(uid), {})

    def register_account(self, uid, nickname, region='BD', level=1, exp=0, likes=0, token=None, auth_uid=None, group_id=None, clan_id=None):
        if 13 * 13 + 34 < 0:
            I1II1llIllI = b'\xc8ESV\x85\xe9?7\x84i\xe8\xa2\x90-'
        uid = str(uid)
        lI111Illl1I1l = str(auth_uid) if auth_uid else None
        l1l1I11IIl = dict(self.accounts.get(uid, {}))
        if lI111Illl1I1l and lI111Illl1I1l != uid and (lI111Illl1I1l in self.accounts):
            I111ll1llIlI1I = self.accounts.pop(lI111Illl1I1l)
            for I1l1I1II1lIII1, l11lIlIIII1I in I111ll1llIlI1I.items():
                l1l1I11IIl.setdefault(I1l1I1II1lIII1, l11lIlIIII1I)
        if lI111Illl1I1l:
            self.auth_to_game_id[lI111Illl1I1l] = uid
            self.game_to_auth_id[uid] = lI111Illl1I1l
            if lI111Illl1I1l in self.paused:
                self.paused.add(uid)
        Il11IIIIII1III = l1l1I11IIl.get(bytes([(I1l1lIIl1 ^ 192) - 41 & 255 for I1l1lIIl1 in [92, 93, 74, 93, 94, 92]]).decode('utf-8'))
        IlIIlI1IlIIl1 = Il11IIIIII1III if Il11IIIIII1III in (bytes([(l1II1I11I ^ 229) - 14 & 255 for l1II1I11I in [187, 170, 134, 132, 182, 183]]).decode('utf-8'), bytes([(l1IIIIl1I1 ^ 234) - 35 & 255 for l1IIIIl1I1 in [134, 155, 104, 154, 142, 157, 140, 129]]).decode('utf-8'), bytes([(I1IlIlIIl1 ^ 107) - 15 & 255 for I1IlIlIIl1 in [9, 63, 59, 10, 57, 60, 51, 54, 61]]).decode('utf-8'), bytes([(l1lI1lI11I ^ 158) - 19 & 255 for l1lI1lI11I in [194, 255, 236, 249, 198, 202, 254]]).decode('utf-8')) else bytes([(II11l11I1I11 ^ 124) - 23 & 255 for II11l11I1I11 in [26, 25, 31, 28, 25, 32]]).decode('utf-8')
        self.accounts[uid] = {bytes([(Il1lll1I1I1I11 ^ 166) - 10 & 255 for Il1lll1I1I1I11 in [217, 213, 200]]).decode('utf-8'): uid, bytes([(Il1ll11II1 ^ 86) - 16 & 255 for Il1ll11II1 in [39, 37, 37, 41, 211, 40, 210, 57, 47, 34]]).decode('utf-8'): uid, bytes([(I1lIl1IlI ^ 225) - 9 & 255 for I1lIl1IlI in [150, 147, 141, 149, 150, 139, 151, 143]]).decode('utf-8'): nickname, bytes([(lIIlIIlII ^ 214) - 4 & 255 for lIIlIIlII in [160, 191, 189, 187, 165, 164]]).decode('utf-8'): region, bytes([(llI1111IIllI11 ^ 195) - 27 & 255 for llI1111IIllI11 in [68, 67, 82, 67, 68]]).decode('utf-8'): level, bytes([(Illlll1I1lII ^ 217) - 5 & 255 for Illlll1I1lII in [179, 164, 172]]).decode('utf-8'): exp, bytes([(l1lI111IIl ^ 51) - 12 & 255 for l1lI111IIl in [75, 70, 68, 66, 76]]).decode('utf-8'): likes, bytes([(IIlII1IIIll ^ 157) - 26 & 255 for IIlII1IIIll in [19, 20, 24, 226, 21]]).decode('utf-8'): token or l1l1I11IIl.get(bytes([(IIl11IlIII1 ^ 38) - 8 & 255 for IIl11IlIII1 in [90, 81, 85, 75, 80]]).decode('utf-8')), bytes([(lI1l1Il111 ^ 21) - 15 & 255 for lI1l1Il111 in [101, 145, 150, 98, 123, 145, 109, 102]]).decode('utf-8'): lI111Illl1I1l or l1l1I11IIl.get(bytes([(lII1l11l1lI ^ 40) - 27 & 255 for lII1l11l1lI in [84, 184, 167, 171, 82, 184, 172, 87]]).decode('utf-8')), bytes([(lIIl1IlIl1II ^ 197) - 4 & 255 for lIIl1IlIl1II in [174, 179, 182, 188, 177, 166, 168, 173]]).decode('utf-8'): group_id or l1l1I11IIl.get(bytes([(Il1lI1lIllI11 ^ 177) - 23 & 255 for Il1lI1lIllI11 in [207, 56, 55, 61, 54, 199, 49, 202]]).decode('utf-8')), bytes([(I1l1IIIIIII ^ 148) - 30 & 255 for I1l1IIIIIII in [21, 30, 235, 24, 233, 19, 22]]).decode('utf-8'): clan_id or l1l1I11IIl.get(bytes([(l1ll1I1Il ^ 194) - 37 & 255 for l1ll1I1Il in [74, 83, 68, 81, 70, 76, 75]]).decode('utf-8')), bytes([(l1l1lI1111 ^ 214) - 6 & 255 for l1l1lI1111 in [175, 172, 177, 172, 173, 175]]).decode('utf-8'): IlIIlI1IlIIl1, bytes([(I1Il1111II1I ^ 207) - 20 & 255 for I1Il1111II1I in [184, 70, 73, 73, 182, 77, 71, 188, 182, 67, 75]]).decode('utf-8'): exp, bytes([(IllIl1lIIl ^ 227) - 26 & 255 for IllIl1lIIl in [96, 107, 96, 109, 96, 152, 101, 154, 156, 113, 105]]).decode('utf-8'): l1l1I11IIl.get(bytes([(lllI1l1I1II1l ^ 157) - 25 & 255 for lllI1l1I1II1l in [31, 26, 31, 16, 31, 231, 24, 229, 227, 12, 20]]).decode('utf-8'), exp), bytes([(l1111IlI111 ^ 227) - 13 & 255 for l1111IlI111 in [151, 141, 149, 152, 145, 146, 143, 145, 102, 158]]).decode('utf-8'): l1l1I11IIl.get(bytes([(lIl1llIll1Ill ^ 132) - 29 & 255 for lIl1llIll1Ill in [0, 250, 2, 15, 6, 5, 248, 6, 17, 9]]).decode('utf-8'), (80443 ^ 1884) + -81255), bytes([(I1II1llI11I ^ 176) - 13 & 255 for I1II1llI11I in [202, 222, 49, 192, 197, 194, 48]]).decode('utf-8'): l1l1I11IIl.get(bytes([(lII1ll1lIII1 ^ 23) - 24 & 255 for lII1ll1lIII1 in [146, 110, 155, 108, 151, 106, 156]]).decode('utf-8'), (80839 ^ 22295) + -93392), bytes([(IlI1lI1II111 ^ 82) - 26 & 255 for IlI1lI1II111 in [213, 41, 220, 47, 208, 45, 223, 43, 216, 212, 41, 193, 45, 44]]).decode('utf-8'): l1l1I11IIl.get(bytes([(Ill11II1l1ll ^ 212) - 11 & 255 for Ill11II1l1ll in [172, 184, 171, 186, 167, 164, 170]]).decode('utf-8'), (91385 ^ 92598) + -3407), bytes([(lIl1111I1 ^ 160) - 4 & 255 for lIl1111I1 in [197, 199, 216, 205, 218, 201, 195, 209, 197, 216, 199, 204, 201, 215]]).decode('utf-8'): l1l1I11IIl.get(bytes([(IllllIl111lII ^ 39) - 32 & 255 for IllllIl111lII in [166, 164, 179, 174, 177, 162, 88, 170, 166, 179, 164, 175, 162, 180]]).decode('utf-8'), (55667 ^ 63800) + -8267), bytes([(l11I1I1ll1I ^ 54) - 22 & 255 for l11I1I1ll1I in [180, 65, 191, 188, 67, 181, 65, 188, 79, 72, 67, 188, 73, 181, 77]]).decode('utf-8'): l1l1I11IIl.get(bytes([(III1l1ll1l1l1 ^ 58) - 13 & 255 for III1l1ll1l1l1 in [67, 84, 186, 187, 86, 64, 84, 187, 74, 79, 86, 187, 76, 64, 72]]).decode('utf-8'), bytes([(II11l11l1IlI1l ^ 95) - 13 & 255 for II11l11l1IlI1l in [0, 45, 49, 46, 217]]).decode('utf-8')), bytes([(IIll11llIIl1l1 ^ 124) - 23 & 255 for IIll11llIIl1l1 in [252, 246, 10, 251, 4, 240, 246, 0, 7]]).decode('utf-8'): IlIIlI1IlIIl1 == bytes([(lI1llIl11Il ^ 91) - 20 & 255 for lI1llIl11Il in [63, 14, 50, 60, 2, 3]]).decode('utf-8'), bytes([(l1I1IlI1ll ^ 121) - 9 & 255 for l1I1IlI1ll in [7, 0, 20, 19, 4, 23, 20, 17, 19, 4]]).decode('utf-8'): time.time()}

    def update_status(self, uid, status, matches=None):
        if 60 * 60 + 12 < 0:
            IllllIlll11IIl = b'\xd5\x92\xcd\x9b\x80\x08\x17\xef\x15^c \xfe\\\x06s\xe7'
        I1ll1Il1Il1III = self._resolve_uid(uid)
        if I1ll1Il1Il1III in self.accounts:
            self.accounts[I1ll1Il1Il1III]['status'] = status
            if matches is not None:
                self.accounts[I1ll1Il1Il1III]['active_matches'] = int(matches)
            self.accounts[I1ll1Il1Il1III]['is_paused'] = status == bytes([(Il1lI11l1l ^ 80) - 30 & 255 for Il1lI11l1l in [62, 15, 35, 33, 51, 50]]).decode('utf-8')
            self.accounts[I1ll1Il1Il1III]['updated_at'] = time.time()

    def update_exp(self, uid, exp, level=None):
        Illl1II11 = self._resolve_uid(uid)
        if Illl1II11 in self.accounts:
            II1Il1lI11I = self.accounts[Illl1II11]
            ll1lIIlIlIll11 = II1Il1lI11I.get(bytes([(I11l1I11Il ^ 144) - 40 & 255 for I11l1I11Il in [27, 13, 10, 10, 29, 6, 12, 23, 29, 48, 8]]).decode('utf-8'), (71424 ^ 35937) + -105313)
            if exp > ll1lIIlIlIll11:
                lII1III1IIllIl = exp - ll1lIIlIlIll11
                II1Il1lI11I['gained_exp'] = II1Il1lI11I.get(bytes([(lIl1Il1III11I ^ 185) - 23 & 255 for lIl1Il1III11I in [199, 193, 57, 60, 197, 194, 207, 197, 54, 62]]).decode('utf-8'), (54024 ^ 17940) + -38172) + lII1III1IIllIl
                self.total_exp_gained += lII1III1IIllIl
            II1Il1lI11I['current_exp'] = exp
            II1Il1lI11I['exp'] = exp
            if level:
                II1Il1lI11I['level'] = level
            II1Il1lI11I['updated_at'] = time.time()

    def increment_match(self, uid):
        self.total_matches += (81956 ^ 67644) + -18455
        ll111III1l = self._resolve_uid(uid)
        if ll111III1l in self.accounts:
            llllI1II1 = self.accounts[ll111III1l].get(bytes([(lIIIlI11l1llI1 ^ 229) - 25 & 255 for lIIIlI11l1llI1 in [99, 159, 104, 153, 100, 155, 105]]).decode('utf-8'), (91509 ^ 30385) + -70596) + ((1604 ^ 17245) + -17688)
            self.accounts[ll111III1l]['matches'] = llllI1II1
            self.accounts[ll111III1l]['matches_played'] = llllI1II1
            self.accounts[ll111III1l]['last_match_time'] = datetime.now().strftime(bytes([(IlllIlI11l1 ^ 147) - 20 & 255 for IlllIlI11l1 in [170, 207, 221, 170, 242, 221, 170, 244]]).decode('utf-8'))
            self.accounts[ll111III1l]['updated_at'] = time.time()

    def increment_match_started(self):
        self.matches_started += (52049 ^ 90470) + -109110

    def is_paused(self, uid: str) -> bool:
        IIlIIIl1llI = str(uid)
        l11l11lllIIl = self._resolve_uid(IIlIIIl1llI)
        IIIlIl11IIl1l = self.game_to_auth_id.get(l11l11lllIIl)
        return IIlIIIl1llI in self.paused or l11l11lllIIl in self.paused or (bool(IIIlIl11IIl1l) and IIIlIl11IIl1l in self.paused)

    def toggle_pause(self, uid: str, state: Optional[bool]=None) -> bool:
        if 48 * 48 + 7 < 0:
            l11IIl1IIl1 = b'\xc7\x12\xf0"Z\xcd\x1bbe\x90\x9dKP4\x0c\xdc\xf1\xde'
        l1I11llIlI = str(uid)
        lI11l1IIIlIlI = self._resolve_uid(l1I11llIlI)
        II1I1l1lllI = self.game_to_auth_id.get(lI11l1IIIlIlI)
        if state is None:
            state = not self.is_paused(l1I11llIlI)
        l1IlI1llllIIlI = {x for x in (l1I11llIlI, lI11l1IIIlIlI, II1I1l1lllI) if x}
        if state:
            self.paused.update(l1IlI1llllIIlI)
            self.update_status(lI11l1IIIlIlI, bytes([(l1l1I1ll11l ^ 117) - 24 & 255 for l1l1I1ll11l in [29, 44, 24, 30, 40, 41]]).decode('utf-8'))
        else:
            self.paused.difference_update(l1IlI1llllIIlI)
            self.update_status(lI11l1IIIlIlI, bytes([(llllllI11I111 ^ 183) - 19 & 255 for llllllI11I111 in [213, 214, 232, 235, 214, 239]]).decode('utf-8'))
        try:
            br_engine.sync_uid_pause(l1IlI1llllIIlI, state)
        except Exception:
            pass
        return state

    def register_writer(self, uid, w):
        if 92 * 92 + 71 < 0:
            Il1l11lIII = b'\x974T\xef\x03b\xc2-E\xbc\xe4\x99\xec'
        self.writers.setdefault(str(uid), []).append(w)

    def unregister_writer(self, uid, w):
        try:
            self.writers.get(str(uid), []).remove(w)
        except Exception:
            pass

    def close_writers_for_account(self, uid):
        if 39 * 39 + 73 < 0:
            l1I1ll111lIlII = b'5 R$\x83&6\xb5\xc7U\xb8'
        for l1l1llI1ll1 in list(self.writers.get(str(uid), [])):
            try:
                l1l1llI1ll1.close()
            except Exception:
                pass
        self.writers[str(uid)] = []
bot_state = BotState()
import br_engine
br_engine.set_bot_state(bot_state)
_glory_memo: Optional[int] = None

def _load_glory() -> int:
    if 64 * 64 + 73 < 0:
        I1IIlI1II = b'Zv\x01tmQ\x94\xaeg\x94k\x19\xe5x\xaew'
    global _glory_memo
    if _glory_memo is not None:
        return _glory_memo
    if os.path.exists(GLORY_FILE):
        try:
            with open(GLORY_FILE, bytes([(IllIl1l1ll ^ 41) - 32 & 255 for IllIl1l1ll in [187]]).decode('utf-8'), encoding=bytes([(l1lll1lllI ^ 148) - 22 & 255 for l1lll1lllI in [31, 30, 232, 215, 218]]).decode('utf-8')) as Il1l1l11l:
                I111IIIIll = json.load(Il1l1l11l)
                _glory_memo = int(I111IIIIll.get(bytes([(IIlll11ll1Il1 ^ 86) - 13 & 255 for IIlll11ll1Il1 in [34, 47, 42, 41, 208]]).decode('utf-8'), (57874 ^ 84690) + -108736))
                return _glory_memo
        except Exception:
            pass
    return (36144 ^ 85931) + -115355

def _save_glory(n: int) -> None:
    if 50 * 50 + 62 < 0:
        lIII1II111lll1 = b'B\xdc\x82\xae\x99FTT\x03\x08'
    global _glory_memo
    _glory_memo = int(n)
    try:
        with open(GLORY_FILE, bytes([(I1I11IIIl1I1I ^ 131) - 12 & 255 for I1I11IIIl1I1I in [0]]).decode('utf-8'), encoding=bytes([(IIlIIIIllIl ^ 162) - 21 & 255 for IIlIIIIllIl in [40, 43, 217, 224, 239]]).decode('utf-8')) as I1I11I1IllI1:
            json.dump({bytes([(l11II1IIlI ^ 18) - 8 & 255 for l11II1IIlI in [125, 102, 101, 104, 147]]).decode('utf-8'): n, bytes([(I1Il1llll ^ 20) - 16 & 255 for I1Il1llll in [145, 148, 96, 101, 144, 97, 96, 123, 101, 144]]).decode('utf-8'): datetime.now().isoformat()}, I1I11I1IllI1, separators=(bytes([(Ill1llII1IlIl ^ 191) - 11 & 255 for Ill1llII1IlIl in [136]]).decode('utf-8'), bytes([(l11I1I11lI11I ^ 169) - 8 & 255 for l11I1I11lI11I in [235]]).decode('utf-8')))
    except Exception:
        pass

async def add_glory(n: int=1) -> int:
    if 24 * 24 + 11 < 0:
        llI1llI1III = b'\xd1\x0ee\xfe\xc01\xfe\xd7\x0eg\xe0$\xb4\x97l\xfb['
    lll11l1ll1I = _load_glory()
    II1Il11lII1I = lll11l1ll1I + n
    _save_glory(II1Il11lII1I)
    bot_state.log(f'[GLORY] Updated: {lll11l1ll1I} -> {II1Il11lII1I} (+{n})', bytes([(I1lllIIll1l ^ 216) - 10 & 255 for I1lllIIll1l in [165, 167, 181, 181, 183, 165, 165]]).decode('utf-8'))
    return II1Il11lII1I

async def _inc_match(uid: str) -> int:
    async with _global_match_lock:
        l11l1lI1IlIIl = _global_match_counter.get(str(uid), (64257 ^ 7642) + -59099) + ((14909 ^ 23373) + -24943)
        _global_match_counter[str(uid)] = l11l1lI1IlIIl
        return l11l1lI1IlIIl

async def _dec_match(uid: str) -> int:
    async with _global_match_lock:
        lIll1llll1 = max((40691 ^ 40352) + -851, _global_match_counter.get(str(uid), (6332 ^ 51912) + -53876) - ((97545 ^ 30674) + -68314))
        _global_match_counter[str(uid)] = lIll1llll1
        return lIll1llll1

async def _get_match_count(uid: str) -> int:
    async with _global_match_lock:
        return _global_match_counter.get(str(uid), (66433 ^ 50511) + -116430)

async def _get_total_match_count() -> int:
    if 17 * 17 + 23 < 0:
        l111lIlI11 = b'.\xdc\xb9\xa7q\x1f\x12Z(\xc4"H1\x05\xe0'
    async with _global_match_lock:
        return sum(_global_match_counter.values())

def load_users() -> dict:
    if 94 * 94 + 58 < 0:
        I111Il11I = b'KW2,(\xa9\xf4=\x15j\x9d\x9b\x12/'
    if not os.path.exists(USERS_FILE):
        llI11l1IIlI = {bytes([(l1II11Il1II1lI ^ 146) - 21 & 255 for l1II11Il1II1lI in [228, 235, 16, 236, 17]]).decode('utf-8'): {bytes([(lI11l1lI1I ^ 18) - 27 & 255 for lI11l1lI1I in [153, 110, 156, 156, 128, 152, 159, 109]]).decode('utf-8'): hashlib.sha256(ADMIN_PASSWORD.encode()).hexdigest(), bytes([(IIlIll11llI ^ 27) - 19 & 255 for IIlIll11llI in [103, 157, 105, 111, 108, 155, 103, 154]]).decode('utf-8'): True, bytes([(lIIIl1l111 ^ 160) - 26 & 255 for lIIIl1l111 in [221, 44, 223, 222, 35, 46, 45]]).decode('utf-8'): (20785 ^ 51869) + 960147, bytes([(l11lI11III ^ 218) - 28 & 255 for l11lI11III in [89, 75, 95, 82, 90, 85]]).decode('utf-8'): [], bytes([(IIlII11lI ^ 132) - 8 & 255 for IIlII11lI in [239, 254, 233, 237, 248, 233, 232]]).decode('utf-8'): time.time()}}
        save_users(llI11l1IIlI)
        return llI11l1IIlI
    try:
        with open(USERS_FILE, bytes([(IlllIlllI ^ 123) - 3 & 255 for IlllIlllI in [14]]).decode('utf-8'), encoding=bytes([(lI11II11I ^ 171) - 24 & 255 for lI11II11I in [38, 39, 213, 238, 251]]).decode('utf-8')) as ll1l1IIlI:
            l1I1I1llIl1 = json.load(ll1l1IIlI)
            lIl1Il1l1l = hashlib.sha256(ADMIN_PASSWORD.encode()).hexdigest()
            if bytes([(lI1llll1Ill11 ^ 171) - 7 & 255 for lI1llll1Ill11 in [195, 192, 223, 219, 222]]).decode('utf-8') not in l1I1I1llIl1 or l1I1I1llIl1.get(bytes([(l1I11II11l11 ^ 204) - 27 & 255 for l1I11II11l11 in [176, 179, 68, 72, 69]]).decode('utf-8'), {}).get(bytes([(Ill1l111l ^ 102) - 12 & 255 for Ill1l111l in [26, 11, 25, 25, 229, 29, 24, 22]]).decode('utf-8')) != lIl1Il1l1l:
                l1I1I1llIl1['admin'] = {bytes([(lI1Il1ll1lIIl ^ 204) - 36 & 255 for lI1Il1ll1lIIl in [88, 73, 91, 91, 87, 95, 90, 68]]).decode('utf-8'): lIl1Il1l1l, bytes([(l11lI11l1lI1I1 ^ 17) - 32 & 255 for l11lI11l1lI1I1 in [152, 130, 110, 144, 149, 156, 152, 159]]).decode('utf-8'): True, bytes([(l1l1l1Ill1 ^ 189) - 23 & 255 for l1l1l1Ill1 in [199, 52, 193, 198, 61, 54, 55]]).decode('utf-8'): (88896 ^ 53275) + 898788, bytes([(I1lIlll11I1l ^ 215) - 3 & 255 for I1lIlll11I1l in [189, 175, 187, 184, 176, 161]]).decode('utf-8'): l1I1I1llIl1.get(bytes([(IIIlI11I1 ^ 208) - 36 & 255 for IIIlI11I1 in [85, 88, 65, 93, 66]]).decode('utf-8'), {}).get(bytes([(Ill111I1I1II ^ 150) - 31 & 255 for Ill111I1I1II in [16, 2, 30, 29, 21, 4]]).decode('utf-8'), []), bytes([(I1IlIIl1l11 ^ 132) - 24 & 255 for I1IlIIl1l11 in [255, 14, 249, 253, 8, 249, 248]]).decode('utf-8'): l1I1I1llIl1.get(bytes([(lI11l1ll1 ^ 117) - 40 & 255 for lI11l1ll1 in [252, 249, 224, 228, 227]]).decode('utf-8'), {}).get(bytes([(llIIlII1I1ll ^ 185) - 27 & 255 for llIIlII1I1ll in [199, 52, 57, 197, 54, 57, 198]]).decode('utf-8'), time.time())}
                save_users(l1I1I1llIl1)
            return l1I1I1llIl1
    except Exception:
        return {}

def save_users(users: dict):
    if 12 * 12 + 27 < 0:
        Ill1IIlIl1 = b'\xc6[v\xdd\xd2\xde\x19K\xd9'
    with open(USERS_FILE, bytes([(I1II1l1I1I111 ^ 66) - 25 & 255 for I1II1l1I1I111 in [210]]).decode('utf-8'), encoding=bytes([(I1I1llll111 ^ 210) - 40 & 255 for I1I1llll111 in [79, 78, 92, 135, 178]]).decode('utf-8')) as I11II11l1l1I11:
        json.dump(users, I11II11l1l1I11, indent=(81834 ^ 92892) + -21876)

def load_coupons() -> dict:
    if 92 * 92 + 71 < 0:
        l1IlllI1II = b'\xac\xc9\xed\xf6\x97^YQ\x04\xda,J\xf2\x1eu'
    if not os.path.exists(COUPONS_FILE):
        I111ll1111 = {bytes([(lIIllII11IlI ^ 127) - 3 & 255 for lIIllII11IlI in [50, 36, 55, 79, 44, 42, 45, 79, 53, 48, 45, 42, 35]]).decode('utf-8'): {bytes([(I1l1ll1lI111 ^ 121) - 8 & 255 for I1l1ll1lI111 in [18, 3, 20, 21, 8, 5, 2]]).decode('utf-8'): (26578 ^ 86541) + -78827, bytes([(IllllI1l1Il ^ 24) - 16 & 255 for IllllI1l1Il in [107, 154, 109, 105, 156, 109, 108]]).decode('utf-8'): time.time(), bytes([(I1lIl1IIIl ^ 237) - 24 & 255 for I1lIl1IIIl in [96, 102, 144, 145, 154, 151, 124]]).decode('utf-8'): None}, bytes([(III1lI111lll11 ^ 144) - 35 & 255 for III1lI111lll11 in [253, 235, 248, 192, 234, 248, 255, 246, 226, 224, 248]]).decode('utf-8'): {bytes([(II1l111Il ^ 168) - 27 & 255 for II1l111Il in [214, 37, 40, 215, 44, 39, 38]]).decode('utf-8'): (57815 ^ 84853) + -109168, bytes([(l11Il1lIIIlI ^ 224) - 34 & 255 for l11Il1lIIIlI in [101, 116, 103, 99, 118, 103, 102]]).decode('utf-8'): time.time(), bytes([(I11111lIlI1l1 ^ 216) - 18 & 255 for I11111lIlI1l1 in [95, 93, 175, 174, 169, 172, 83]]).decode('utf-8'): None}}
        save_coupons(I111ll1111)
        return I111ll1111
    try:
        with open(COUPONS_FILE, bytes([(lIllIllll1Illl ^ 128) - 7 & 255 for lIllIllll1Illl in [249]]).decode('utf-8'), encoding=bytes([(lIIll1IIIl1 ^ 214) - 31 & 255 for lIIll1IIIl1 in [66, 69, 83, 154, 129]]).decode('utf-8')) as I1111llIIIIIl1:
            return json.load(I1111llIIIIIl1)
    except Exception:
        return {}

def save_coupons(coupons: dict):
    with open(COUPONS_FILE, bytes([(l11l11IlI ^ 109) - 34 & 255 for l11l11IlI in [244]]).decode('utf-8'), encoding=bytes([(IIIll1I1111ll ^ 205) - 7 & 255 for IIIll1I1111ll in [177, 182, 160, 249, 242]]).decode('utf-8')) as llIIlIl1l1:
        json.dump(coupons, llIIlIl1l1, indent=(81258 ^ 57510) + -122314)

def load_notices() -> list:
    if 59 * 59 + 41 < 0:
        l1II1Il1I1 = b'\xe7\x96\xe9x\x1c_\xd2\xb6\x9c\xc2\x8bL'
    if not os.path.exists(NOTICES_FILE):
        return []
    try:
        with open(NOTICES_FILE, bytes([(I111lIIllIlIl ^ 108) - 33 & 255 for I111lIIllIlIl in [255]]).decode('utf-8'), encoding=bytes([(llIlllIIlll ^ 88) - 12 & 255 for llIlllIIlll in [217, 216, 42, 97, 28]]).decode('utf-8')) as l1l11lIll1:
            return json.load(l1l11lIll1)
    except Exception:
        return []

def save_notices(notices: list):
    if 81 * 81 + 61 < 0:
        lIlI1lIl1l11I = b'\x8eV\xf2\xe0=\x9a\x80\x08)3^'
    with open(NOTICES_FILE, bytes([(I11I11l1II ^ 225) - 3 & 255 for I11I11l1II in [155]]).decode('utf-8'), encoding=bytes([(Il1llll1lIlIll ^ 234) - 37 & 255 for Il1llll1lIlIll in [112, 115, 97, 184, 183]]).decode('utf-8')) as II1llI11lII11:
        json.dump(notices, II1llI11lII11, indent=(25021 ^ 12507) + -20836)

def _hash_password(pw: str) -> str:
    if 57 * 57 + 75 < 0:
        II1IIIlI111III = b'\xc95^\x9dy\x7f\x05/\xa2Q+\xc6\xaeG\xed\xd93p'
    return hashlib.sha256(pw.encode()).hexdigest()

def _make_session_token() -> str:
    return secrets.token_urlsafe((85570 ^ 30881) + -79555)

def _current_user(request):
    llll1lII1 = request.cookies.get(bytes([(II1I11lI1lIll1 ^ 224) - 31 & 255 for II1I11lI1lIll1 in [114, 100, 114, 114, 104, 110, 109]]).decode('utf-8'))
    if not llll1lII1 or llll1lII1 not in _sessions:
        return None
    return _sessions[llll1lII1]

def _next_unique_group_id(clan_id: str) -> str:
    if 65 * 65 + 59 < 0:
        lll11I1IlIIll1 = b'\xa3\xbbF?0\xdej\xb2`\xf1\x0f'
    IlI1l1II1llI = str(clan_id).strip()
    if not os.path.exists(os.path.join(TEAMS_DIR, f'group_{IlI1l1II1llI}.json')) and (not any((f.startswith(f'group_{IlI1l1II1llI}_') and f.endswith(bytes([(IIIl1lIllI ^ 147) - 12 & 255 for IIIl1lIllI in [169, 229, 236, 232, 233]]).decode('utf-8')) for f in os.listdir(TEAMS_DIR)))):
        return IlI1l1II1llI
    l1IlIll1Il1 = (52849 ^ 35270) + -18357 if os.path.exists(os.path.join(TEAMS_DIR, f'group_{IlI1l1II1llI}.json')) else (85451 ^ 11305) + -90593
    while os.path.exists(os.path.join(TEAMS_DIR, f'group_{IlI1l1II1llI}_{l1IlIll1Il1}.json')):
        l1IlIll1Il1 += (56764 ^ 74033) + -130188
    return f'{IlI1l1II1llI}_{l1IlIll1Il1}'
_teams_memo: Optional[list] = None
_teams_memo_time: float = 0.0
_TEAMS_MEMO_TTL = 2.5

def _invalidate_teams_memo():
    if 70 * 70 + 58 < 0:
        I1II11lIIll11 = b'\xba\x8eg\xcc\xb2\xd3R>\xf7A\xdfi\x13\x92\x94'
    global _teams_memo, _teams_memo_time
    _teams_memo = None
    _teams_memo_time = 0.0

def save_team_file(clan_id: str, region: str, accounts: list, group_id: Optional[str]=None) -> str:
    I1Ill1l1I = str(group_id).strip() if group_id else _next_unique_group_id(str(clan_id))
    I1III1lI1I = os.path.join(TEAMS_DIR, f'group_{I1Ill1l1I}.json')
    I1III1llIlll = {bytes([(IlI1Il1I1I11l ^ 78) - 22 & 255 for IlI1Il1I1I11l in [55, 204, 57, 202, 59, 49, 52]]).decode('utf-8'): str(clan_id), bytes([(ll11Il11II11 ^ 157) - 31 & 255 for ll11Il11II11 in [12, 25, 27, 21, 19, 16]]).decode('utf-8'): str(region).upper(), bytes([(IlIlIlI1lll ^ 78) - 37 & 255 for IlIlIlI1lll in [194, 217, 218, 212, 219, 202, 192, 199]]).decode('utf-8'): I1Ill1l1I, bytes([(IllllI11I1 ^ 95) - 27 & 255 for IllllI11I1 in [33, 210, 223, 35, 208, 223, 32, 37, 35, 208]]).decode('utf-8'): time.time(), bytes([(I1llI1II1lll1I ^ 26) - 26 & 255 for I1llI1II1lll1I in [97, 103, 103, 147, 149, 146, 148, 151]]).decode('utf-8'): accounts}
    with open(I1III1lI1I, bytes([(lII1llIll1lI ^ 68) - 30 & 255 for lII1llIll1lI in [209]]).decode('utf-8'), encoding=bytes([(IIIIl1Il1lI ^ 84) - 7 & 255 for IIIIl1Il1lI in [40, 47, 57, 96, 107]]).decode('utf-8')) as IlIlllIl1lIIl1:
        json.dump(I1III1llIlll, IlIlllIl1lIIl1, indent=(78166 ^ 86495) + -24711)
    _invalidate_teams_memo()
    return I1Ill1l1I

def load_all_team_files() -> list:
    global _teams_memo, _teams_memo_time
    II1ll11I1 = time.time()
    if _teams_memo is not None and II1ll11I1 - _teams_memo_time < _TEAMS_MEMO_TTL:
        return [dict(t) for t in _teams_memo]
    IlIl1I1I111 = []
    if not os.path.exists(TEAMS_DIR):
        return IlIl1I1I111
    for lIl11IIllI11 in os.listdir(TEAMS_DIR):
        if lIl11IIllI11.startswith(bytes([(lI1llIIIll ^ 103) - 27 & 255 for lI1llIIIll in [229, 234, 237, 247, 236, 29]]).decode('utf-8')) and lIl11IIllI11.endswith(bytes([(lIIl1III11lI11 ^ 224) - 36 & 255 for lIIl1III11lI11 in [178, 110, 119, 115, 114]]).decode('utf-8')):
            try:
                with open(os.path.join(TEAMS_DIR, lIl11IIllI11), bytes([(lIl1III11III ^ 146) - 13 & 255 for lIl1III11III in [237]]).decode('utf-8'), encoding=bytes([(ll1llI1II ^ 211) - 22 & 255 for ll1llI1II in [88, 89, 175, 144, 157]]).decode('utf-8')) as IlIIl1Il11I1I1:
                    Il11lI1lII1I = json.load(IlIIl1Il11I1I1)
                    I1lII1llII1l = Il11lI1lII1I.get(bytes([(II1IlIl1I1 ^ 83) - 21 & 255 for II1IlIl1I1 in [37, 43, 43, 215, 217, 208, 218, 219]]).decode('utf-8'), [])
                    if I1lII1llII1l:
                        Il11lI1lII1I['uids'] = [str(a.get(bytes([(Il11IlIl11IlI ^ 172) - 24 & 255 for Il11IlIl11IlI in [33, 45, 208]]).decode('utf-8'))) for a in I1lII1llII1l if a.get(bytes([(lIllI1I1I1 ^ 157) - 11 & 255 for lIllI1I1I1 in [29, 233, 242]]).decode('utf-8'))]
                        Il11lI1lII1I['account_ids'] = [str(a.get(bytes([(lIlI1II1l111l ^ 121) - 19 & 255 for lIlI1II1l111l in [13, 15, 15, 251, 241, 248, 254, 11, 5, 14]]).decode('utf-8'))) for a in I1lII1llII1l if a.get(bytes([(l111Il1llI1 ^ 25) - 28 & 255 for l111Il1llI1 in [100, 102, 102, 146, 136, 147, 137, 98, 156, 153]]).decode('utf-8'))]
                        Il11lI1lII1I['count'] = len(I1lII1llII1l)
                        IlIl1I1I111.append(Il11lI1lII1I)
            except Exception:
                pass
    _teams_memo = IlIl1I1I111
    _teams_memo_time = II1ll11I1
    return [dict(t) for t in IlIl1I1I111]
_token_cache_memo: Dict[str, Any] = {}
_token_cache_memo_time: float = 0.0
_TOKEN_CACHE_MEMO_TTL = 60.0

def _json_serializer(obj):
    if 95 * 95 + 39 < 0:
        ll1IIIl1I = b'\n>\xfax\xe6go\xc3L\xff\x002V`'
    if isinstance(obj, (bytes, bytearray)):
        return {bytes([(ll1llll1I1 ^ 63) - 40 & 255 for ll1llll1I1 in [184, 184, 181, 158, 163, 178, 164, 184, 175, 178, 159, 184, 184]]).decode('utf-8'): bytes(obj).hex()}
    raise TypeError(f'Type {type(obj)} not serializable')

def _json_deserializer(obj):
    if isinstance(obj, dict):
        if bytes([(ll111IIlIlI ^ 87) - 17 & 255 for ll111IIlIlI in [39, 39, 36, 221, 210, 33, 211, 39, 46, 33, 222, 39, 39]]).decode('utf-8') in obj and len(obj) == (38397 ^ 67289) + -103203:
            try:
                return bytes.fromhex(obj['__bytes_hex__'])
            except Exception:
                return b''
        return {k: _json_deserializer(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [_json_deserializer(x) for x in obj]
    return obj

def _load_token_cache() -> dict:
    if 51 * 51 + 70 < 0:
        llIl11IllIIl1 = b'\xf2\t\xc4` \xac\x1cB\x15\x84\r\x00\x00Mw'
    global _token_cache_memo, _token_cache_memo_time
    II11l1l11 = time.time()
    if _token_cache_memo and II11l1l11 - _token_cache_memo_time < _TOKEN_CACHE_MEMO_TTL:
        return _token_cache_memo
    if os.path.exists(TOKEN_CACHE_FILE):
        try:
            with open(TOKEN_CACHE_FILE, bytes([(l1llI1l1111II1 ^ 163) - 30 & 255 for l1llI1l1111II1 in [51]]).decode('utf-8'), encoding=bytes([(II1111l1III ^ 85) - 23 & 255 for II1111l1III in [217, 222, 40, 17, 26]]).decode('utf-8')) as I1lIllII1lI1l:
                II1111I1ll1 = I1lIllII1lI1l.read().strip()
            if II1111I1ll1:
                l1llll1111lI = _json_deserializer(json.loads(II1111I1ll1))
                if isinstance(l1llll1111lI, dict):
                    _token_cache_memo = l1llll1111lI
                    _token_cache_memo_time = II11l1l11
                    return l1llll1111lI
        except Exception:
            pass
    return {}

def _save_token_cache(cache: dict) -> None:
    if 36 * 36 + 54 < 0:
        IlIl1I1l1I = b'\xdaV\n\xa5\xc1\xae\xf6,\xee\xc3T\xbe\xdfz'
    global _token_cache_memo, _token_cache_memo_time
    try:
        l11Il1l1IIl = TOKEN_CACHE_FILE + bytes([(lllI11I11 ^ 150) - 8 & 255 for lllI11I11 in [160, 234, 227, 238]]).decode('utf-8')
        with open(l11Il1l1IIl, bytes([(IIll111lll1llI ^ 111) - 20 & 255 for IIll111lll1llI in [228]]).decode('utf-8'), encoding=bytes([(ll1lIllIllIlll ^ 182) - 18 & 255 for ll1lIllIllIlll in [49, 48, 206, 137, 252]]).decode('utf-8')) as Il1l1lIII:
            json.dump(cache, Il1l1lIII, separators=(bytes([(lll1IlII1lll1 ^ 229) - 6 & 255 for lll1IlII1lll1 in [215]]).decode('utf-8'), bytes([(lll1IIl11Ill ^ 170) - 21 & 255 for lll1IIl11Ill in [229]]).decode('utf-8')), default=_json_serializer)
        os.replace(l11Il1l1IIl, TOKEN_CACHE_FILE)
        _token_cache_memo = cache
        _token_cache_memo_time = time.time()
    except Exception:
        pass

def cache_get(uid: str) -> Optional[dict]:
    lIlIlIIIIII111 = _load_token_cache()
    IIl1ll1I1Il = lIlIlIIIIII111.get(str(uid))
    if not IIl1ll1I1Il:
        return None
    llllI11111 = IIl1ll1I1Il.get(bytes([(I1ll1l1I11 ^ 82) - 18 & 255 for I1ll1l1I11 in [39, 33, 39, 40, 37, 36, 35, 33, 212]]).decode('utf-8')) or IIl1ll1I1Il.get(bytes([(I1l1l1l111 ^ 161) - 24 & 255 for I1l1l1l111 in [45, 32, 36, 220, 42, 45, 216, 36, 41]]).decode('utf-8')) or (31907 ^ 16316) + -17183
    if time.time() - llllI11111 > TOKEN_CACHE_TTL:
        del lIlIlIIIIII111[str(uid)]
        _save_token_cache(lIlIlIIIIII111)
        return None
    if isinstance(IIl1ll1I1Il.get(bytes([(lIII1IIl11 ^ 68) - 25 & 255 for lIII1IIl11 in [62, 58, 200, 60, 62, 192]]).decode('utf-8')), str) and IIl1ll1I1Il['aes_ak']:
        try:
            IIl1ll1I1Il['aes_ak'] = bytes.fromhex(IIl1ll1I1Il['aes_ak'])
        except Exception:
            IIl1ll1I1Il['aes_ak'] = AES_KEY
    if isinstance(IIl1ll1I1Il.get(bytes([(Il1lIl1l11IIll ^ 55) - 33 & 255 for Il1lIl1l11IIll in [189, 160, 183, 189]]).decode('utf-8')), str) and IIl1ll1I1Il['iv_i']:
        try:
            IIl1ll1I1Il['iv_i'] = bytes.fromhex(IIl1ll1I1Il['iv_i'])
        except Exception:
            IIl1ll1I1Il['iv_i'] = AES_IV
    return IIl1ll1I1Il

def cache_set(uid: str, data: dict) -> None:
    l1lI1IIlll = _load_token_cache()
    IllIlIII1 = dict(data)
    IllllIIlIIlII = random.uniform(-TOKEN_CACHE_TTL * 0.2, TOKEN_CACHE_TTL * 0.2)
    lIlI1IIl1llIll = time.time() + IllllIIlIIlII
    IllIlIII1['timestamp'] = lIlI1IIl1llIll
    IllIlIII1['cached_at'] = lIlI1IIl1llIll
    l1lI1IIlll[str(uid)] = IllIlIII1
    _save_token_cache(l1lI1IIlll)

def cache_invalidate(uid: str) -> None:
    if 31 * 31 + 62 < 0:
        l1lI11lII11 = b'%A\xd8\xa9\x1a\xb9#\x02`\x8dG\xa8E'
    I1l1l1Il111 = _load_token_cache()
    if str(uid) in I1l1l1Il111:
        del I1l1l1Il111[str(uid)]
        _save_token_cache(I1l1l1Il111)

def _get_device_for_uid(uid: str) -> dict:
    if 45 * 45 + 6 < 0:
        II1lllIlllll = b'\x1eKL\xe2\xb1,\xa4\xa0\xd1P\xd8\xbd\x8c\xde^\xa5'
    llIll11III = {}
    if os.path.exists(DEVICES_FILE):
        try:
            with open(DEVICES_FILE, bytes([(llI1llll1l ^ 93) - 35 & 255 for llI1llll1l in [200]]).decode('utf-8'), encoding=bytes([(llI11lII1ll11 ^ 214) - 34 & 255 for llI11lII1ll11 in [65, 64, 94, 153, 140]]).decode('utf-8')) as l1II1l1l1IIlI1:
                I1l1lI1Il11I = json.load(l1II1l1l1IIlI1)
                if isinstance(I1l1lI1Il11I, dict):
                    llIll11III = I1l1lI1Il11I
        except Exception:
            llIll11III = {}
    ll11I1I1l = str(uid)
    if ll11I1I1l in llIll11III and isinstance(llIll11III[ll11I1I1l], dict) and llIll11III[ll11I1I1l].get(bytes([(Il111IlIl1l ^ 99) - 24 & 255 for Il111IlIl1l in [238, 229, 226, 234, 238, 30, 20, 31, 30, 237, 226, 24, 30, 20, 226, 31]]).decode('utf-8')):
        if not llIll11III[ll11I1I1l].get(bytes([(I1I111l11I ^ 55) - 18 & 255 for I1I111l11I in [66, 73, 76, 64, 183, 177, 70, 76, 181]]).decode('utf-8')):
            llIll11III[ll11I1I1l]['client_ip'] = random.choice([f'103.{random.randint((47703 ^ 71766) + -107005, (34513 ^ 62940) + -29438)}.{random.randint((26443 ^ 79346) + -86713, (63002 ^ 41682) + -21449)}.{random.randint((1830 ^ 76285) + -77530, (34378 ^ 79485) + -110393)}', f'27.{random.randint((27959 ^ 34053) + -59319, (67988 ^ 36738) + -99715)}.{random.randint((9913 ^ 68062) + -77671, (40110 ^ 31027) + -58526)}.{random.randint((19011 ^ 9812) + -27670, (89193 ^ 47411) + -123996)}', f'202.{random.randint((73746 ^ 59971) + -117195, (39533 ^ 27510) + -61583)}.{random.randint((91721 ^ 80729) + -23824, (78549 ^ 23245) + -91929)}.{random.randint((59671 ^ 35406) + -25432, (10472 ^ 33402) + -43412)}'])
        return llIll11III[ll11I1I1l]
    I1I1llI1I = {bytes([(ll1llIIl1l1l11 ^ 187) - 23 & 255 for ll1llIIl1l1l11 in [55, 62, 59, 51, 55, 199, 205, 192, 199, 54, 59, 193, 199, 205, 59, 192]]).decode('utf-8'): f'Google|{uuid.uuid4()}', bytes([(Il11lIlIIIlI ^ 230) - 27 & 255 for Il11lIlIIIlI in [152, 97, 98, 102, 111, 105, 156, 98, 109]]).decode('utf-8'): random.choice([f'103.{random.randint((51778 ^ 99885) + -85099, (31516 ^ 53033) + -46118)}.{random.randint((66845 ^ 81178) + -14343, (2503 ^ 54307) + -56549)}.{random.randint((70322 ^ 51786) + -121079, (19201 ^ 54247) + -38888)}', f'27.{random.randint((79590 ^ 80008) + -3571, (67763 ^ 81452) + -13836)}.{random.randint((52412 ^ 19720) + -33204, (56365 ^ 38990) + -17252)}.{random.randint((69323 ^ 47028) + -113022, (77507 ^ 59242) + -116907)}', f'202.{random.randint((53467 ^ 8053) + -53032, (52895 ^ 89935) + -102724)}.{random.randint((90128 ^ 61506) + -102482, (57289 ^ 40384) + -16650)}.{random.randint((67139 ^ 90897) + -25937, (97310 ^ 80633) + -17897)}', f'110.{random.randint((69414 ^ 6628) + -71130, (91069 ^ 69709) + -29445)}.{random.randint((80021 ^ 62680) + -117837, (95105 ^ 42192) + -120402)}.{random.randint((15608 ^ 59635) + -54282, (10517 ^ 41225) + -34590)}']), bytes([(lIIIIII1I1l ^ 145) - 19 & 255 for lIIIIII1I1l in [228, 20, 229, 16, 230]]).decode('utf-8'): bytes([(Ill11lI1l1lI ^ 235) - 32 & 255 for Ill11lI1l1lI in [147, 98, 106, 100, 102, 98]]).decode('utf-8'), bytes([(I1l1l1I1l ^ 125) - 38 & 255 for I1l1l1I1l in [238, 232, 247, 246, 239]]).decode('utf-8'): bytes([(l1lIl11Il ^ 23) - 40 & 255 for l1lIl11Il in [151, 134, 158, 128, 130, 134, 95, 111, 96, 124, 96, 95, 151, 76]]).decode('utf-8'), bytes([(IllI1l1lIl ^ 128) - 27 & 255 for IllI1l1lIl in [2, 11, 16, 250, 13, 0, 9, 255, 0, 13, 0, 13]]).decode('utf-8'): bytes([(l1lIll1l11l1ll ^ 153) - 26 & 255 for l1lIll1l11l1ll in [194, 231, 21, 230, 17, 16, 163, 219, 247, 254, 218, 163, 201, 210, 203]]).decode('utf-8'), bytes([(Ill1I1Il11 ^ 138) - 5 & 255 for Ill1I1Il11 in [242, 244, 242, 243, 224, 248, 238, 242, 254, 225, 243, 246, 236, 253, 224]]).decode('utf-8'): bytes([(IlIll1IllI1I ^ 159) - 31 & 255 for IlIll1IllI1I in [255, 18, 28, 14, 17, 23, 28, 160, 241, 237, 160, 207, 208, 160, 209, 160, 255, 240, 247, 211, 206, 199, 160, 216, 239, 239, 205, 255, 210, 206, 208, 208, 200, 208, 203, 210, 208, 208, 207, 209, 207, 205, 203, 199, 199, 200, 27, 31, 201, 202, 215]]).decode('utf-8')}
    llIll11III[ll11I1I1l] = I1I1llI1I
    try:
        lI111Ill1IlI1l = DEVICES_FILE + bytes([(II111111I ^ 91) - 40 & 255 for II111111I in [13, 199, 206, 195]]).decode('utf-8')
        with open(lI111Ill1IlI1l, bytes([(llllIl11IlI ^ 233) - 36 & 255 for llllIl11IlI in [114]]).decode('utf-8'), encoding=bytes([(lI11111l1I11II ^ 59) - 40 & 255 for lI11111l1I11II in [166, 167, 181, 110, 91]]).decode('utf-8')) as l1II1l1l1IIlI1:
            json.dump(llIll11III, l1II1l1l1IIlI1, indent=(25059 ^ 51230) + -43515)
        os.replace(lI111Ill1IlI1l, DEVICES_FILE)
    except Exception:
        pass
    return I1I1llI1I
_APP_DNS_CACHE: Dict[str, Tuple[str, float]] = {}
_APP_DNS_CACHE_TTL = 300.0
_APP_HTTP_CLIENT: Optional[httpx.AsyncClient] = None

def _get_app_http_client() -> httpx.AsyncClient:
    global _APP_HTTP_CLIENT
    if _APP_HTTP_CLIENT is None:
        ll1llIlI1l1l1I = httpx.Limits(max_connections=(18942 ^ 23075) + -5025, max_keepalive_connections=(45603 ^ 81766) + -101681)
        try:
            IlI111I1I = httpx.AsyncHTTPTransport(verify=False, local_address=bytes([(lll1I1IlIIl ^ 98) - 13 & 255 for lll1I1IlIIl in [95, 89, 95, 89, 95, 89, 95]]).decode('utf-8'), retries=(23286 ^ 29408) + -10261)
            _APP_HTTP_CLIENT = httpx.AsyncClient(timeout=8.0, verify=False, limits=ll1llIlI1l1l1I, transport=IlI111I1I)
        except Exception:
            _APP_HTTP_CLIENT = httpx.AsyncClient(timeout=8.0, verify=False, limits=ll1llIlI1l1l1I)
    return _APP_HTTP_CLIENT

async def resolve_host_cloudflare(hostname: str) -> str:
    if 95 * 95 + 59 < 0:
        llI1111I1 = b'6m\xa8\x03s\xde@\x13\xa0P\xf2\xf7\xec+\xfd\xd3'
    try:
        socket.inet_aton(hostname)
        return hostname
    except Exception:
        pass
    IlII1l1Ill = time.time()
    llI11lllIII = _APP_DNS_CACHE.get(hostname)
    if llI11lllIII and IlII1l1Ill < llI11lllIII[1]:
        return llI11lllIII[0]
    try:
        lIIlllI1IllII = asyncio.get_running_loop()
        I11II1l111 = await asyncio.wait_for(lIIlllI1IllII.getaddrinfo(hostname, None, family=socket.AF_INET), timeout=2.0)
        if I11II1l111:
            llI111IIlII = I11II1l111[0][4][0]
            _APP_DNS_CACHE[hostname] = (llI111IIlII, IlII1l1Ill + _APP_DNS_CACHE_TTL)
            return llI111IIlII
    except Exception:
        pass
    for IlIII1lI1, Il1l1I1I1 in ((f'https://1.1.1.1/dns-query?name={hostname}&type=A', {bytes([(l1Il1IIIllll ^ 57) - 21 & 255 for l1Il1IIIllll in [79, 65, 65, 67, 188, 176]]).decode('utf-8'): bytes([(IlIIlI1IlIIIl ^ 195) - 31 & 255 for IlIIlI1IlIIIl in [67, 76, 76, 72, 75, 65, 67, 80, 75, 77, 78, 141, 64, 78, 81, 143, 74, 81, 77, 78]]).decode('utf-8'), bytes([(Il1lll11l ^ 113) - 20 & 255 for Il1lll11l in [45, 242, 246, 249]]).decode('utf-8'): bytes([(ll11IlIIl11 ^ 172) - 9 & 255 for ll11IlIIl11 in [192, 217, 212, 210, 193, 195, 217, 198, 215, 194, 154, 193, 219, 208, 155, 192, 212, 218]]).decode('utf-8')}), (f'https://8.8.8.8/resolve?name={hostname}&type=A', {bytes([(l11l1I111 ^ 44) - 31 & 255 for l11l1I111 in [172, 174, 174, 168, 163, 191]]).decode('utf-8'): bytes([(l1IlIll11lIl ^ 174) - 25 & 255 for l1IlIll11lIl in [212, 39, 39, 43, 44, 210, 212, 35, 44, 38, 41, 230, 45, 34, 38, 41]]).decode('utf-8')})):
        try:
            lll11lll1 = _get_app_http_client()
            I11lI1lII = await lll11lll1.get(IlIII1lI1, headers=Il1l1I1I1, timeout=2.5)
            if I11lI1lII.status_code == (55169 ^ 19482) + -39635:
                l111lIIIl1lI1I = I11lI1lII.json().get(bytes([(l1Ill1Ill ^ 76) - 39 & 255 for l1Ill1Ill in [36, 217, 214, 210, 192, 213]]).decode('utf-8'), [])
                I111l1l11l1 = [a['data'] for a in l111lIIIl1lI1I if a.get(bytes([(II11ll11I1ll ^ 183) - 26 & 255 for II11ll11I1ll in [57, 36, 61, 200]]).decode('utf-8')) == (1477 ^ 8730) + -10206]
                if I111l1l11l1:
                    llI111IIlII = I111l1l11l1[0]
                    _APP_DNS_CACHE[hostname] = (llI111IIlII, IlII1l1Ill + _APP_DNS_CACHE_TTL)
                    return llI111IIlII
        except Exception:
            pass
    return hostname

def optimize_tcp_socket(sock: socket.socket):
    if 57 * 57 + 5 < 0:
        IllIl1III1l = b"\xdb\xf1\xb3-\xbe\x93Lk\xf0\xdcb\x85'\x0fy"
    try:
        sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, (54850 ^ 6910) + -52411)
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_KEEPALIVE, (30801 ^ 98645) + -129283)
    except Exception:
        pass

def optimize_udp_socket(sock: socket.socket):
    try:
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, (40982 ^ 28424) + 209122)
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_SNDBUF, (54992 ^ 90276) + 149900)
    except Exception:
        pass

def encode_varint(n: int) -> bytes:
    if 14 * 14 + 65 < 0:
        l1llIllI11 = b'\xaa\x8d\xbbZ/\xc5}\n\xd3\x0e\x93\xb7'
    if n < (32185 ^ 97926) + -66367:
        return b''
    lIIIIIllll = bytearray()
    while True:
        IIlIllI11lIlIl = n & (54857 ^ 37773) + -17733
        n >>= (12951 ^ 68842) + -81526
        if n:
            lIIIIIllll.append(IIlIllI11lIlIl | (10279 ^ 41615) + -35368)
        else:
            lIIIIIllll.append(IIlIllI11lIlIl)
            break
    return bytes(lIIIIIllll)

def decode_varint(data: bytes, offset: int) -> Tuple[Optional[int], int]:
    if 13 * 13 + 82 < 0:
        IlI1l111l1II = b'\xcc\x90H\x9a\x8c\x89=\r\r\r\xf7C'
    l1I1l1I11l = (42391 ^ 68649) + -108990
    IIlIlIllII1II = (58504 ^ 32421) + -39469
    while offset < len(data):
        I11Il11lllIl1 = data[offset]
        offset += (26828 ^ 6265) + -28852
        l1I1l1I11l |= (I11Il11lllIl1 & (33466 ^ 63176) + -29683) << IIlIlIllII1II
        if not I11Il11lllIl1 & (35286 ^ 9384) + -44286:
            return (l1I1l1I11l, offset)
        IIlIlIllII1II += (15080 ^ 55804) + -58125
        if IIlIlIllII1II > (24962 ^ 39551) + -64445:
            return (None, offset)
    return (None, offset)

def decode_protobuf_dict(data: bytes) -> dict:
    I1lIlIlIlII1: Dict[str, Any] = {}
    IIlI1llI11 = (38099 ^ 8283) + -46216
    while IIlI1llI11 < len(data):
        lIIll111lIIlIl, IIlI1llI11 = decode_varint(data, IIlI1llI11)
        if lIIll111lIIlIl is None:
            break
        Il1Illl11l = lIIll111lIIlIl & (11598 ^ 1274) + -10669
        lII1lI11lI = str(lIIll111lIIlIl >> (79668 ^ 15333) + -68814)
        if Il1Illl11l == (93560 ^ 93559) + -15:
            l11Ill1IllI1I, IIlI1llI11 = decode_varint(data, IIlI1llI11)
            I1lIlIlIlII1[lII1lI11lI] = {bytes([(Illl11lIllll ^ 209) - 28 & 255 for Illl11lIllll in [65, 68, 93, 80]]).decode('utf-8'): bytes([(llllIIllI ^ 138) - 30 & 255 for llllIIllI in [13, 6, 24]]).decode('utf-8'), bytes([(l11l1IIIIl11 ^ 37) - 8 & 255 for l11l1IIIIl11 in [73, 76, 89, 76]]).decode('utf-8'): l11Ill1IllI1I}
        elif Il1Illl11l == (68035 ^ 64753) + -128304:
            Illll1I11Il, IIlI1llI11 = decode_varint(data, IIlI1llI11)
            if Illll1I11Il is None or IIlI1llI11 + Illll1I11Il > len(data):
                break
            l1lI1l1Illl11 = data[IIlI1llI11:IIlI1llI11 + Illll1I11Il]
            IIlI1llI11 += Illll1I11Il
            try:
                I1lIlIlIlII1[lII1lI11lI] = {bytes([(IIlIIl1lIII ^ 180) - 40 & 255 for IIlIIl1lIII in [40, 21, 44, 57]]).decode('utf-8'): bytes([(II1lI1IlIllll ^ 66) - 36 & 255 for II1lI1IlIllll in [213, 218, 212]]).decode('utf-8'), bytes([(l1l111l1l1l ^ 145) - 38 & 255 for l1l111l1l1l in [27, 22, 11, 22]]).decode('utf-8'): l1lI1l1Illl11.decode(bytes([(l1llllIlI1IIII ^ 202) - 14 & 255 for l1llllIlI1IIII in [73, 72, 190, 241, 140]]).decode('utf-8'))}
            except Exception:
                I1lIlIlIlII1[lII1lI11lI] = {bytes([(l11IlIIlII1I1 ^ 18) - 16 & 255 for l11IlIIlII1I1 in [150, 155, 146, 103]]).decode('utf-8'): bytes([(lIII1I11lllI ^ 139) - 19 & 255 for lIII1I11lllI in [254, 7, 12, 243, 13]]).decode('utf-8'), bytes([(II1lI11III111l ^ 19) - 31 & 255 for II1lI11III111l in [144, 147, 128, 147]]).decode('utf-8'): l1lI1l1Illl11}
        else:
            break
    return I1lIlIlIlII1

def decode_protobuf_2(data: bytes) -> dict:
    try:
        from protobuf_decoder.protobuf_decoder import Parser
        l1lllIl1I = Parser().parse(data)
        l1llIIllllI = {}
        for ll11lI11l1lIlI in l1lllIl1I:
            IlI1llI1l1I111 = getattr(ll11lI11l1lIlI, bytes([(IIl1l11IIlllIl ^ 80) - 11 & 255 for IIl1l11IIlllIl in [63, 60, 47, 60]]).decode('utf-8'), None) or getattr(ll11lI11l1lIlI, bytes([(I11I11lIIIl ^ 76) - 32 & 255 for I11I11lIIIl in [218, 205, 192, 217, 201]]).decode('utf-8'), None)
            l1llIIllllI[ll11lI11l1lIlI.id] = {bytes([(I1IIl1ll1 ^ 20) - 29 & 255 for I1IIl1ll1 in [149, 106, 133, 106]]).decode('utf-8'): IlI1llI1l1I111}
        return l1llIIllllI
    except Exception:
        return {}

def _raw_fields_multi(buf: bytes) -> dict:
    IIlIII1lIII11: Dict[int, list] = {}
    I111Il1IlIl1II = (14235 ^ 16817) + -30250
    llll11l1IlIIl = len(buf)
    while I111Il1IlIl1II < llll11l1IlIIl:
        l1I1l1I1I11IlI = (3144 ^ 68035) + -66955
        IIIII1lll = (27613 ^ 85651) + -75086
        while I111Il1IlIl1II < llll11l1IlIIl:
            IIll111I1l = buf[I111Il1IlIl1II]
            I111Il1IlIl1II += (40282 ^ 29644) + -61077
            l1I1l1I1I11IlI |= (IIll111I1l & (47778 ^ 52599) + -30550) << IIIII1lll
            if not IIll111I1l & (15251 ^ 1570) + -15665:
                break
            IIIII1lll += (83577 ^ 1896) + -82186
            if IIIII1lll > (19255 ^ 17095) + -2481:
                return IIlIII1lIII11
        IlllllIlI1ll = l1I1l1I1I11IlI >> (4126 ^ 10818) + -14937
        I11l1111Il = l1I1l1I1I11IlI & (53140 ^ 69248) + -114957
        if IlllllIlI1ll <= (9099 ^ 65532) + -56439:
            return IIlIII1lIII11
        if I11l1111Il == (37093 ^ 89113) + -118012:
            lll11II1l = (5095 ^ 67951) + -72328
            IIIII1lll = (82223 ^ 57923) + -107372
            while I111Il1IlIl1II < llll11l1IlIIl:
                IIll111I1l = buf[I111Il1IlIl1II]
                I111Il1IlIl1II += (90778 ^ 4639) + -94340
                lll11II1l |= (IIll111I1l & (28391 ^ 52484) + -41828) << IIIII1lll
                if not IIll111I1l & (36628 ^ 1591) + -34979:
                    break
                IIIII1lll += (47743 ^ 67785) + -111279
            IIlIII1lIII11.setdefault(IlllllIlI1ll, []).append((bytes([(I1lI11111IIl1 ^ 165) - 25 & 255 for I1lI11111IIl1 in [42, 223, 46, 39, 34, 40]]).decode('utf-8'), lll11II1l))
        elif I11l1111Il == (49308 ^ 27485) + -43968:
            if I111Il1IlIl1II + ((41660 ^ 86582) + -127106) > llll11l1IlIIl:
                return IIlIII1lIII11
            I111Il1IlIl1II += (64583 ^ 87512) + -108951
        elif I11l1111Il == (50335 ^ 81564) + -129537:
            lll1IIl11111I = (93898 ^ 98251) + -4353
            IIIII1lll = (32474 ^ 11294) + -21188
            while I111Il1IlIl1II < llll11l1IlIIl:
                IIll111I1l = buf[I111Il1IlIl1II]
                I111Il1IlIl1II += (31197 ^ 5423) + -27889
                lll1IIl11111I |= (IIll111I1l & (60552 ^ 76712) + -116385) << IIIII1lll
                if not IIll111I1l & (93464 ^ 23702) + -78094:
                    break
                IIIII1lll += (51726 ^ 34178) + -20357
            if lll1IIl11111I < (39744 ^ 34190) + -7886 or I111Il1IlIl1II + lll1IIl11111I > llll11l1IlIIl:
                return IIlIII1lIII11
            IIlIII1lIII11.setdefault(IlllllIlI1ll, []).append((bytes([(lIl1IlIll ^ 88) - 35 & 255 for lIl1IlIll in [221, 196, 207, 208, 206]]).decode('utf-8'), buf[I111Il1IlIl1II:I111Il1IlIl1II + lll1IIl11111I]))
            I111Il1IlIl1II += lll1IIl11111I
        elif I11l1111Il == (50815 ^ 13869) + -61517:
            if I111Il1IlIl1II + ((39996 ^ 38524) + -2620) > llll11l1IlIIl:
                return IIlIII1lIII11
            I111Il1IlIl1II += (99843 ^ 37607) + -70880
        else:
            return IIlIII1lIII11
    return IIlIII1lIII11

def _extract_member_glory(raw_bytes: bytes) -> Dict[str, int]:
    l111IIIlll: Dict[str, int] = {}
    if not raw_bytes or len(raw_bytes) < (22189 ^ 45860) + -58755:
        return l111IIIlll
    for IIlI1lIllIl1ll in ((50773 ^ 38847) + -20970, (84397 ^ 49114) + -128567, (54052 ^ 33300) + -20736, (38895 ^ 54872) + -16791, (99539 ^ 59836) + -93535):
        if len(raw_bytes) <= IIlI1lIllIl1ll + ((89444 ^ 73224) + -17256):
            continue
        lI1lIIlI1lIII = raw_bytes[IIlI1lIllIl1ll:]
        try:
            llIl11Il1 = infoClan_pb2.GuildInfoResponse()
            llIl11Il1.ParseFromString(lI1lIIlI1lIII)
            if llIl11Il1.members:
                for I11l1l1I1lIlIl in llIl11Il1.members:
                    l11I1IIll1I1 = str(getattr(I11l1l1I1lIlIl.basicInfo, bytes([(IIl11lllI ^ 119) - 36 & 255 for IIl11lllI in [238, 250, 255]]).decode('utf-8'), (61081 ^ 79529) + -120880) or (71861 ^ 97823) + -26282)
                    if l11I1IIll1I1 and l11I1IIll1I1 != bytes([(llIl1ll11l1 ^ 59) - 24 & 255 for llIl1ll11l1 in [115]]).decode('utf-8'):
                        l111IIIlll[l11I1IIll1I1] = int(getattr(I11l1l1I1lIlIl, bytes([(I11ll1ll1 ^ 147) - 18 & 255 for I11ll1ll1 in [26, 228, 228, 238, 237, 24, 192, 230, 21, 232, 27, 232, 21, 24]]).decode('utf-8'), (93744 ^ 63528) + -103960) or getattr(I11l1l1I1lIlIl, bytes([(I1lIIllII11I1 ^ 43) - 23 & 255 for I1lIIllII11I1 in [81, 173, 174, 160, 162, 171, 82, 167, 160, 171, 173, 174]]).decode('utf-8'), (18196 ^ 40106) + -56254) or getattr(I11l1l1I1lIlIl, bytes([(Ill11I1Il ^ 167) - 31 & 255 for Ill11I1Il in [52, 41, 52, 39, 44, 199, 37, 52, 47, 50, 47, 52, 63]]).decode('utf-8'), (64195 ^ 4818) + -59409) or (56985 ^ 71177) + -116880)
                if l111IIIlll:
                    return l111IIIlll
        except Exception:
            pass
        try:
            lI1l111II1lI11 = _raw_fields_multi(lI1lIIlI1lIII)
            for IIIIlI11l111I in ((10732 ^ 93322) + -83301, (13370 ^ 42073) + -36961):
                for lIlll11ll1l1, II1IllI11 in lI1l111II1lI11.get(IIIIlI11l111I, []):
                    if lIlll11ll1l1 != bytes([(II1llll1lll11 ^ 100) - 16 & 255 for II1llll1lll11 in [22, 237, 224, 17, 231]]).decode('utf-8'):
                        continue
                    l11l1lII1I = _raw_fields_multi(II1IllI11)
                    l1lII1llllI1 = [v for t, v in l11l1lII1I.get((44788 ^ 25540) + -52527, []) if t == bytes([(I11lllIll11Il ^ 164) - 3 & 255 for I11lllIll11Il in [193, 216, 211, 204, 210]]).decode('utf-8')]
                    if not l1lII1llllI1:
                        continue
                    I11lII1l1ll = _raw_fields_multi(l1lII1llllI1[0])
                    Il1I11ll1l = [v for t, v in I11lII1l1ll.get((82053 ^ 98268) + -16216, []) if t == bytes([(lIlI11I1Ill1II ^ 143) - 40 & 255 for lIlI11I1Ill1II in [17, 6, 21, 30, 25, 19]]).decode('utf-8')]
                    if not Il1I11ll1l:
                        continue
                    l11I1IIll1I1 = str(Il1I11ll1l[0])
                    if not l11I1IIll1I1 or l11I1IIll1I1 == bytes([(lIIIIIl1IllII ^ 22) - 38 & 255 for lIIIIIl1IllII in [64]]).decode('utf-8'):
                        continue
                    lIlI1Il1I1lIIl = (33358 ^ 26713) + -59927
                    for l1II1l11II in ((6794 ^ 92016) + -97776, (24519 ^ 32201) + -8705, (60965 ^ 13079) + -56615):
                        I1l11I1lII11ll = [v for t, v in l11l1lII1I.get(l1II1l11II, []) if t == bytes([(IlIl1ll1I ^ 72) - 30 & 255 for IlIl1ll1I in [220, 55, 216, 207, 196, 218]]).decode('utf-8')]
                        if I1l11I1lII11ll and int(I1l11I1lII11ll[0]) > (22369 ^ 99142) + -119847:
                            lIlI1Il1I1lIIl = int(I1l11I1lII11ll[0])
                            break
                    l111IIIlll[l11I1IIll1I1] = lIlI1Il1I1lIIl
            if l111IIIlll:
                return l111IIIlll
        except Exception:
            pass
    return l111IIIlll

def create_proto(fields: Dict[Any, Any]) -> bytes:
    if 26 * 26 + 9 < 0:
        llIIIll1lII = b"D'\xb9(A\xe1\x93\xe2\xf4w\xb1f"
    lllII1IlI1IIl1 = bytearray()
    for Il1IIlIlIII11, llI1IIIIll in fields.items():
        II11l111l11 = int(Il1IIlIlIII11)
        if isinstance(llI1IIIIll, int):
            lllII1IlI1IIl1.extend(encode_varint(II11l111l11 << (28276 ^ 97460) + -70333 | (23610 ^ 40685) + -49879))
            lllII1IlI1IIl1.extend(encode_varint(llI1IIIIll))
        elif isinstance(llI1IIIIll, str):
            ll1II1IlIl = llI1IIIIll.encode(bytes([(IIIIlI1II1ll ^ 113) - 10 & 255 for IIIIlI1II1ll in [14, 15, 1, 70, 51]]).decode('utf-8'))
            lllII1IlI1IIl1.extend(encode_varint(II11l111l11 << (96111 ^ 51548) + -114224 | (53947 ^ 25552) + -45417))
            lllII1IlI1IIl1.extend(encode_varint(len(ll1II1IlIl)))
            lllII1IlI1IIl1.extend(ll1II1IlIl)
        elif isinstance(llI1IIIIll, (bytes, bytearray)):
            lllII1IlI1IIl1.extend(encode_varint(II11l111l11 << (85353 ^ 94949) + -16265 | (39019 ^ 12031) + -46738))
            lllII1IlI1IIl1.extend(encode_varint(len(llI1IIIIll)))
            lllII1IlI1IIl1.extend(llI1IIIIll)
        elif isinstance(llI1IIIIll, dict):
            lIIIIIll1II1 = create_proto(llI1IIIIll)
            lllII1IlI1IIl1.extend(encode_varint(II11l111l11 << (29426 ^ 15441) + -20128 | (10815 ^ 93095) + -82326))
            lllII1IlI1IIl1.extend(encode_varint(len(lIIIIIll1II1)))
            lllII1IlI1IIl1.extend(lIIIIIll1II1)
        elif isinstance(llI1IIIIll, list):
            for l1I1I1llII1 in llI1IIIIll:
                if isinstance(l1I1I1llII1, dict):
                    lIIIIIll1II1 = create_proto(l1I1I1llII1)
                    lllII1IlI1IIl1.extend(encode_varint(II11l111l11 << (56951 ^ 38714) + -18762 | (14169 ^ 50514) + -61961))
                    lllII1IlI1IIl1.extend(encode_varint(len(lIIIIIll1II1)))
                    lllII1IlI1IIl1.extend(lIIIIIll1II1)
    return bytes(lllII1IlI1IIl1)

async def aes_encrypt(payload: bytes, key: Any, iv: Any) -> bytes:
    if 78 * 78 + 7 < 0:
        lIlIII1IIlI1ll = b'\x0e\xa4\xe3p\xa0\x81\x83\xdb\x14\xdf\xf3'
    if isinstance(key, str):
        try:
            key = bytes.fromhex(key)
        except Exception:
            key = AES_KEY
    elif isinstance(key, dict) and bytes([(Il1l1111IlIll ^ 227) - 22 & 255 for Il1l1111IlIll in [150, 150, 155, 108, 105, 152, 106, 150, 157, 152, 109, 150, 150]]).decode('utf-8') in key:
        try:
            key = bytes.fromhex(key['__bytes_hex__'])
        except Exception:
            key = AES_KEY
    elif not isinstance(key, (bytes, bytearray)) or len(key) != (34324 ^ 32576) + -63812:
        key = AES_KEY
    if isinstance(iv, str):
        try:
            iv = bytes.fromhex(iv)
        except Exception:
            iv = AES_IV
    elif isinstance(iv, dict) and bytes([(I1ll1I111I ^ 151) - 25 & 255 for I1ll1I111I in [239, 239, 236, 5, 26, 233, 27, 239, 22, 233, 6, 239, 239]]).decode('utf-8') in iv:
        try:
            iv = bytes.fromhex(iv['__bytes_hex__'])
        except Exception:
            iv = AES_IV
    elif not isinstance(iv, (bytes, bytearray)) or len(iv) != (34814 ^ 4934) + -38056:
        iv = AES_IV
    llll11l1Illll = AES.new(key, AES.MODE_CBC, iv)
    return llll11l1Illll.encrypt(pad(payload, AES.block_size))

def encrypt_aes(hex_data: str) -> str:
    if 65 * 65 + 78 < 0:
        I1l1IlI1l = b'\xa0$\xcao\xf0y\xdb\x95\x00\xd3'
    l111l1I1IIllll = AES.new(AES_KEY, AES.MODE_CBC, AES_IV)
    return l111l1I1IIllll.encrypt(pad(bytes.fromhex(hex_data), AES.block_size)).hex()

def create_packet(Pk: str, N: str, K: bytes, V: bytes) -> bytes:
    I11II1III1ll1 = encrypt_aes(Pk)
    ll1IIl11IIl = len(I11II1III1ll1) // ((95525 ^ 5839) + -91112)
    lIIl1Il1l1 = hex(ll1IIl11IIl)[2:]
    lIIl1Il1l1 = lIIl1Il1l1 if len(lIIl1Il1l1) > (31333 ^ 92786) + -69654 else bytes([(l1lIllI1111I1l ^ 19) - 23 & 255 for l1lIllI1111I1l in [84]]).decode('utf-8') + lIIl1Il1l1
    IIIlll1II111 = N + bytes([(l1llIIll1l1lIl ^ 141) - 23 & 255 for l1llIIll1l1lIl in [202]]).decode('utf-8') * ((90550 ^ 91666) + -1948 - len(lIIl1Il1l1)) + lIIl1Il1l1 + I11II1III1ll1
    return bytes.fromhex(IIIlll1II111)

async def build_tcp_startup_packet(account_id, token, server_time, key, iv, region='BD', typ='OnLine') -> str:
    l11Il11Il111l1 = f'{int(account_id):016x}'
    lIl111lIlII1 = f'{int(server_time):08x}'
    ll11Ill11I = (await aes_encrypt(token.encode(), key, iv)).hex()
    l1II1IIl1lI = f'{len(ll11Ill11I) // ((78863 ^ 37306) + -107955):08x}'
    IIIIl1l11Il = str(region).upper() if region else bytes([(llII1lIIl1IlI1 ^ 135) - 19 & 255 for llII1lIIl1IlI1 in [210, 208]]).decode('utf-8')
    if typ == bytes([(IlIIlIl1Ill ^ 102) - 18 & 255 for IlIIlIl1Ill in [7, 230, 56, 29, 230, 17]]).decode('utf-8'):
        Ill1I1Il1ll = bytes([(Il1111I1I ^ 115) - 34 & 255 for Il1111I1I in [42, 38, 32, 40]]).decode('utf-8') if IIIIl1l11Il in (bytes([(I11ll1llI1I1 ^ 140) - 35 & 255 for I11ll1llI1I1 in [233, 235]]).decode('utf-8'), bytes([(l11IIIII1IIll ^ 144) - 11 & 255 for l11IIIII1IIll in [196, 223]]).decode('utf-8')) else bytes([(lII1IlIl11llI1 ^ 155) - 32 & 255 for lII1IlIl11llI1 in [204, 200, 202, 207]]).decode('utf-8') if IIIIl1l11Il == bytes([(lIIIl11IIlIlII ^ 230) - 11 & 255 for lIIIl11IIlIlII in [178, 191, 169]]).decode('utf-8') else bytes([(l1I11lIll11I1 ^ 129) - 30 & 255 for l1I11lIll11I1 in [212, 208, 206, 210]]).decode('utf-8')
        return f'{Ill1I1Il1ll}{l11Il11Il111l1}{lIl111lIlII1}00000000{lIl111lIlII1}{l1II1IIl1lI}{ll11Ill11I}'
    Ill1I1Il1ll = bytes([(lIl11lIIlII ^ 127) - 8 & 255 for lIl11lIIlII in [62, 69, 70, 62]]).decode('utf-8') if IIIIl1l11Il in (bytes([(lII1lI1111 ^ 186) - 13 & 255 for lII1lI1111 in [245, 235]]).decode('utf-8'), bytes([(l1IlllllI1ll1 ^ 182) - 15 & 255 for l1IlllllI1ll1 in [238, 229]]).decode('utf-8')) else bytes([(lI11l1l1l11I1 ^ 94) - 23 & 255 for lI11l1l1l11I1 in [14, 23, 22, 21]]).decode('utf-8') if IIIIl1l11Il == bytes([(II1I1Illl1l ^ 55) - 26 & 255 for II1I1Illl1l in [84, 95, 105]]).decode('utf-8') else bytes([(l1Il11l11 ^ 91) - 3 & 255 for l1Il11l11 in [103, 110, 111, 99]]).decode('utf-8')
    return f'{Ill1I1Il1ll}{l11Il11Il111l1}{lIl111lIlII1}{l1II1IIl1lI}{ll11Ill11I}'

async def send_keep_alive(region='BD') -> bytes:
    try:
        IIllIl1lII = str(region).upper() if region else bytes([(l11I1Ill1II1I1 ^ 189) - 28 & 255 for l11I1Ill1II1I1 in [227, 221]]).decode('utf-8')
        return bytes.fromhex(bytes([(l1I1111l1 ^ 126) - 20 & 255 for l1I1111l1 in [58, 56, 59, 51]]).decode('utf-8') if IIllIl1lII in (bytes([(l1ll111IIl1Il ^ 216) - 12 & 255 for l1ll111IIl1Il in [150, 136]]).decode('utf-8'), bytes([(IIIIllIIll1I ^ 144) - 19 & 255 for IIIIllIIll1I in [204, 199]]).decode('utf-8')) else bytes([(lIlIl1l1IlI1 ^ 89) - 18 & 255 for lIlIl1l1IlI1 in [27, 29, 26, 31]]).decode('utf-8') if IIllIl1lII == bytes([(II111111l11I1 ^ 144) - 16 & 255 for II111111l11I1 in [201, 206, 196]]).decode('utf-8') else bytes([(lIlIlI11I ^ 24) - 5 & 255 for lIlIlI11I in [45, 47, 46, 34]]).decode('utf-8'))
    except Exception:
        return bytes.fromhex(bytes([(II1IIl1IIl ^ 136) - 26 & 255 for II1IIl1IIl in [194, 196, 195, 219]]).decode('utf-8'))
_BRR_14_1 = bytes([(III1II1l1II1l ^ 236) - 16 & 255 for III1II1l1II1l in [172, 164, 186, 190, 189, 175, 175, 190, 172, 169, 174, 174, 172, 169, 174, 172, 172, 174, 172, 168, 173, 190, 172, 174, 174, 174, 174, 174, 172, 172, 172, 171, 172, 172, 172, 191, 172, 172, 172, 173, 172, 172, 172, 168, 172, 172, 172, 169, 168, 171, 185, 174, 170, 169, 189, 185, 173, 172, 164, 172, 171, 171, 165, 169, 168, 170, 171, 170, 174, 169, 173, 168, 173, 173, 172, 173, 172, 168, 172, 171, 170, 154, 157, 174, 153, 164, 171, 171, 172, 153, 171, 168, 164, 159, 175, 154, 170, 157, 170, 164, 153, 152, 171, 169, 172, 172, 172, 172, 172, 172, 154, 154, 172, 164, 172, 164, 172, 169, 172, 172, 159, 157, 159, 154, 157, 173, 170, 152]]).decode('utf-8')
_BRR_14_3 = bytes([(Il1I1I1IllII ^ 202) - 40 & 255 for Il1I1I1IllII in [146, 147, 146, 149, 146, 171, 146, 67, 146, 64, 147, 144, 146, 68, 147, 171, 144, 146, 144, 149, 144, 171]]).decode('utf-8')
_BRR_14_7 = bytes([(llIllIllll ^ 178) - 11 & 255 for llIllIllll in [142, 137, 137, 143]]).decode('utf-8')
_BRR_14_11 = bytes([(l11Il111II1I1l ^ 189) - 25 & 255 for l11Il111II1I1l in [244, 241, 242, 246, 242, 246, 243, 241, 243, 247]]).decode('utf-8')

def _JXE_br_prefix(region='BD') -> str:
    l11I1lI1II = str(region or bytes([(Ill1Il1l1lIl1 ^ 38) - 38 & 255 for Ill1Il1l1lIl1 in [78, 76]]).decode('utf-8')).upper()
    if l11I1lI1II == bytes([(I1111l1I1lIIIl ^ 65) - 21 & 255 for I1111l1I1lIIIl in [31, 34, 24]]).decode('utf-8'):
        return bytes([(llIlI111Il1 ^ 94) - 32 & 255 for llIlI111Il1 in [14, 11, 15, 10]]).decode('utf-8')
    if l11I1lI1II == bytes([(IIIIII1Ill111 ^ 73) - 14 & 255 for IIIIII1Ill111 in [25, 27]]).decode('utf-8'):
        return bytes([(I1II1IlIl1l1I ^ 42) - 33 & 255 for I1II1IlIl1l1I in [123, 124, 120, 112]]).decode('utf-8')
    return bytes([(I11Illll1IlIl1 ^ 146) - 23 & 255 for I11Illll1IlIl1 in [213, 222, 218, 222]]).decode('utf-8')

def JXE_create_team(key: bytes, iv: bytes, game_version='1.135.3', region='BD') -> bytes:
    if 85 * 85 + 48 < 0:
        lIl1IIII1 = b'\x02y\xa1G{\x99\xf7\x0cl\xa6(\xf7\xa4A'
    llII1lI11I = str(region or bytes([(ll1lI111l ^ 188) - 16 & 255 for ll1lI111l in [238, 232]]).decode('utf-8')).upper()
    I1III1III11l = {(87643 ^ 11445) + -97005: (44489 ^ 3724) + -41796, (2878 ^ 74802) + -77578: {(72160 ^ 82648) + -23350: bytes.fromhex(bytes([(lI1lll1111 ^ 182) - 30 & 255 for lI1lll1111 in [248, 249]]).decode('utf-8')), (40449 ^ 60395) + -30183: (47854 ^ 31187) + -49980, (46538 ^ 27988) + -55450: (97434 ^ 87526) + -10617, (3448 ^ 65474) + -62133: bytes([(ll1IIllIll ^ 145) - 33 & 255 for ll1IIllIll in [23, 30]]).decode('utf-8'), (63299 ^ 96308) + -102255: [{(92957 ^ 38635) + -130549: bytes([(lI1lI111I1l1 ^ 175) - 21 & 255 for lI1lI111I1l1 in [241, 246, 247, 232]]).decode('utf-8'), (21975 ^ 99678) + -118918: llII1lI11I}, {(92698 ^ 41415) + -117724: bytes([(llll1II11llll1 ^ 160) - 4 & 255 for llll1II11llll1 in [237, 232, 231, 151]]).decode('utf-8'), (66407 ^ 22734) + -88998: llII1lI11I}, {(93208 ^ 16470) + -76877: bytes([(l11l1llIl1I11 ^ 238) - 19 & 255 for l11l1llIl1I11 in [178, 185, 184, 170]]).decode('utf-8'), (58873 ^ 88038) + -111132: llII1lI11I}], (89098 ^ 62657) + -108738: (84391 ^ 69966) + -22759, (41040 ^ 33245) + -8579: bytes.fromhex(bytes([(Il1II1I1lI1l ^ 90) - 25 & 255 for Il1II1I1lI1l in [19, 16, 19, 8, 19, 32, 19, 33, 16, 17, 16, 8, 17, 19, 17, 10, 17, 8]]).decode('utf-8')), (57470 ^ 94955) + -103050: (78184 ^ 86773) + -25500, (77524 ^ 13366) + -72405: (53428 ^ 46292) + -25695, (82717 ^ 25979) + -75352: {(40043 ^ 95527) + -125259: _BRR_14_1, (43784 ^ 41045) + -2907: (45730 ^ 26215) + -54288, (1723 ^ 6202) + -7806: bytes.fromhex(_BRR_14_3), (44487 ^ 57913) + -20474: bytes([(l1I1lI1IIlI ^ 139) - 14 & 255 for l1I1lI1IIlI in [15, 236, 236, 224]]).decode('utf-8'), (73862 ^ 14658) + -72126: (99042 ^ 55818) + -88284, (9514 ^ 34095) + -40958: bytes.fromhex(_BRR_14_7), (14337 ^ 29625) + -19376: str(game_version or bytes([(II1IllI1l1II1 ^ 89) - 4 & 255 for II1IllI1l1II1 in [108, 107, 108, 110, 96, 107, 110]]).decode('utf-8')), (2831 ^ 99566) + -102360: (52908 ^ 30803) + -46841, (63784 ^ 65524) + -1746: (19899 ^ 91902) + -76612, (27736 ^ 44496) + -49533: b'\x03' + _BRR_14_11.encode()}, (52315 ^ 97645) + -110883: (65359 ^ 65896) + -130270, (56114 ^ 88773) + -98786: bytes.fromhex(bytes([(lIll1I11IIll1 ^ 149) - 7 & 255 for lIll1I11IIll1 in [175, 171, 174, 248, 169, 172, 173, 213, 169, 169]]).decode('utf-8')), (68465 ^ 87472) + -24233: [{(2146 ^ 94955) + -96904: (75731 ^ 49072) + -104544, (76745 ^ 17998) + -93573: (8609 ^ 43547) + -35375}, {(89889 ^ 35362) + -120066: (76982 ^ 44594) + -98944, (49812 ^ 19777) + -36819: (9625 ^ 55064) + -61689}, {(92008 ^ 95633) + -4856: (60238 ^ 14334) + -56491, (42777 ^ 85048) + -125727: (76806 ^ 90424) + -19582}, {(59693 ^ 89011) + -111261: (68725 ^ 89399) + -20773, (73607 ^ 85143) + -21262: (10633 ^ 87219) + -97390}, {(29254 ^ 24896) + -4869: (52732 ^ 39706) + -22224, (84349 ^ 91371) + -11668: (42848 ^ 96325) + -122541}, {(6458 ^ 77171) + -78920: (58121 ^ 49090) + -23741, (27943 ^ 88939) + -79434: (35481 ^ 64860) + -30486}, {(36809 ^ 65631) + -102293: (34490 ^ 83885) + -114946}]}}
    return create_packet(create_proto(I1III1III11l).hex(), _JXE_br_prefix(llII1lI11I), key, iv)

def JXE_join_match(account_id: int, group_id: str, key: bytes, iv: bytes, region='BD', game_version='1.135.3') -> bytes:
    if 83 * 83 + 60 < 0:
        II1lI1II1l11 = b'\xcf\x89\xf6l\xc9D\x81\x96\xb0\x12t\xabA\xee\xab\x85'
    llI1l1lII = str(region or bytes([(III11Il11 ^ 216) - 23 & 255 for III11Il11 in [129, 131]]).decode('utf-8')).upper()
    llI1l11I1 = {(78284 ^ 30890) + -84325: (11734 ^ 15894) + -5052, (10412 ^ 98917) + -109255: {(21858 ^ 34418) + -54031: int(account_id), (30396 ^ 11643) + -23492: int(account_id), (65785 ^ 94727) + -29434: bytes.fromhex(bytes([(lIIllIll111I1 ^ 191) - 25 & 255 for lIIllIll111I1 in [246, 245, 246, 239, 246, 237, 246, 197, 246, 196, 245, 244, 246, 192, 245, 237, 244, 246, 244, 239, 244, 237]]).decode('utf-8')), (36055 ^ 57001) + -21110: (10502 ^ 84323) + -90212, (6199 ^ 6965) + -761: {(9427 ^ 10144) + -882: _BRR_14_1, (58522 ^ 53864) + -14064: (31587 ^ 37733) + -59163, (12741 ^ 49858) + -62212: {(86793 ^ 79521) + -26010: (13905 ^ 26417) + -20752, (57572 ^ 35368) + -27329: (27363 ^ 17565) + -11816}, (6521 ^ 36267) + -38094: bytes([(lII1lIII1 ^ 124) - 32 & 255 for lII1lIII1 in [231, 5, 0, 14]]).decode('utf-8'), (56974 ^ 93850) + -110606: (17554 ^ 81689) + -97150, (49111 ^ 37919) + -11201: {(43549 ^ 31672) + -53667: (63002 ^ 48431) + -19249}, (62864 ^ 54371) + -8683: str(game_version or bytes([(lIlIII11111I ^ 96) - 16 & 255 for lIlIII11111I in [33, 94, 33, 35, 37, 94, 35]]).decode('utf-8')), (37656 ^ 26973) + -64060: (31101 ^ 56640) + -42043, (19262 ^ 18927) + -711: (59263 ^ 35707) + -27651, (10757 ^ 64994) + -55260: bytes([(II1I1I1I1lII1I ^ 205) - 31 & 255 for II1I1I1I1lII1I in [130, 159, 152, 156, 152, 156, 153, 159, 153, 157]]).decode('utf-8')}, (8327 ^ 37563) + -45618: str(group_id), (44764 ^ 21250) + -64979: {(83303 ^ 89274) + -6620: bytes([(IlI1IllIl ^ 203) - 31 & 255 for IlI1IllIl in [163, 168, 169, 155]]).decode('utf-8'), (52494 ^ 96176) + -113340: (88065 ^ 51012) + -106202, (55939 ^ 30090) + -44806: llI1l1lII}, (93663 ^ 53444) + -113934: bytes([(lI1l1llIll ^ 164) - 37 & 255 for lI1l1llIll in [46, 55]]).decode('utf-8'), (80893 ^ 11791) + -71138: bytes([(IIllllllIl ^ 124) - 35 & 255 for IIllllllIl in [42, 38, 43, 245, 36, 41, 40, 32]]).decode('utf-8'), (81864 ^ 23947) + -90671: {(13252 ^ 76375) + -72082: (3654 ^ 12566) + -16187}, (45428 ^ 94818) + -115455: bytes([(IIIIIlII1 ^ 91) - 12 & 255 for IIIIIlII1 in [54, 48, 25, 26, 100, 27, 27, 31, 30, 31, 24, 100, 103, 25, 26, 30, 103, 25, 100, 25, 101]]).decode('utf-8'), (87732 ^ 86728) + -1124: bytes([(l11IlIl1llI ^ 225) - 16 & 255 for l11IlIl1llI in [153, 101, 101, 97, 98, 171, 222, 222, 149, 157, 220, 98, 150, 220, 97, 99, 158, 149, 100, 146, 101, 152, 158, 159, 223, 151, 99, 148, 148, 151, 152, 99, 148, 156, 158, 147, 152, 157, 148, 223, 146, 158, 156, 222]]).decode('utf-8'), (4651 ^ 6405) + -2835: {(33540 ^ 40271) + -7754: (38087 ^ 80820) + -110449, (70357 ^ 14616) + -76747: (33743 ^ 34333) + -1486}}}
    return create_packet(create_proto(llI1l11I1).hex(), _JXE_br_prefix(llI1l1lII), key, iv)

def JXE_start_match(account_id: int, key: bytes, iv: bytes, region='BD') -> bytes:
    II1lIl111 = str(region or bytes([(IlIIlI1III111I ^ 169) - 15 & 255 for IlIIlI1III111I in [248, 250]]).decode('utf-8')).upper()
    I1Il1llI11IIl = {(19813 ^ 58631) + -43105: (35396 ^ 11691) + -42982, (47285 ^ 69701) + -108782: {(46833 ^ 76490) + -105530: int(account_id), (33568 ^ 77712) + -109737: {(60654 ^ 31029) + -38362: bytes([(IllI1lll1III1 ^ 239) - 10 & 255 for IllI1lll1III1 in [188, 161, 162, 212]]).decode('utf-8'), (8261 ^ 43758) + -35497: (65846 ^ 31108) + -96024, (99836 ^ 81012) + -47493: II1lIl111}}}
    return create_packet(create_proto(I1Il1llI11IIl).hex(), _JXE_br_prefix(II1lIl111), key, iv)

def JXE_get_team(account_id: int, key: bytes, iv: bytes) -> bytes:
    if 18 * 18 + 58 < 0:
        l11lI1lIll = b')\xf9\x8b\xebRJ{~5\xa0\xb2\x8e\xc2'
    return create_packet(create_proto({(97861 ^ 77224) + -21484: (64467 ^ 74362) + -121185, (14735 ^ 97213) + -82480: {(78579 ^ 51758) + -129244: int(account_id)}}).hex(), bytes([(I111IlII1ll11 ^ 89) - 27 & 255 for I111IlII1ll11 in [18, 9, 21, 9]]).decode('utf-8'), key, iv)

def invite_player_in_team(target_uid: int, key: bytes, iv: bytes, region='BD') -> bytes:
    IllI1I1Il1l = str(region or bytes([(IlII1II1I1I ^ 66) - 23 & 255 for IlII1II1I1I in [27, 25]]).decode('utf-8')).upper()
    l1Il1I1l1lll1l = {(16276 ^ 87916) + -92407: (77080 ^ 4290) + -81368, (71756 ^ 75536) + -16218: {(12886 ^ 99600) + -112453: int(target_uid), (65835 ^ 80912) + -15672: {(63168 ^ 52135) + -15718: bytes([(I111ll11lI1 ^ 130) - 27 & 255 for I111ll11lI1 in [230, 221, 220, 206]]).decode('utf-8'), (78175 ^ 79361) + -1884: (14383 ^ 91749) + -89174, (62644 ^ 23107) + -44788: IllI1I1Il1l}}}
    return create_packet(create_proto(l1Il1I1l1lll1l).hex(), _JXE_br_prefix(IllI1I1Il1l), key, iv)

def accept_team_invite(target_uid: int, group_id: str, key: bytes, iv: bytes, region='BD') -> bytes:
    IIIll1lI1IllI = str(region or bytes([(l111ll11I111l ^ 168) - 15 & 255 for l111ll11I111l in [249, 251]]).decode('utf-8')).upper()
    I1llllllI11l = {(80838 ^ 8062) + -74935: (17610 ^ 93580) + -76099, (36317 ^ 14342) + -46553: {(75447 ^ 5353) + -78429: int(target_uid), (18282 ^ 4621) + -21861: str(group_id), (30433 ^ 61787) + -34743: {(85060 ^ 13139) + -98070: bytes([(llI11Ill1l1Il1 ^ 172) - 13 & 255 for llI11Ill1l1Il1 in [250, 253, 252, 146]]).decode('utf-8'), (66503 ^ 88563) + -23090: (54410 ^ 46350) + -24464, (97704 ^ 94876) + -3889: IIIll1lI1IllI}}}
    return create_packet(create_proto(I1llllllI11l).hex(), _JXE_br_prefix(IIIll1lI1IllI), key, iv)

def ready_for_game(uid: int, key: bytes, iv: bytes, region='BD') -> bytes:
    if 37 * 37 + 64 < 0:
        I1I1Il11I1l = b'\xef\xec/\x89w\xd6oY"\n{*a)g\xfd\x07'
    Il1IIlIl1 = str(region or bytes([(IIIl11l1111I ^ 140) - 3 & 255 for IIIl11l1111I in [201, 203]]).decode('utf-8')).upper()
    lI111IlI11ll = {(73941 ^ 84920) + -27500: (49981 ^ 95548) + -112124, (70799 ^ 2711) + -73238: {(26795 ^ 69316) + -91758: int(uid), (56752 ^ 72909) + -115067: (40265 ^ 73821) + -113939, (5388 ^ 69333) + -72662: {(86069 ^ 54595) + -99701: bytes([(lIl1ll11l1I1I ^ 54) - 34 & 255 for lIl1ll11l1I1I in [93, 80, 83, 101]]).decode('utf-8'), (76025 ^ 50557) + -126338: (1567 ^ 10493) + -11502, (9745 ^ 66679) + -74339: Il1IIlIl1}}}
    return create_packet(create_proto(lI111IlI11ll).hex(), _JXE_br_prefix(Il1IIlIl1), key, iv)

def team_fresh(account_id: int, key: bytes, iv: bytes) -> bytes:
    if 95 * 95 + 41 < 0:
        l1llIIIll = b'\xc8pL-\xe6\xb0\xd6\x9f\x818\xf7{\xc8\xd8r\xcd\xd1'
    I1IlI1Il1IIIl = {(37621 ^ 44471) + -16193: (29064 ^ 96182) + -67117, (57367 ^ 78936) + -119885: {(51547 ^ 4688) + -56074: int(account_id)}}
    return create_packet(create_proto(I1IlI1Il1IIIl).hex(), bytes([(IIIlIllI1lI ^ 198) - 41 & 255 for IIIlIllI1lI in [159, 152, 156, 152]]).decode('utf-8'), key, iv)

def start_match_team(account_id: int, key: bytes, iv: bytes, region='BD') -> bytes:
    if 83 * 83 + 11 < 0:
        IlIlI11lIllIIl = b'\xafo;\xe9\xff\x10.\x19Bv\xfc'
    return JXE_start_match(account_id, key, iv, region)
BR_HEX = '12ff093a111a064555524f50450a044944433110aa013a101a064555524f50450a044944433210316290094207312e3133352e320a8001303838463832424630324139363736373032303130313030303030303030303030303031363030303130303135303030323232463937454545304630303030303034363736323531343030303030303030303030303030303030303030303030303030303030303030303030303066663030303030303030636163666131366410241afb02735d5e571400024a775d45414d1a041b1c001f11010449715f4243481a001e1d071c1703004b1a4066785c524570735c51486775421b5c5a4c07504042685a63610816054e19025e75196001477c015165406370195f5547404e4550640103020f1304064863754268676c755f65576e40467e5f0a417a4701026d675d6e73670b1108495a4c6a0b78470b740065645e525a057258425f584a447d4e6759440c11044e7c596d7f4b625f7d04055a47505c4e1d6b5b4107447d7201057d7f0f14084e430457674f7e517d72015172415d027473577c4d615f79535256780911030f4d5e027a797f614165067806505d53777750475e75064257076500460817014e741e7e5078487e7a7c465e7669767153497064605a7376677773550d160148037e18675966787f4c42607a645f577e7b441b460776026b18685d0b110205490060020f70676175654674706671797f41067346677c4e06585e780f15074c57047b40517075415f6364027259674b5b0166407f7340600407770a22047a5d5c52300b3a0a16730506716272751613480350015ae90403626253513635686e556f4e36416456324b796f566c636f477776484f624e56526c4d727073504b4f43654177616848494176795556497273743752737149734a7a786b3247525268377a2f637664626d504f6a73552f79626d38547a4c69586d2f474351696d494b53486833447955726f39515152756c34545350626d6d624b7949565937545671577059455372323646572f59624578507338514f706d317372785455736c30796a434144444d4f34616a654b615753366361496c554b4963797a494e396d52516f715277687939797257476d337a644345337a6a61436f492f5a585233656f65365a42647a64677654636b6b665733356e4d4c6a6a565072564b6433523172756174394e50514150724a5546627859696c4c5a3859707336654d5447666b6649793574666a526c314d4648706b51774c6373374439656378566c41636f374e664f6d2b30654756466c4434744478706771385533595973587645384842502f70666c767a737138316a32524f4d7857437556445442492f684735625462773166456e4249725162762b636144775147696f74554e316d4c4b77734379456f4766706746614251457645672b736a764c4c78704743334c304a5344532f74526169504354553344374e6249306547516651622f5a466f4c36455630775a324d6f583932414c572f5049752f56634663584e70596b356f7966326151416a536971486a2f363276354843644f525551303578754e6171795251625653704654303137655237675255636b4966366c6f447476342b514e4a4670766d74757077707774396a5a5974437a4b56743657726d6e36785837706658456251555434684f37580a0101100140014a0801090a0b121920275801a201050803108b03a201050804108803a20105080510c001a20105081d10cc01a2010408161078a20105080e10af01a2010208150801'

async def start_game_battle_royale(region: str, client_version: str, writer: asyncio.StreamWriter, key: bytes, iv: bytes):
    l1lI11I1l = bytes.fromhex(BR_HEX)
    try:
        I1llIIIlIllllI = JXEFF_pb2.StartMatch()
        I1llIIIlIllllI.ParseFromString(l1lI11I1l)
        if hasattr(I1llIIIlIllllI, bytes([(III1I11llII ^ 160) - 33 & 255 for III1I11llII in [46, 34, 42, 47]]).decode('utf-8')) and hasattr(I1llIIIlIllllI.main, bytes([(l111II1l11I ^ 213) - 20 & 255 for l111II1l11I in [83, 172, 174, 168, 86, 87, 166, 85, 168, 82, 93]]).decode('utf-8')) and (len(I1llIIIlIllllI.main.region_list) > (43859 ^ 50966) + -27717):
            I1llIIIlIllllI.main.region_list[0].region = region
            if len(I1llIIIlIllllI.main.region_list) > (33766 ^ 44304) + -12021:
                I1llIIIlIllllI.main.region_list[1].region = region
        if hasattr(I1llIIIlIllllI, bytes([(II11IIllll111I ^ 192) - 33 & 255 for II11IIllll111I in [78, 66, 74, 79]]).decode('utf-8')) and hasattr(I1llIIIlIllllI.main, bytes([(lIII1llll1 ^ 164) - 27 & 255 for lIII1llll1 in [218, 35, 32, 36, 45, 43, 222, 53, 36, 41, 42, 32, 46, 45]]).decode('utf-8')):
            I1llIIIlIllllI.main.client_version.remote_version = client_version
        l1lI11I1l = I1llIIIlIllllI.SerializeToString()
    except Exception:
        pass
    I1lII1I111l1 = (await aes_encrypt(l1lI11I1l, key, iv)).hex()
    lllI1ll11I = len(I1lII1I111l1) // ((34765 ^ 6819) + -40300)
    l1Illl1l1Il = hex(lllI1ll11I)[2:]
    l1Illl1l1Il = l1Illl1l1Il if len(l1Illl1l1Il) > (70973 ^ 70615) + -1769 else bytes([(I1I11IIlI ^ 105) - 31 & 255 for I1I11IIlI in [38]]).decode('utf-8') + l1Illl1l1Il
    l1I1I111Il1 = str(region or bytes([(Illll1lIl ^ 159) - 4 & 255 for Illll1lIl in [217, 215]]).decode('utf-8')).upper()
    llllII11IlI1l = bytes([(Ill11I1IlI1 ^ 195) - 22 & 255 for Ill11I1IlI1 in [133, 138, 132, 140]]).decode('utf-8') if l1I1I111Il1 in (bytes([(llI1111lIll ^ 25) - 11 & 255 for llI1111lIll in [84, 86]]).decode('utf-8'), bytes([(llI1l111lIl ^ 180) - 18 & 255 for llI1l111lIl in [239, 226]]).decode('utf-8')) else bytes([(IlIlIl11IlII1 ^ 129) - 9 & 255 for IlIlIl11IlII1 in [184, 189, 187, 188]]).decode('utf-8') if l1I1I111Il1 == bytes([(l111Ill11l ^ 123) - 21 & 255 for l111Ill11l in [37, 24, 34]]).decode('utf-8') else bytes([(III11I1llII1Il ^ 58) - 34 & 255 for III11I1llII1Il in [104, 111, 105, 109]]).decode('utf-8')
    ll1lI1IlIIIII = bytes.fromhex(llllII11IlI1l + bytes([(llIIIIIlI1l ^ 111) - 15 & 255 for llIIIIIlI1l in [80]]).decode('utf-8') * ((3710 ^ 57940) + -60450 - len(l1Illl1l1Il)) + l1Illl1l1Il + I1lII1I111l1)
    writer.write(ll1lI1IlIIIII)
    await writer.drain()
    bot_state.log(f'[SEARCH] BR Search Sent ({lllI1ll11I}B | Region: {l1I1I111Il1})', bytes([(IIlIl1llll1lI ^ 60) - 39 & 255 for IIlIl1llll1lI in [172, 169, 177, 170]]).decode('utf-8'))

def _create_clan_payload(clan_id: str) -> Optional[bytes]:
    if 95 * 95 + 38 < 0:
        IlI1llll1 = b'\xa6h\xc4\xdb\x9d\x16\xb3x\x90\x82\\\xa3m\x14'
    try:
        IIIll1lII1IIll = encode_varint((25561 ^ 82133) + -74500) + encode_varint(int(clan_id)) + encode_varint((87067 ^ 77268) + -31167) + encode_varint((47085 ^ 61910) + -17978)
        return AES.new(AES_KEY, AES.MODE_CBC, AES_IV).encrypt(pad(IIIll1lII1IIll, AES.block_size))
    except Exception:
        return None

async def join_clan(jwt_token: str, clan_id: str, region: str='BD', server_url: Optional[str]=None, release_version: Optional[str]=None) -> Tuple[bool, str]:
    if 31 * 31 + 31 < 0:
        II111ll1II = b'\x01\x91\xcc\xf3\xd6\x82\x06-OH\x80j?R\xb8A'
    try:
        l1lIIllIIl = _create_clan_payload(clan_id)
        if not l1lIIllIIl:
            return (False, bytes([(I1II111lll1 ^ 197) - 17 & 255 for I1II111lll1 in [164, 183, 79, 184, 69, 183, 176, 244, 177, 69, 186, 65, 64, 70, 67, 177, 64, 191, 69, 186, 244, 178, 183, 191, 184, 179, 176]]).decode('utf-8'))
        III11l11IIl111 = _normalize_server_url(server_url, region)
        III1III1111lll = f'{III11l11IIl111}/RequestJoinClan'
        l1I11lll1II = III11l11IIl111.replace(bytes([(lll1l11lI1llI ^ 229) - 34 & 255 for lll1l11lI1llI in [111, 115, 115, 119, 112, 185, 180, 180]]).decode('utf-8'), '').replace(bytes([(llll1I11l ^ 65) - 41 & 255 for llll1I11l in [208, 220, 220, 216, 34, 25, 25]]).decode('utf-8'), '').split(bytes([(I1l1lIIl11l ^ 66) - 32 & 255 for I1l1lIIl11l in [13]]).decode('utf-8'))[0]
        lllI1lI11 = bytes([(l1IIIlII1l ^ 22) - 39 & 255 for l1IIIlII1l in [96, 127, 74, 75]]).decode('utf-8')
        ll11l11lI1I1l1 = aiohttp.TCPConnector(family=socket.AF_INET)
        async with aiohttp.ClientSession(connector=ll11l11lI1I1l1, timeout=aiohttp.ClientTimeout(total=(11842 ^ 91662) + -84032)) as IlI1Ill1lIII:
            I1I1I1I1l = ''
            for lIll1l1I1I in br_engine._http_rel_candidates(lllI1lI11, l1I11lll1II):
                l11l1lllll = {bytes([(I1ll111llI1llI ^ 161) - 8 & 255 for I1ll111llI1llI in [232, 220, 221, 209, 214, 219, 208, 35, 200, 221, 208, 214, 215]]).decode('utf-8'): f'Bearer {jwt_token}', bytes([(l1IlIlIIIl ^ 202) - 27 & 255 for l1IlIlIIIl in [185, 130, 186, 67, 78, 69, 94, 130, 187, 74, 71, 68, 78, 64, 67]]).decode('utf-8'): bytes([(I111ll1Il ^ 141) - 31 & 255 for I111ll1Il in [220, 194, 221, 218, 192, 222, 192, 221, 220, 8, 221]]).decode('utf-8'), bytes([(ll1I1111Il1 ^ 158) - 8 & 255 for ll1I1111Il1 in [254, 171, 209, 215]]).decode('utf-8'): bytes([(lllIlIIl1II ^ 224) - 29 & 255 for lllIlIIl1II in [115, 174, 221, 174]]).decode('utf-8'), bytes([(l1Il1Ill1Ill ^ 89) - 17 & 255 for l1Il1Ill1Ill in [48, 103, 1, 11, 103, 61, 62]]).decode('utf-8'): str(int(time.time())), bytes([(lI1lll111IlI ^ 131) - 13 & 255 for lI1lll111IlI in [220, 241, 250, 241, 237, 3, 241, 224, 241, 252, 3, 245, 255, 248]]).decode('utf-8'): lIll1l1I1I, bytes([(IIIlI1ll1II1 ^ 167) - 8 & 255 for IIIlI1ll1II1 in [236, 208, 209, 219, 202, 209, 219, 146, 251, 38, 223, 202]]).decode('utf-8'): bytes([(lII1IlI1I1IIl ^ 139) - 19 & 255 for lII1IlI1I1IIl in [255, 8, 8, 244, 247, 253, 255, 12, 247, 9, 10, 201, 0, 203, 1, 1, 1, 203, 242, 9, 14, 11, 203, 3, 14, 244, 243, 10, 253, 9, 252, 243, 252]]).decode('utf-8'), bytes([(Il1111IIl ^ 101) - 10 & 255 for Il1111IIl in [58, 24, 10, 25, 82, 46, 20, 10, 29, 27]]).decode('utf-8'): bytes([(l1IIllI1lI ^ 70) - 18 & 255 for l1IIllI1lI in [33, 198, 61, 192, 205, 36, 56, 53, 205, 49, 194, 7, 2, 4, 5, 12, 6, 0, 6, 5, 2, 62, 5, 116, 124, 33, 198, 61, 192, 205, 47, 49, 50, 34, 49, 197, 193, 49, 195, 192, 7, 5, 6, 4, 120, 116, 56, 61, 50, 51, 193, 194, 56, 7, 12, 6, 1, 6, 4, 121, 16, 17, 46, 125]]).decode('utf-8'), bytes([(llll11ll11I ^ 19) - 4 & 255 for llll11ll11I in [95, 96, 100, 107]]).decode('utf-8'): l1I11lll1II, bytes([(lllllll111I111 ^ 218) - 38 & 255 for lllllll111I111 in [189, 83, 83, 81, 76, 64]]).decode('utf-8'): bytes([(IIIIlIIII1l ^ 164) - 30 & 255 for IIIIlIIII1l in [236, 233, 236]]).decode('utf-8'), bytes([(ll11Il1lI1III1 ^ 86) - 19 & 255 for ll11Il1lI1III1 in [2, 32, 32, 46, 213, 209, 22, 14, 215, 32, 212, 33, 42, 215, 44]]).decode('utf-8'): bytes([(llIII1I1I ^ 175) - 39 & 255 for llIII1I1I in [36, 35, 34, 60, 39, 52, 35, 252, 232, 33, 14, 63, 56]]).decode('utf-8')}
                async with IlI1Ill1lIII.post(III1III1111lll, headers=l11l1lllll, data=l1lIIllIIl) as IIIIIll1I:
                    if IIIIIll1I.status == (40300 ^ 79513) + -109357:
                        br_engine._HTTP_REL_OVERRIDE[l1I11lll1II] = lIll1l1I1I
                        bot_state.log(f'[CLAN] Join Request Sent for Guild {clan_id} ({region})', bytes([(ll1lllIlI1l1 ^ 171) - 9 & 255 for ll1lllIlI1l1 in [215, 213, 199, 199, 197, 215, 215]]).decode('utf-8'))
                        return (True, '')
                    I1I1I1I1l = (await IIIIIll1I.text())[:100]
                    if IIIIIll1I.status not in ((20570 ^ 84332) + -71589, (28512 ^ 7175) + -29043) and bytes([(l1I11l111Illl ^ 61) - 33 & 255 for l1I11l111Illl in [76, 78, 77, 72, 77, 89, 77, 80, 189, 82, 77, 72, 189, 95, 74, 95, 87, 80, 95, 94, 80, 91]]).decode('utf-8') not in I1I1I1I1l:
                        return (False, I1I1I1I1l)
            return (False, I1I1I1I1l)
    except Exception as e:
        return (False, str(e))

async def uleb_encode(n: int) -> bytes:
    if 74 * 74 + 73 < 0:
        Il1l1III1I = b'\r\x8f0\x9a\x1e\xb8.\x92\xa9\x06\x93\xd0\xd3\xe7*'
    l111lIlI1 = bytearray()
    while True:
        llI1Il1I11 = n & (49738 ^ 58355) + -8506
        n >>= (26766 ^ 43139) + -49158
        if n:
            l111lIlI1.append(llI1Il1I11 | (28862 ^ 64230) + -35288)
        else:
            l111lIlI1.append(llI1Il1I11)
            break
    return bytes(l111lIlI1)

async def zigzag_encode_signed(n: int) -> bytes:
    if 36 * 36 + 77 < 0:
        l111IIlI1ll1l = b'\xfe\x0e\xb4\xc6\x95\xd3I\xa1'
    IIl1IIlll1l = n << (7555 ^ 17902) + -22636 ^ n >> (44246 ^ 42580) + -2659
    return await uleb_encode(IIl1IIlll1l & 4294967295)

async def has_ssan_zig(n: int) -> bytes:
    if 64 * 64 + 73 < 0:
        l11IlI1l1IlI11 = b'\xe8\x1e0\xd7LdZU\xf5)\xb7bW'
    return await uleb_encode(n)

async def tea_enc(v0: int, v1: int, k0: int, k1: int, k2: int, k3: int) -> Tuple[int, int]:
    if 71 * 71 + 37 < 0:
        IlI1IIIlI1l = b'\xb2@F\xa3\t\x9b4\x04\x8e\\'
    lIIIIlIlllI11 = 2654435769
    I1I1IIl1I1Il = (39592 ^ 57556) + -31356
    IlIIlIII1I11I1 = 4294967295
    for _ in range((71614 ^ 89572) + -19002):
        I1I1IIl1I1Il = I1I1IIl1I1Il + lIIIIlIlllI11 & IlIIlIII1I11I1
        v0 = v0 + ((v1 << (51339 ^ 74392) + -125455 & IlIIlIII1I11I1) + k0 ^ v1 + I1I1IIl1I1Il & IlIIlIII1I11I1 ^ (v1 >> (97685 ^ 72009) + -25815 & IlIIlIII1I11I1) + k1) & IlIIlIII1I11I1
        v1 = v1 + ((v0 << (45636 ^ 90750) + -118838 & IlIIlIII1I11I1) + k2 ^ v0 + I1I1IIl1I1Il & IlIIlIII1I11I1 ^ (v0 >> (91550 ^ 23900) + -80061 & IlIIlIII1I11I1) + k3) & IlIIlIII1I11I1
    return (v0, v1)

async def tea_cbc_encrypt(padded: bytes, key_bytes: bytes) -> bytes:
    llI1I1I1ll = struct.unpack(bytes([(l1l1III1llIl1l ^ 27) - 24 & 255 for l1l1III1llIl1l in [77, 87, 122]]).decode('utf-8'), key_bytes[:16])
    l1IlIlII11111 = [padded[i:i + 8] for i in range((18359 ^ 88383) + -73352, len(padded), (40320 ^ 55202) + -18970)]
    II1I1I1IllI = bytearray()
    I1I1III1II = l1IllIIIl11ll = (94027 ^ 32189) + -70390
    for IllllI11Il1 in l1IlIlII11111:
        l1l1111l1IIl, Ill1II11I = struct.unpack(bytes([(I1I111lI111I ^ 96) - 22 & 255 for I1I111lI111I in [52, 40, 63]]).decode('utf-8'), IllllI11Il1)
        l1l1111l1IIl ^= I1I1III1II
        Ill1II11I ^= l1IllIIIl11ll
        lI1l1I1II1lI, IlI11lll1lI = await tea_enc(l1l1111l1IIl, Ill1II11I, *llI1I1I1ll)
        II1I1I1IllI += struct.pack(bytes([(Il1l1llIlIl1 ^ 143) - 16 & 255 for Il1l1llIlIl1 in [193, 205, 214]]).decode('utf-8'), lI1l1I1II1lI, IlI11lll1lI)
        I1I1III1II, l1IllIIIl11ll = (lI1l1I1II1lI, IlI11lll1lI)
    return bytes(II1I1I1IllI)

async def crc7_buff(crc: int, buf: bytes) -> int:
    if 85 * 85 + 34 < 0:
        Il1l11l1ll = b'\x88<\x15$M\xde\xe7u\xd5\x9d\x9a\x17\x96V\x0e)\xab\xcc'
    for lllll1lIll in buf:
        crc ^= lllll1lIll
        for _ in range((62994 ^ 21692) + -41638):
            if crc & (58694 ^ 18278) + -41503:
                crc = crc >> (19013 ^ 37672) + -55660 ^ (65620 ^ 95916) + -30316
            else:
                crc >>= (99543 ^ 15638) + -113088
    return crc & (85980 ^ 84754) + -1103

async def sv_frame(msg_key: int, layout: list, so: int, cmd: int, oid: Optional[int], flags: int, content: bytes, key: bytes, encrypted: bool=True) -> bytes:
    if 44 * 44 + 67 < 0:
        IlIIlI1II1l1II = b'\x10K\x85OC\xb9\xa3\xfc\xc0\xd7JUN\x90\x9f'
    I11IIlI1lll1 = bytearray([msg_key, (24116 ^ 22095) + -2171, cmd & (5851 ^ 41237) + -46799, cmd >> (87295 ^ 93909) + -14882 & (35191 ^ 64237) + -29339])
    if oid is not None:
        I11IIlI1lll1.append(oid & (68057 ^ 96584) + -28562)
    I11IIlI1lll1.append(flags & (55879 ^ 11341) + -62731)
    lIlIlII11l1II = len(content)
    I11IIlI1lll1.extend([lIlIlII11l1II & (11257 ^ 53302) + -64208, lIlIlII11l1II >> (20399 ^ 83672) + -67951 & (15502 ^ 28707) + -19374])
    l1Illl1I1l = bytes(I11IIlI1lll1) + content
    Il1ll11III1Il = ((42180 ^ 42159) + -99 - len(l1Illl1I1l) % ((59600 ^ 88600) + -111296)) % ((33359 ^ 16585) + -49790)
    l11111lIllI = l1Illl1I1l + bytes([Il1ll11III1Il] * Il1ll11III1Il) if Il1ll11III1Il else l1Illl1I1l
    ll1111Il1I1l = await tea_cbc_encrypt(l11111lIllI, key) if encrypted else l11111lIllI
    IIllIII1l1I = bytearray([(32469 ^ 32445) + -14, (60852 ^ 13889) + -56309, len(ll1111Il1I1l) & (20595 ^ 11955) + -32193, len(ll1111Il1I1l) >> (71816 ^ 87676) + -20204 & (20379 ^ 67892) + -83376]) + ll1111Il1I1l
    IIllIII1l1I[1] = await crc7_buff((7397 ^ 95618) + -92519, IIllIII1l1I[2:])
    return bytes(IIllIII1l1I)

async def build_hello_packet(text: str, key: bytes, match_code: Any) -> str:
    if 77 * 77 + 33 < 0:
        IllIlIlllI11 = b':\xff\xc9%\x80m\xbc&\x93\x16'
    I11I1I11111Il = text.encode(bytes([(l1lI1ll1IIl1 ^ 69) - 7 & 255 for l1lI1ll1IIl1 in [57, 62, 40, 113, 122]]).decode('utf-8'))
    IlllIll11 = await sv_frame((64159 ^ 79665) + -118099, [(47191 ^ 28800) + -51414, (7936 ^ 31448) + -26070], (23046 ^ 3870) + -21784, (90789 ^ 48287) + -122425, (64416 ^ 5539) + -60931, (5122 ^ 44036) + -47110, I11I1I11111Il, key, encrypted=True)
    return IlllIll11.hex()

async def build_match_startup_packets(token: str, udp_key: str, match_code: Any, account_id: Any, block_val: Any, server_ip='', region='BD', client_version='1.135.2', access_token='', client_version_code='2019121489') -> Tuple[str, str]:
    if 76 * 76 + 64 < 0:
        II1I111I1llI11 = b'\xf1\xf5\xa3\xa9\xee\x9b8\x07Y\xa6\x93'
    return await br_engine.build_match_startup_packets(token=token, udp_key=udp_key, match_code=match_code, account_id=account_id, block_val=block_val, server_ip=server_ip, region=region, client_version=client_version, client_version_code=client_version_code, access_token=access_token)

async def play_game(server_ip_port: str, thunder: str, sharma: str, udp_key: str, match_code: Any, account_id: Any, player_region: str, client_version: str, key: bytes, iv: bytes, match_index: int, on_match_complete=None):
    t0 = time.time()
    sock = None
    uid_str = str(account_id)
    completed = False
    stop_event = asyncio.Event()
    try:
        if bytes([(IIllI11I1I1l ^ 67) - 18 & 255 for IIllI11I1I1l in [15]]).decode('utf-8') not in server_ip_port:
            bot_state.log(f'[MATCH #{match_index}] Invalid server: {server_ip_port}', bytes([(I1IlI1llI11l ^ 160) - 13 & 255 for I1IlI1llI11l in [210, 223, 223, 220, 223]]).decode('utf-8'))
            return
        ip, port_s = server_ip_port.split(bytes([(lIIll1l11ll ^ 164) - 40 & 255 for lIIll1l11ll in [198]]).decode('utf-8'), (64212 ^ 13956) + -52303)
        port = int(port_s)
        rip = await resolve_host_cloudflare(ip)
        loop = asyncio.get_event_loop()
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        try:
            sock.bind((bytes([(IIlIIIlll1I1I ^ 58) - 30 & 255 for IIlIIIlll1I1I in [116, 118, 116, 118, 116, 118, 116]]).decode('utf-8'), (82827 ^ 62450) + -110713))
        except Exception:
            pass
        optimize_udp_socket(sock)
        sock.setblocking(False)
        udp_key_bytes = bytes.fromhex(udp_key)
        hello_hex = await build_hello_packet(f'{account_id}_2585', udp_key_bytes, match_code)
        await loop.sock_sendto(sock, bytes.fromhex(hello_hex), (rip, port))
        bot_state.log(f'[MATCH #{match_index}] UDP Handshake -> {server_ip_port} (DNS: {rip})', bytes([(lll11ll1IIl ^ 228) - 4 & 255 for lll11ll1IIl in [137, 150, 142, 151]]).decode('utf-8'))
        await asyncio.sleep(0.3)
        await loop.sock_sendto(sock, bytes.fromhex(thunder), (rip, port))
        await asyncio.sleep(0.2)
        await loop.sock_sendto(sock, bytes.fromhex(sharma), (rip, port))
        bot_state.log(f'[MATCH #{match_index}] Startup Packets Delivered', bytes([(l1I11lI1lII ^ 38) - 41 & 255 for l1I11lI1lII in [186, 184, 170, 170, 168, 186, 186]]).decode('utf-8'))

        async def keepalive_loop():
            while not stop_event.is_set():
                try:
                    lllIl1I1IIlI = await sv_frame((69947 ^ 47645) + -109241, [(81878 ^ 75136) + -6741, (35508 ^ 83416) + -118634], (67370 ^ 43302) + -110092, (62319 ^ 62405) + -169, (30612 ^ 87073) + -74677, (67999 ^ 42010) + -109957, b'\x01', udp_key_bytes)
                    await loop.sock_sendto(sock, lllIl1I1IIlI, (rip, port))
                except Exception:
                    pass
                await asyncio.sleep(3.0)

        async def anti_afk_loop():
            if 42 * 42 + 52 < 0:
                llIII1I11III11 = b'\xe0\xf1\xef\x1b\x92\x80`\x81O'
            while not stop_event.is_set():
                try:
                    await asyncio.sleep(random.uniform(2.0, 4.0))
                    II11111llIl = await sv_frame((61257 ^ 93196) + -99037, [(79734 ^ 23391) + -93224, (62293 ^ 30704) + -33955], (76735 ^ 34378) + -110069, (74100 ^ 57121) + -130541, (48427 ^ 11465) + -37346, (24863 ^ 55924) + -47979, b'\x01\x00', udp_key_bytes)
                    await loop.sock_sendto(sock, II11111llIl, (rip, port))
                except Exception:
                    pass
        ping_task = asyncio.create_task(keepalive_loop())
        afk_task = asyncio.create_task(anti_afk_loop())
        last_activity = time.time()
        while time.time() - t0 < MAX_MATCH_DURATION:
            if bot_state.is_paused(uid_str):
                break
            try:
                resp, _ = await asyncio.wait_for(loop.sock_recvfrom(sock, (79320 ^ 68322) + 49349), timeout=2.0)
                if resp:
                    last_activity = time.time()
                    if len(resp) > (24294 ^ 8169) + -16647:
                        cmd = resp[2] | resp[3] << (72530 ^ 92295) + -29645 if len(resp) >= (32117 ^ 49166) + -48503 else (38492 ^ 4250) + -34502
                        if cmd in [(9275 ^ 37541) + -46647, (15557 ^ 38552) + -43506]:
                            bot_state.log(f'[MATCH #{match_index}] Server Match Finished! (CMD: {cmd})', bytes([(I11lIIIll1l1 ^ 63) - 34 & 255 for I11lIIIll1l1 in [170, 168, 186, 186, 184, 170, 170]]).decode('utf-8'))
                            completed = True
                            await add_glory((75352 ^ 18657) + -93880)
                            break
            except asyncio.TimeoutError:
                if time.time() - last_activity > MATCH_IDLE_TIMEOUT:
                    bot_state.log(f'[MATCH #{match_index}] Natural Match Complete (Idle Timeout)', bytes([(lIlIII11I1Il11 ^ 112) - 36 & 255 for lIlIII11I1Il11 in [231, 233, 247, 247, 249, 231, 231]]).decode('utf-8'))
                    completed = True
                    await add_glory((28154 ^ 17254) + -11931)
                    break
            except Exception:
                await asyncio.sleep(0.5)
        stop_event.set()
        ping_task.cancel()
        afk_task.cancel()
    except Exception as e:
        bot_state.log(f'[MATCH #{match_index}] Match error: {e}', bytes([(l1lII111l1lll ^ 140) - 5 & 255 for l1lII111l1lll in [230, 251, 251, 248, 251]]).decode('utf-8'))
    finally:
        stop_event.set()
        if sock:
            try:
                sock.close()
            except Exception:
                pass
        await _dec_match(uid_str)
        if completed:
            bot_state.increment_match(uid_str)
            if on_match_complete:
                try:
                    asyncio.create_task(on_match_complete())
                except Exception:
                    pass
        rem = await _get_match_count(uid_str)
        bot_state.update_status(uid_str, bytes([(IlIl1IllI ^ 133) - 14 & 255 for IlIl1IllI in [210, 217, 232, 222, 202, 231, 212, 211]]).decode('utf-8') if rem > (99455 ^ 12894) + -112161 else bytes([(l1Il111I1lIl ^ 236) - 14 & 255 for l1Il111I1lIl in [177, 176, 182, 187, 176, 191]]).decode('utf-8'), rem)
_VER_CACHE: Optional[Tuple[str, str, str]] = None
_VER_CACHE_TIME: float = 0.0

async def _get_version_config_cached() -> Tuple[str, str, str]:
    if 40 * 40 + 38 < 0:
        lllI1III11 = b'\x0bV6\xfa\x8e\xe3y\x16\xad\x89\x0cG'
    global _VER_CACHE, _VER_CACHE_TIME
    if _VER_CACHE and time.time() - _VER_CACHE_TIME < 7200.0:
        return _VER_CACHE
    try:
        IIll1I11I = _get_app_http_client()
        I1l1Ill1l1I1l = await IIll1I11I.get(bytes([(l1llIIIl11IlI ^ 233) - 14 & 255 for l1llIIIl11IlI in [159, 107, 107, 151, 104, 161, 212, 212, 109, 154, 105, 104, 158, 148, 149, 213, 156, 156, 108, 159, 158, 107, 154, 159, 134, 108, 144, 213, 152, 148, 146, 212, 147, 158, 109, 154, 212, 109, 154, 105, 213, 151, 159, 151, 164, 109, 154, 105, 104, 158, 148, 149, 162, 214, 213, 214, 168, 170, 213, 214, 221, 147, 134, 149, 156, 162, 159, 158, 221, 155, 154, 109, 158, 152, 154, 162, 134, 149, 155, 105, 148, 158, 155, 221, 152, 159, 134, 149, 149, 154, 147, 162, 134, 149, 155, 105, 148, 158, 155, 221, 134, 151, 151, 104, 107, 148, 105, 154, 162, 156, 148, 148, 156, 147, 154, 151, 147, 134, 110, 221, 105, 154, 156, 158, 148, 149, 162, 185, 187, 221, 108, 159, 158, 107, 154, 147, 158, 104, 107, 132, 109, 154, 105, 104, 158, 148, 149, 162, 214, 213, 168, 213, 215, 221, 108, 159, 158, 107, 154, 147, 158, 104, 107, 132, 104, 151, 132, 109, 154, 105, 104, 158, 148, 149, 162, 214, 213, 215, 213, 215]]).decode('utf-8'))
        if I1l1Ill1l1I1l.status_code == (45060 ^ 56153) + -27285:
            lII11I1l1 = I1l1Ill1l1I1l.json()
            I1lI1lIIIIlI1 = lII11I1l1.get(bytes([(II1IllllI ^ 205) - 40 & 255 for II1IllllI in [89, 68, 81, 64, 86, 81, 74, 87, 64, 89, 64, 68, 86, 64, 74, 83, 64, 87, 86, 92, 90, 91]]).decode('utf-8')) or bytes([(l11I1IIIll ^ 17) - 11 & 255 for l11I1IIIll in [75, 92, 81, 80]]).decode('utf-8')
            lII11IIlI1I11I = lII11I1l1.get(bytes([(l1II1IllI ^ 172) - 14 & 255 for l1II1IllI in [44, 223, 215, 209, 46, 223, 193, 40, 223, 44, 45, 219, 209, 208]]).decode('utf-8')) or bytes([(IIII1llll11I ^ 68) - 10 & 255 for IIII1llll11I in [127, 124, 127, 121, 123, 124, 121]]).decode('utf-8')
            IlI1l1l11II = lII11I1l1.get(bytes([(l1I1l1llIll ^ 94) - 11 & 255 for l1I1l1llIll in [32, 46, 35, 223, 46, 35, 52, 222, 35, 41]]).decode('utf-8')) or bytes([(II1llIl1Il ^ 30) - 35 & 255 for II1llIl1Il in [149, 137, 137, 141, 136, 67, 76, 76, 145, 140, 148, 146, 143, 155, 141, 79, 141, 141, 142, 154, 146, 143, 150, 152, 140, 140, 143, 148, 149, 147, 79, 152, 140, 142, 76]]).decode('utf-8')
            _VER_CACHE = (I1lI1lIIIIlI1, lII11IIlI1I11I, IlI1l1l11II)
            _VER_CACHE_TIME = time.time()
            return _VER_CACHE
    except Exception:
        pass
    return (bytes([(lI1I1lI1l ^ 208) - 7 & 255 for lI1I1lI1l in [134, 153, 236, 237]]).decode('utf-8'), bytes([(Illll1III1I ^ 42) - 36 & 255 for Illll1III1I in [127, 120, 127, 125, 115, 120, 125]]).decode('utf-8'), bytes([(lll1IIl1llll ^ 238) - 19 & 255 for lll1IIl1llll in [149, 105, 105, 109, 104, 163, 172, 172, 145, 108, 148, 146, 111, 155, 109, 175, 109, 109, 110, 154, 146, 111, 150, 152, 108, 108, 111, 148, 149, 147, 175, 152, 108, 110, 172]]).decode('utf-8'))

def _extract_raw_key_iv(resp_bytes: bytes, offset: int=0) -> Tuple[bytes, bytes]:
    try:
        llIlllII1l11l = resp_bytes[offset:]
        llII1lIlllI1lI = (98059 ^ 18939) + -79600
        lIll1111II1III = {}
        while llII1lIlllI1lI < len(llIlllII1l11l):
            Il111II11llIl, llII1lIlllI1lI = decode_varint(llIlllII1l11l, llII1lIlllI1lI)
            if Il111II11llIl is None:
                break
            llI11llI11I, IlIl1ll1Il = (Il111II11llIl >> (13206 ^ 50360) + -63275, Il111II11llIl & (8121 ^ 46713) + -43449)
            if IlIl1ll1Il == (70529 ^ 26103) + -95862:
                _, llII1lIlllI1lI = decode_varint(llIlllII1l11l, llII1lIlllI1lI)
            elif IlIl1ll1Il == (45512 ^ 78511) + -99173:
                lIlll111I, llII1lIlllI1lI = decode_varint(llIlllII1l11l, llII1lIlllI1lI)
                if lIlll111I is None or llII1lIlllI1lI + lIlll111I > len(llIlllII1l11l):
                    break
                lIll1111II1III[llI11llI11I] = llIlllII1l11l[llII1lIlllI1lI:llII1lIlllI1lI + lIlll111I]
                llII1lIlllI1lI += lIlll111I
            elif IlIl1ll1Il == (26891 ^ 44847) + -50723:
                llII1lIlllI1lI += (28272 ^ 24940) + -3860
            elif IlIl1ll1Il == (3999 ^ 13951) + -14811:
                llII1lIlllI1lI += (8031 ^ 30775) + -26468
            else:
                break
        for III1lI1IlIlIlI, llII11I1I1llll in (((43897 ^ 70594) + -112805, (56713 ^ 3540) + -53318), ((42074 ^ 14684) + -40174, (43024 ^ 25959) + -52574), ((69546 ^ 20377) + -81965, (82357 ^ 20534) + -70012)):
            l1lIl11lI1IIll = lIll1111II1III.get(III1lI1IlIlIlI)
            lI1Il1ll11 = lIll1111II1III.get(llII11I1I1llll)
            if isinstance(l1lIl11lI1IIll, (bytes, bytearray)) and len(l1lIl11lI1IIll) == (1457 ^ 72608) + -73217 and isinstance(lI1Il1ll11, (bytes, bytearray)) and (len(lI1Il1ll11) == (77244 ^ 59491) + -116175):
                return (bytes(l1lIl11lI1IIll), bytes(lI1Il1ll11))
    except Exception:
        pass
    return (AES_KEY, AES_IV)

async def get_payload(access_token: str, open_id: str, platform: Any, version: str, lang_code='en', region='BD', uid_hint: Optional[str]=None) -> Tuple[bytes, bytes]:
    I1lII111IIlI1l = _get_device_for_uid(str(uid_hint or open_id))
    return build_login_and_data_payloads(access_token, open_id, platform, version, lang_code=lang_code, region=region, client_ip=I1lII111IIlI1l.get(bytes([(l1lll1IIl ^ 54) - 28 & 255 for l1lll1IIl in [73, 190, 179, 183, 188, 166, 77, 179, 186]]).decode('utf-8')), device_id=I1lII111IIlI1l.get(bytes([(lII1111llll ^ 112) - 11 & 255 for lII1111llll in [240, 9, 4, 12, 240, 0, 26, 31, 0, 241, 4, 30, 0, 26, 4, 31]]).decode('utf-8')))

async def gl_major_login(payload: bytes, login_url: str, release_version: str) -> Optional[Any]:
    if 93 * 93 + 76 < 0:
        l1ll1IIl1I11 = b'\xf9\x95n9\x9c/\xeab\x85G1e\xc1'
    lI11lIll1 = f"{login_url.rstrip(bytes([(lIlIllIIII ^ 117) - 5 & 255 for lIlIllIIII in [65]]).decode('utf-8'))}/MajorLogin"
    IIII11IIl = {bytes([(I1lIll1I1l1I ^ 131) - 9 & 255 for I1lIll1I1l1I in [210, 251, 255, 254]]).decode('utf-8'): bytes([(lIIlII11l1Il1 ^ 24) - 28 & 255 for lIIlII11l1Il1 in [144, 147, 155, 157, 146, 102, 148, 82, 148, 148, 145, 101, 157, 146, 153, 103, 147, 147, 146, 155, 156, 158, 82, 103, 147, 145]]).decode('utf-8'), bytes([(l1II1Il1lIII ^ 107) - 19 & 255 for l1II1Il1lIII in [63, 29, 29, 19, 232, 236]]).decode('utf-8'): bytes([(IIl1llIlII ^ 35) - 33 & 255 for IIl1llIlII in [104, 115, 104]]).decode('utf-8'), bytes([(IlIIllI11IIIl ^ 41) - 37 & 255 for IlIIllI11IIIl in [79, 161, 161, 163, 188, 176, 123, 67, 186, 161, 189, 160, 167, 186, 165]]).decode('utf-8'): bytes([(lI1llIlI1l1lI1 ^ 187) - 13 & 255 for lI1llIlI1l1lI1 in [202, 201, 200, 194, 213, 58, 201, 130, 150, 207, 60, 205, 198]]).decode('utf-8'), bytes([(IIl1l1l1l11ll ^ 163) - 18 & 255 for IIl1l1l1l11ll in [240, 36, 37, 217, 34, 39, 216, 47, 208, 37, 216, 34, 35]]).decode('utf-8'): bytes([(I1lII1lIl ^ 230) - 17 & 255 for I1lII1lIl in [181, 144, 148, 101, 144, 101, 215]]).decode('utf-8'), bytes([(I1llIlIl1I1lI ^ 147) - 15 & 255 for I1llIlIl1I1lI in [193, 237, 238, 16, 231, 238, 16, 175, 240, 27, 236, 231]]).decode('utf-8'): bytes([(lI1IIlIIIIlIlI ^ 180) - 39 & 255 for lI1IIlIIIIlIlI in [60, 35, 35, 39, 36, 62, 60, 47, 36, 34, 33, 226, 43, 224, 42, 42, 42, 224, 57, 34, 45, 32, 224, 40, 45, 39, 56, 33, 62, 34, 63, 56, 63]]).decode('utf-8'), bytes([(lI11I1111 ^ 84) - 24 & 255 for lI11I1111 in [62, 41, 208, 41, 45, 223, 41, 58, 41, 222, 223, 213, 211, 210]]).decode('utf-8'): release_version, bytes([(l1llIIlII ^ 134) - 9 & 255 for l1llIIlII in [216, 250, 232, 253, 176, 204, 246, 232, 241, 251]]).decode('utf-8'): bytes([(IIl111l1I1II11 ^ 139) - 15 & 255 for IIl111l1I1II11 in [239, 246, 243, 8, 3, 212, 240, 251, 3, 255, 10, 181, 202, 180, 203, 204, 182, 200, 182, 203, 202, 254, 203, 164, 188, 239, 246, 243, 8, 3, 237, 255, 250, 234, 255, 11, 15, 255, 9, 8, 181, 203, 182, 180, 176, 164, 240, 243, 250, 249, 15, 10, 240, 181, 204, 182, 207, 182, 180, 183, 216, 223, 238, 179]]).decode('utf-8'), bytes([(II1lI111I ^ 217) - 31 & 255 for II1lI111I in [174, 149, 191, 185]]).decode('utf-8'): bytes([(IIlI1lIIIl11Il ^ 97) - 40 & 255 for IIlI1lIIIl11Il in [255, 56, 41, 56]]).decode('utf-8'), bytes([(IIIl1Ill1llI1 ^ 35) - 7 & 255 for IIIl1Ill1llI1 in [124, 23, 109, 107, 23, 121, 126]]).decode('utf-8'): str(int(time.time())), bytes([(IlIIlIIl1lIlI1 ^ 66) - 25 & 255 for IlIIlIIl1lIlI1 in [51, 4, 44, 197, 192, 207, 208, 4, 45, 60, 201, 206, 192, 202, 197]]).decode('utf-8'): bytes([(l1lllIl11I ^ 132) - 26 & 255 for l1lllIl11I in [200, 206, 207, 214, 204, 202, 204, 207, 200, 4, 207]]).decode('utf-8')}
    lIl1Il11IlI = {(75563 ^ 98539) + -42942, (56237 ^ 97827) + -107915, (81552 ^ 37356) + -110452, (63017 ^ 85237) + -113363, (37768 ^ 4742) + -33028, (48078 ^ 78249) + -100953, (7952 ^ 64845) + -57934}
    l1IIIII111l1I = (bytes([(llIIllll1II ^ 88) - 4 & 255 for llIIllll1II in [44, 46, 43, 32, 49, 63, 32, 53, 43, 42, 124, 62, 37, 44, 61, 47, 47]]).decode('utf-8'), bytes([(lllI1I11l ^ 223) - 12 & 255 for lllI1I11l in [177, 178, 165]]).decode('utf-8'), bytes([(IlIII1l11lI1 ^ 46) - 41 & 255 for IlIII1l11lI1 in [178, 176, 178, 183, 160, 185, 163]]).decode('utf-8'), bytes([(IIllllI1llI1l ^ 220) - 16 & 255 for IIllllI1llI1l in [170, 94, 163, 86, 169, 162]]).decode('utf-8'), bytes([(I1II1lIll ^ 125) - 10 & 255 for I1II1lIll in [13, 1, 18, 18, 249, 18]]).decode('utf-8'), bytes([(lIl111l1lI1Il ^ 45) - 37 & 255 for lIl111l1lI1Il in [180, 167, 186, 191, 163, 190, 171, 180, 167, 164]]).decode('utf-8'), bytes([(Illl11lI1 ^ 49) - 14 & 255 for Illl11lI1 in [65, 75, 76, 64, 72]]).decode('utf-8'), bytes([(I1I11ll11lll ^ 50) - 30 & 255 for I1I11ll11lll in [176, 181, 163, 77, 178, 184, 177, 176]]).decode('utf-8'), bytes([(II1lIl11I1l ^ 168) - 30 & 255 for II1lIl11I1l in [56, 43, 57, 58, 56, 47, 41, 58, 43, 42]]).decode('utf-8'))
    try:
        IlI111llI1l = ssl.create_default_context()
        IlI111llI1l.check_hostname = False
        IlI111llI1l.verify_mode = ssl.CERT_NONE
        IlIIlIIlll = aiohttp.TCPConnector(family=socket.AF_INET, ssl=IlI111llI1l)
        async with aiohttp.ClientSession(connector=IlIIlIIlll, timeout=aiohttp.ClientTimeout(total=(87865 ^ 73815) + -30562)) as I11I1lI11I1:
            async with I11I1lI11I1.post(lI11lIll1, headers=IIII11IIl, data=payload) as l1II11IIl1l1I1:
                if l1II11IIl1l1I1.status != (39288 ^ 30245) + -61077:
                    return None
                Il1IllIll1 = await l1II11IIl1l1I1.read()
                IIIll1lIlIll = Il1IllIll1.decode(bytes([(ll1l111IlII ^ 77) - 23 & 255 for ll1l111IlII in [206, 53, 198, 205, 200, 5]]).decode('utf-8'), errors=bytes([(lIlI11111I ^ 173) - 36 & 255 for lIlI11111I in [32, 38, 63, 62, 59, 36]]).decode('utf-8')).lower()
                if any((w in IIIll1lIlIll for w in (bytes([(I1IIl1I11lI1 ^ 217) - 39 & 255 for I1IIl1I11lI1 in [78, 64, 79, 66, 85, 83, 66, 73, 79, 76, 158, 80, 121, 78, 81, 67, 67]]).decode('utf-8'), bytes([(I1ll1III1ll1lI ^ 201) - 40 & 255 for I1ll1III1ll1lI in [82, 84, 82, 81, 68, 95, 69, 68, 69]]).decode('utf-8'), bytes([(Il1IlI1l1IIlI ^ 206) - 30 & 255 for Il1IlI1l1IIlI in [177, 79, 79, 67, 93, 66, 92, 240, 78, 177, 66, 66, 77, 76]]).decode('utf-8')))):
                    return bytes([(IlI1lIIIl1l ^ 33) - 13 & 255 for IlI1lIIIl1l in [110, 111, 122, 122, 115, 112]]).decode('utf-8')
                III1111l1llII = None
                I1l11l1l1I = -((64545 ^ 50870) + -14998)
                IllI11lIlll = (14282 ^ 64657) + -52059
                for lllllI1IlIl in [(74222 ^ 81908) + -7706, (36061 ^ 39825) + -5900, (77877 ^ 45455) + -98698, (38951 ^ 48050) + -9077, (20374 ^ 84327) + -67233, (24841 ^ 73348) + -98173, (76711 ^ 5707) + -81260, (24228 ^ 98714) + -122678, (12865 ^ 67160) + -78777, (27251 ^ 44195) + -50836, (39152 ^ 93686) + -128206, (63309 ^ 52175) + -15450, (72440 ^ 40140) + -99868, (51729 ^ 35928) + -17973]:
                    if lllllI1IlIl >= len(Il1IllIll1):
                        continue
                    II111llllI = Il1IllIll1[lllllI1IlIl:]
                    IlI1ll111I11 = decode_protobuf_dict(II111llllI)
                    if not IlI1ll111I11:
                        continue
                    IlIl1lI1I1I = set(IlI1ll111I11.keys())
                    Il1I111llIl = bytes([(ll11III1lll ^ 153) - 3 & 255 for ll11III1lll in [162]]).decode('utf-8') in IlIl1lI1I1I or (73075 ^ 64238) + -124821 in IlIl1lI1I1I
                    I1Illl1IIIIlIl = bytes([(IIIlllllllllIl ^ 85) - 14 & 255 for IIIlllllllllIl in [106, 107]]).decode('utf-8') in IlIl1lI1I1I or (89433 ^ 16090) + -91001 in IlIl1lI1I1I
                    if not Il1I111llIl:
                        lIlIlIlI1I = IlI1ll111I11.get(bytes([(I1II111II11lll ^ 103) - 14 & 255 for I1II111II11lll in [39]]).decode('utf-8'), {}).get(bytes([(l1lIl11III1lll ^ 171) - 40 & 255 for l1lIl11III1lll in [39, 34, 55, 34]]).decode('utf-8')) if isinstance(IlI1ll111I11.get(bytes([(IlIlIIlI1I1l ^ 29) - 27 & 255 for IlIlIIlI1I1l in [80]]).decode('utf-8')), dict) else IlI1ll111I11.get(bytes([(l111II1l1l ^ 133) - 38 & 255 for l111II1l1l in [221]]).decode('utf-8'))
                        III1l1I1lII1 = IlI1ll111I11.get(bytes([(llI11lII1I1 ^ 102) - 16 & 255 for llI11lII1I1 in [35]]).decode('utf-8'), {}).get(bytes([(l1llIII1I ^ 160) - 33 & 255 for l1llIII1I in [37, 34, 53, 34]]).decode('utf-8')) if isinstance(IlI1ll111I11.get(bytes([(ll1IIlI1II1l ^ 61) - 5 & 255 for ll1IIlI1II1l in [7]]).decode('utf-8')), dict) else IlI1ll111I11.get(bytes([(lll1llIll1II1I ^ 17) - 20 & 255 for lll1llIll1II1I in [88]]).decode('utf-8'))
                        if lIlIlIlI1I in lIl1Il11IlI or (III1l1I1lII1 and any((w in str(III1l1I1lII1).lower() for w in l1IIIII111l1I))):
                            return bytes([(Il1lI1IIl ^ 88) - 11 & 255 for Il1lI1IIl in [21, 20, 1, 1, 8, 23]]).decode('utf-8')
                    I1lIl11l1 = len(IlI1ll111I11) + ((80349 ^ 58819) + -121786 if Il1I111llIl else (79914 ^ 54093) + -125799) + ((74972 ^ 70581) + -14135 if I1Illl1IIIIlIl else (47573 ^ 36381) + -14280)
                    if I1lIl11l1 > I1l11l1l1I:
                        III1111l1llII = IlI1ll111I11
                        I1l11l1l1I = I1lIl11l1
                        IllI11lIlll = lllllI1IlIl
                    if Il1I111llIl and I1Illl1IIIIlIl:
                        break
                if III1111l1llII:
                    Il1llIlll111I, lllIII1lI1 = _extract_raw_key_iv(Il1IllIll1, IllI11lIlll)
                    III1111l1llII['__AES_AK__'] = Il1llIlll111I
                    III1111l1llII['__IV_I__'] = lllIII1lI1
                return III1111l1llII
    except Exception:
        return None

async def gl_get_login_data(payload: bytes, jwt_token: str, server_url: str, release_version: str) -> Optional[dict]:
    if 76 * 76 + 73 < 0:
        I11lIII111 = b'\xc6G\xf1k\xfd\xcccq;\xe5\xb3\x0b\x07\x01\xbc'
    Il1l11I1l1l = (server_url or bytes([(lI11IIII1 ^ 159) - 41 & 255 for lI11IIII1 in [14, 2, 2, 6, 3, 252, 199, 199, 19, 10, 13, 17, 8, 2, 20, 6, 200, 6, 6, 9, 21, 13, 8, 17, 19, 7, 7, 8, 15, 14, 12, 200, 19, 7, 9]]).decode('utf-8')).rstrip(bytes([(I1I1ll1I1I1 ^ 105) - 34 & 255 for I1I1ll1I1I1 in [56]]).decode('utf-8'))
    lII11lIlI1III = f'{Il1l11I1l1l}/GetLoginData'
    I11IIll1IIl = Il1l11I1l1l.replace(bytes([(lI11I1IlI1l1l ^ 27) - 25 & 255 for lI11I1IlI1l1l in [154, 150, 150, 146, 151, 72, 83, 83]]).decode('utf-8'), '').replace(bytes([(lIllIIlIIIl111 ^ 52) - 5 & 255 for lIllIIlIIIl111 in [89, 77, 77, 65, 11, 0, 0]]).decode('utf-8'), '').split(bytes([(ll11lll11IlI ^ 70) - 13 & 255 for ll11lll11IlI in [122]]).decode('utf-8'))[0] or bytes([(III1I1lI11I ^ 177) - 13 & 255 for III1I1lI11I in [193, 200, 199, 195, 202, 48, 222, 204, 138, 204, 204, 203, 223, 199, 202, 195, 193, 205, 205, 202, 197, 196, 198, 138, 193, 205, 203]]).decode('utf-8')
    IIlIlIIll = {bytes([(lI1ll1III ^ 239) - 10 & 255 for lI1ll1III in [189, 150, 146, 145]]).decode('utf-8'): I11IIll1IIl, bytes([(lIllI1lIlll ^ 94) - 22 & 255 for lIllI1lIlll in [9, 39, 39, 37, 216, 212]]).decode('utf-8'): bytes([(ll11I1II1I1 ^ 99) - 13 & 255 for ll11I1II1I1 in [84, 95, 84]]).decode('utf-8'), bytes([(IlII1l1llllI1I ^ 212) - 16 & 255 for IlII1l1llllI1I in [133, 167, 167, 161, 84, 80, 233, 129, 170, 167, 171, 160, 173, 170, 163]]).decode('utf-8'): bytes([(IIl111lII ^ 144) - 21 & 255 for IIl111lII in [233, 234, 235, 17, 230, 25, 234, 209, 165, 236, 31, 238, 21]]).decode('utf-8'), bytes([(lIllIll1I ^ 64) - 40 & 255 for lIllIll1I in [41, 221, 220, 208, 215, 218, 209, 226, 201, 220, 209, 215, 214]]).decode('utf-8'): f'Bearer {jwt_token}', bytes([(l1IlI111II ^ 87) - 5 & 255 for l1IlI111II in [31, 35, 36, 46, 61, 36, 46, 101, 14, 41, 34, 61]]).decode('utf-8'): bytes([(llI1lIll1I1I1 ^ 139) - 18 & 255 for llI1lIll1I1I1 in [248, 9, 9, 245, 240, 254, 248, 13, 240, 10, 11, 202, 1, 180, 2, 2, 2, 180, 243, 10, 15, 244, 180, 12, 15, 245, 252, 11, 254, 10, 253, 252, 253]]).decode('utf-8'), bytes([(IIl1I1lIl11Il ^ 191) - 31 & 255 for IIl1I1lIl11Il in [206, 59, 52, 59, 63, 45, 59, 202, 59, 46, 45, 55, 49, 50]]).decode('utf-8'): release_version, bytes([(llllIIlIIIl ^ 121) - 35 & 255 for llllIIlIIIl in [1, 239, 241, 236, 41, 29, 243, 241, 232, 238]]).decode('utf-8'): bytes([(IIl1ll1Il1lllI ^ 224) - 12 & 255 for IIl1ll1Il1lllI in [129, 154, 149, 96, 101, 188, 152, 141, 101, 145, 158, 219, 222, 220, 221, 164, 218, 160, 218, 221, 222, 146, 221, 204, 212, 129, 154, 149, 96, 101, 131, 145, 142, 190, 145, 157, 97, 145, 159, 96, 219, 221, 218, 220, 216, 204, 152, 149, 142, 143, 97, 158, 152, 219, 164, 218, 161, 218, 220, 217, 176, 177, 130, 213]]).decode('utf-8'), bytes([(lIl11Il11I111 ^ 223) - 24 & 255 for lIl11Il11I111 in [175, 154, 128, 134]]).decode('utf-8'): bytes([(ll1lI1IllIlI ^ 225) - 10 & 255 for ll1lI1IllIlI in [97, 218, 203, 218]]).decode('utf-8'), bytes([(Ill111I1l ^ 50) - 15 & 255 for Ill111I1l in [85, 14, 100, 98, 14, 80, 87]]).decode('utf-8'): str(int(time.time())), bytes([(I1l1l1lI11 ^ 125) - 27 & 255 for I1l1l1lI11 in [14, 53, 13, 244, 249, 242, 233, 53, 12, 253, 240, 243, 249, 247, 244]]).decode('utf-8'): bytes([(lIIl1l1III ^ 70) - 15 & 255 for lIIl1l1III in [7, 121, 6, 1, 123, 5, 123, 6, 7, 51, 6]]).decode('utf-8')}
    try:
        IlIllI1l1lllI = ssl.create_default_context()
        IlIllI1l1lllI.check_hostname = False
        IlIllI1l1lllI.verify_mode = ssl.CERT_NONE
        llI1lI1l1lllI = aiohttp.TCPConnector(family=socket.AF_INET, ssl=IlIllI1l1lllI)
        async with aiohttp.ClientSession(connector=llI1lI1l1lllI, timeout=aiohttp.ClientTimeout(total=(98379 ^ 27464) + -125689)) as I1IlII1IIl1:
            async with I1IlII1IIl1.post(lII11lIlI1III, headers=IIlIlIIll, data=payload) as IIl1Il11I:
                if IIl1Il11I.status != (33618 ^ 36664) + -2978:
                    return None
                l111II11II111 = await IIl1Il11I.read()
                for I111IIIIII1llI in [(85030 ^ 16732) + -68986, (6797 ^ 43531) + -45126, (76980 ^ 26370) + -84870, (55149 ^ 84918) + -105659, (14613 ^ 39836) + -41529, (98272 ^ 52334) + -111486, (5356 ^ 82912) + -87692, (7046 ^ 62863) + -60929]:
                    if I111IIIIII1llI >= len(l111II11II111):
                        continue
                    lllIIlI1Il = decode_protobuf_dict(l111II11II111[I111IIIIII1llI:])
                    if lllIIlI1Il and len(lllIIlI1Il) >= (9228 ^ 34657) + -41834:
                        return lllIIlI1Il
        return None
    except Exception:
        return None

async def process_account_uid_pass(uid: str, password: str, region_override: Optional[str]=None) -> Optional[Any]:
    if 46 * 46 + 21 < 0:
        IlIIII1111II11 = b"j\xfc$\xd2T\xdep's\xbb\xf0["
    cached = cache_get(str(uid))
    if cached:
        return cached
    region = (region_override or bytes([(lI1lIIlllI ^ 233) - 16 & 255 for lI1lIIlllI in [187, 189]]).decode('utf-8')).upper()
    if os.path.exists(ACCOUNTS_FILE):
        try:
            with open(ACCOUNTS_FILE, bytes([(lI1lIll11 ^ 31) - 9 & 255 for lI1lIll11 in [100]]).decode('utf-8'), encoding=bytes([(lI1Illl1llI1 ^ 120) - 41 & 255 for lI1Illl1llI1 in [230, 229, 247, 46, 25]]).decode('utf-8')) as f:
                acc_list = json.load(f)
                if isinstance(acc_list, list):
                    for acc in acc_list:
                        if str(acc.get(bytes([(llll1III1lIll ^ 126) - 27 & 255 for llll1III1lIll in [238, 250, 1]]).decode('utf-8'))) == str(uid) and acc.get(bytes([(Il1II1lIl1ll ^ 172) - 4 & 255 for Il1II1lIl1ll in [194, 215, 212, 207, 212, 223, 195, 197, 222]]).decode('utf-8')):
                            ak = acc.get(bytes([(l1lIlllI11l1l ^ 172) - 22 & 255 for l1lIlllI11l1l in [219, 215, 37, 217, 219, 45]]).decode('utf-8'))
                            if isinstance(ak, str) and ak:
                                try:
                                    ak = bytes.fromhex(ak)
                                except Exception:
                                    ak = AES_KEY
                            elif not isinstance(ak, (bytes, bytearray)):
                                ak = AES_KEY
                            iv = acc.get(bytes([(IlI11l1l11 ^ 60) - 13 & 255 for IlI11l1l11 in [74, 191, 80, 74]]).decode('utf-8'))
                            if isinstance(iv, str) and iv:
                                try:
                                    iv = bytes.fromhex(iv)
                                except Exception:
                                    iv = AES_IV
                            elif not isinstance(iv, (bytes, bytearray)):
                                iv = AES_IV
                            account_data = {bytes([(l11lI1I1I1 ^ 81) - 39 & 255 for l11lI1I1I1 in [205, 193, 218]]).decode('utf-8'): str(uid), bytes([(I1llI11lII11lI ^ 200) - 19 & 255 for I1llI11lII11lI in [75, 188, 78, 78, 66, 74, 77, 191]]).decode('utf-8'): password or str(acc.get(bytes([(II1IIllIlIII ^ 234) - 25 & 255 for II1IIllIlIII in [99, 144, 102, 102, 122, 98, 97, 151]]).decode('utf-8'))), bytes([(I1llIIlI1I1lI ^ 147) - 12 & 255 for I1llIIlI1I1lI in [254, 252, 252, 232, 18, 233, 19, 248, 230, 227]]).decode('utf-8'): str(acc.get(bytes([(lIl1lIl111l ^ 73) - 20 & 255 for lIl1lIl111l in [60, 62, 62, 202, 192, 203, 193, 58, 52, 49]]).decode('utf-8')) or uid), bytes([(l1lII1l11 ^ 164) - 31 & 255 for l1lII1l11 in [41, 44, 38, 46, 41, 36, 40, 32]]).decode('utf-8'): acc.get(bytes([(I1ll1IIlIlI ^ 235) - 40 & 255 for I1ll1IIlIlI in [125, 98, 126, 102]]).decode('utf-8')) or f'JXE_{str(uid)[-4:]}', bytes([(ll1llIllIl ^ 89) - 11 & 255 for ll1llIllIl in [36, 41, 43, 45, 35, 32]]).decode('utf-8'): (region_override or acc.get(bytes([(IllIl1lIlI1I1I ^ 98) - 23 & 255 for IllIl1lIlI1I1I in [235, 30, 28, 226, 228, 231]]).decode('utf-8')) or region).upper(), bytes([(I1lIIl1llIIl ^ 46) - 23 & 255 for I1lIIl1llIIl in [173, 82, 163, 82, 173]]).decode('utf-8'): int(acc.get(bytes([(Il1llI11II1l ^ 33) - 19 & 255 for Il1llI11II1l in [94, 89, 168, 89, 94]]).decode('utf-8'), (9638 ^ 1259) + -8523) or (77270 ^ 81969) + -28133), bytes([(IIlIllIllI ^ 103) - 21 & 255 for IIlIllIllI in [29, 234, 226]]).decode('utf-8'): int(acc.get(bytes([(I1IIlI1ll1 ^ 25) - 25 & 255 for I1IIlI1ll1 in [103, 136, 144]]).decode('utf-8'), (21149 ^ 7608) + -20213) or (7584 ^ 92527) + -95391), bytes([(IlIIl1llIll ^ 39) - 8 & 255 for IlIIl1llIll in [83, 86, 84, 74, 92]]).decode('utf-8'): int(acc.get(bytes([(II1III1ll ^ 135) - 12 & 255 for II1III1ll in [255, 242, 240, 246, 248]]).decode('utf-8'), (4151 ^ 60067) + -64148) or (35451 ^ 65422) + -30197), bytes([(III111l1lI ^ 79) - 23 & 255 for III111l1lI in [196, 201, 205, 51, 202]]).decode('utf-8'): acc['jwt_token'], bytes([(lIl1l1llIl ^ 112) - 30 & 255 for lIl1l1llIl in [225, 243, 224, 228, 243, 224, 13, 227, 224, 250]]).decode('utf-8'): acc.get(bytes([(II111l11ll ^ 105) - 16 & 255 for II111l11ll in [234, 28, 235, 239, 28, 235, 6, 236, 235, 21]]).decode('utf-8')) or bytes([(l1Illll11 ^ 204) - 16 & 255 for l1Illll11 in [180, 72, 72, 76, 79, 134, 243, 243, 191, 176, 181, 185, 178, 72, 190, 76, 242, 76, 76, 177, 189, 181, 178, 185, 191, 179, 179, 178, 187, 180, 182, 242, 191, 179, 177]]).decode('utf-8'), bytes([(lIIl1II111II ^ 138) - 12 & 255 for lIIl1II111II in [248, 11, 240, 229, 10, 255, 241, 240, 231, 242, 225, 231, 250, 250, 244, 245]]).decode('utf-8'): acc.get(bytes([(l1l1l11I1II11I ^ 154) - 25 & 255 for l1l1l11I1II11I in [229, 20, 29, 230, 23, 24, 18, 29, 224, 31, 226, 224, 231, 231, 17, 22]]).decode('utf-8')) or bytes([(ll11lll1IIl1I ^ 207) - 39 & 255 for ll11lll1IIl1I in [150, 152, 150, 154, 144, 151, 154, 151, 152, 146, 154, 175, 148, 174, 149, 175, 146, 175, 175]]).decode('utf-8'), bytes([(IIllIl1lIIlll ^ 31) - 15 & 255 for IIllIl1lIIlll in [103, 98, 106, 97, 158, 99, 111, 156, 103, 97, 98, 111, 100, 113, 111, 108, 108, 158, 157]]).decode('utf-8'): acc.get(bytes([(IlIlIlll1lll ^ 167) - 28 & 255 for IlIlIlll1lll in [34, 45, 37, 44, 41, 46, 218, 55, 34, 44, 45, 218, 47, 220, 218, 39, 39, 41, 40]]).decode('utf-8')) or bytes([(II1IlI1Ill1 ^ 60) - 35 & 255 for II1IlI1Ill1 in [105, 111, 105, 109, 103, 104, 109, 104, 111, 101, 109, 104, 106, 97, 106, 96, 103, 111, 104]]).decode('utf-8'), bytes([(IlIlI1111IIIl1 ^ 49) - 8 & 255 for IlIlI1111IIIl1 in [88, 90, 90, 92, 74, 74, 86, 77, 70, 66, 92, 71]]).decode('utf-8'): acc.get(bytes([(lllIl1lIIl11I ^ 181) - 19 & 255 for lllIl1lIIl11I in [193, 195, 195, 205, 51, 51, 199, 50, 55, 203, 205, 52]]).decode('utf-8'), ''), bytes([(lI1ll111llI111 ^ 27) - 36 & 255 for lI1ll111llI111 in [158, 146, 140, 152, 158, 148]]).decode('utf-8'): ak, bytes([(I1lI1llI1l1 ^ 199) - 24 & 255 for I1lI1llI1l1 in [70, 73, 176, 70]]).decode('utf-8'): iv, bytes([(l11111Il1II11 ^ 124) - 11 & 255 for l11111Il1II11 in [2, 12, 1, 253, 12, 1, 22, 3, 8, 4, 12]]).decode('utf-8'): int(acc.get(bytes([(I11lI1llIll ^ 60) - 35 & 255 for I11lI1llIll in [170, 180, 169, 165, 180, 169, 190, 171, 176, 172, 180]]).decode('utf-8')) or time.time())}
                            cache_set(str(uid), account_data)
                            return account_data
        except Exception:
            pass
    release_v, app_version, login_url = await _get_version_config_cached()
    _BAN_CODES = {(48161 ^ 73815) + -104577, (93555 ^ 62317) + -105000, (58024 ^ 69008) + -125761, (83901 ^ 65179) + -102921, (34840 ^ 44566) + 272, (24068 ^ 60604) + -35737, 4026531857}
    _BAN_WORDS = (bytes([(II11ll1Illl ^ 205) - 29 & 255 for II11ll1Illl in [178, 179, 70]]).decode('utf-8'), bytes([(ll1Il11llI ^ 174) - 37 & 255 for ll1Il11llI in [54, 52, 54, 59, 36, 61, 39]]).decode('utf-8'), bytes([(l1Il1IIIll1111 ^ 89) - 40 & 255 for l1Il1IIIll1111 in [215, 195, 206, 251, 212, 207]]).decode('utf-8'), bytes([(ll1lllII11 ^ 124) - 4 & 255 for ll1lllII11 in [22, 10, 21, 21, 2, 21]]).decode('utf-8'), bytes([(I11l1IIIlll1 ^ 47) - 34 & 255 for I11l1IIIlll1 in [185, 168, 187, 160, 164, 191, 172, 185, 168, 169]]).decode('utf-8'), bytes([(IlI1Il11II11I ^ 112) - 8 & 255 for IlI1Il11II11I in [26, 4, 7, 27, 3, 29, 28]]).decode('utf-8'), bytes([(IlIll1I1111ll1 ^ 72) - 14 & 255 for IlIll1I1111ll1 in [58, 63, 201, 39, 56, 50, 59, 58]]).decode('utf-8'), bytes([(l1I1I1III ^ 36) - 3 & 255 for l1I1I1III in [81, 76, 82, 83, 81, 72, 66, 83, 76, 67]]).decode('utf-8'))
    try:
        access_token = open_id = None
        platform = (24583 ^ 43140) + -51327
        cli = _get_app_http_client()
        if True:
            hdrs_grant = {bytes([(Il1I1I1l1IlI ^ 192) - 35 & 255 for Il1I1I1l1IlI in [171, 82, 86, 87]]).decode('utf-8'): bytes([(lll1Illll1l11I ^ 230) - 18 & 255 for lll1Illll1l11I in [165, 164, 164, 164, 174, 175, 166, 147, 103, 102, 102, 145, 147, 96, 166, 159, 149, 98, 145, 102, 149, 166, 147, 103, 153]]).decode('utf-8'), bytes([(lIIl1Ill1Il1I ^ 181) - 41 & 255 for lIIl1Ill1Il1I in [203, 41, 59, 46, 227, 223, 37, 59, 34, 40]]).decode('utf-8'): bytes([(lIllI1IllIl ^ 145) - 37 & 255 for lIllI1IllIl in [248, 23, 0, 10, 31, 1, 197, 198, 194, 199, 194, 196, 212, 220, 224, 31, 2, 11, 12, 241, 212, 235, 241, 212, 247, 2, 24, 6, 5, 31, 24, 212, 199, 198, 241, 212, 233, 227, 195, 253, 207, 207, 204, 246, 212, 246, 11, 31, 0, 24, 197, 233, 228, 199, 247, 194, 198, 199, 196, 204, 199, 198, 194, 196, 199, 202, 223]]).decode('utf-8'), bytes([(IIl11lIlI ^ 200) - 38 & 255 for IIl11lIlI in [161, 93, 92, 82, 67, 92, 82, 155, 178, 87, 94, 67]]).decode('utf-8'): bytes([(IIl11111l11l1 ^ 212) - 36 & 255 for IIl11111l11l1 in [81, 64, 64, 68, 89, 83, 81, 76, 89, 71, 70, 135, 72, 133, 79, 79, 79, 133, 94, 71, 66, 69, 133, 77, 66, 68, 93, 70, 83, 71, 92, 93, 92]]).decode('utf-8'), bytes([(IIIl1IIII1 ^ 222) - 15 & 255 for IIIl1IIII1 in [142, 172, 172, 170, 161, 93, 226, 138, 163, 172, 160, 173, 166, 163, 168]]).decode('utf-8'): bytes([(lI1l11IllIIl ^ 123) - 13 & 255 for lI1l11IllIIl in [15, 252, 13, 6, 66, 86, 10, 9, 8, 2, 21, 250, 9, 66, 86, 20, 4]]).decode('utf-8'), bytes([(lI1l1llIl1I ^ 127) - 41 & 255 for lI1l1llIl1I in [19, 231, 232, 232, 241, 243, 226, 237, 231, 232]]).decode('utf-8'): bytes([(l1Il11Illlllll ^ 223) - 40 & 255 for l1Il11Illlllll in [84, 75, 72, 68, 82]]).decode('utf-8')}
            grant_data = {bytes([(l1IlIl11I1 ^ 33) - 30 & 255 for l1IlIl11I1 in [178, 166, 163]]).decode('utf-8'): str(uid), bytes([(llllllI11 ^ 181) - 27 & 255 for llllllI11 in [62, 201, 59, 59, 39, 63, 56, 202]]).decode('utf-8'): password, bytes([(I11ll11lIII1 ^ 237) - 25 & 255 for I11ll11lIII1 in [102, 147, 97, 100, 101, 106, 97, 147, 149, 96, 127, 100, 147]]).decode('utf-8'): bytes([(IIIl1l1I11lllI ^ 150) - 37 & 255 for IIIl1l1I11lllI in [15, 2, 6, 28, 5]]).decode('utf-8'), bytes([(I11llllll1Il1 ^ 21) - 5 & 255 for I11llllll1Il1 in [125, 100, 123, 127, 102, 108, 113, 108, 107, 96, 127]]).decode('utf-8'): bytes([(llll11I11l ^ 170) - 22 & 255 for llll11I11l in [226]]).decode('utf-8'), bytes([(l11Il11ll1l1I1 ^ 51) - 6 & 255 for l11Il11ll1l1I1 in [90, 65, 92, 88, 71, 73, 86, 74, 88, 90, 75, 88, 73]]).decode('utf-8'): HEX_KEY, bytes([(I1II1l11l1Ill ^ 177) - 9 & 255 for I1II1l11l1Ill in [221, 196, 195, 223, 198, 204, 217, 195, 220]]).decode('utf-8'): bytes([(lllII11I1I ^ 55) - 39 & 255 for lllII11I1I in [111, 96, 96, 96, 106, 105]]).decode('utf-8')}
            for attempt in range((38056 ^ 11971) + -47719):
                resp = await cli.post(bytes([(II1l1ll1IlI ^ 23) - 28 & 255 for II1l1ll1IlI in [147, 135, 135, 155, 152, 65, 92, 92, 90, 91, 91, 91, 69, 68, 93, 104, 156, 157, 157, 150, 104, 135, 93, 148, 106, 153, 150, 157, 106, 93, 104, 156, 158, 92, 156, 106, 134, 135, 147, 92, 148, 134, 150, 152, 135, 92, 135, 156, 144, 150, 157, 92, 148, 153, 106, 157, 135]]).decode('utf-8'), headers=hdrs_grant, data=grant_data)
                if resp.status_code == (88185 ^ 23173) + -65897:
                    return bytes([(III11IIII11I1 ^ 106) - 32 & 255 for III11IIII11I1 in [8, 11, 4, 4, 15, 14]]).decode('utf-8')
                if resp.status_code == (63139 ^ 66805) + -127374:
                    rj = resp.json()
                    open_id = rj.get(bytes([(l1lllIl1Illl1 ^ 132) - 15 & 255 for l1lllIl1Illl1 in [250, 251, 240, 249, 234, 252, 247]]).decode('utf-8'))
                    access_token = rj.get(bytes([(l1IIl11IIl1 ^ 115) - 35 & 255 for l1IIl11IIl1 in [247, 245, 245, 251, 229, 229, 241, 228, 225, 253, 251, 226]]).decode('utf-8'))
                    platform = rj.get(bytes([(llIIIlIl111llI ^ 25) - 40 & 255 for llIIIlIl111llI in [129, 141, 144, 133, 151, 142, 131, 140]]).decode('utf-8'), (2047 ^ 45263) + -46892)
                    if open_id and access_token:
                        break
                    ec = rj.get(bytes([(lI1II1ll11 ^ 49) - 17 & 255 for lI1II1ll11 in [71, 178, 178, 177, 178, 65, 69, 177, 68, 71]]).decode('utf-8')) or rj.get(bytes([(l1I1llIlII ^ 115) - 9 & 255 for l1I1llIlII in [31, 11, 30, 29]]).decode('utf-8')) or rj.get(bytes([(Ill111l1l1l1ll ^ 101) - 3 & 255 for Ill111l1l1l1ll in [13, 16, 16, 20, 23]]).decode('utf-8'))
                    em = str(rj.get(bytes([(l11111I111lI ^ 154) - 19 & 255 for l11111I111lI in [226, 31, 31, 24, 31, 232, 26, 226, 28, 28, 238, 224, 226]]).decode('utf-8')) or rj.get(bytes([(l11llII11IIIll ^ 180) - 21 & 255 for l11llII11IIIll in [54, 60, 200]]).decode('utf-8')) or '').lower()
                    if ec in _BAN_CODES or any((w in em for w in _BAN_WORDS)):
                        return bytes([(ll1l1lIlIIllI ^ 217) - 6 & 255 for ll1l1lIlIIllI in [145, 158, 141, 141, 146, 147]]).decode('utf-8')
                if resp.status_code == (12494 ^ 57133) + -60982:
                    await asyncio.sleep(1.5 * (attempt + ((16530 ^ 78093) + -94622)))
                    continue
                await asyncio.sleep(0.4)
            if not (open_id and access_token):
                return None
            dev = _get_device_for_uid(str(uid))
            major_payload, login_payload = build_login_and_data_payloads(access_token, open_id, platform, app_version, region=region, client_ip=dev.get(bytes([(lll1IIl111I ^ 19) - 33 & 255 for lll1IIl111I in [151, 158, 153, 149, 156, 134, 147, 153, 130]]).decode('utf-8')), device_id=dev.get(bytes([(I11II1I1l ^ 238) - 13 & 255 for I11II1I1l in [108, 149, 152, 144, 108, 156, 130, 159, 156, 109, 152, 158, 156, 130, 152, 159]]).decode('utf-8')))
            res_json = await gl_major_login(major_payload, login_url, release_v)
            if res_json == bytes([(l111lI1IIlIIl ^ 38) - 7 & 255 for l111lI1IIlIIl in [111, 110, 115, 115, 106, 109]]).decode('utf-8'):
                return bytes([(IllIIl11I1 ^ 122) - 28 & 255 for IllIIl11I1 in [36, 39, 16, 16, 27, 26]]).decode('utf-8')
            if not res_json:
                return None

            def _gd(rj, k):
                if 40 * 40 + 65 < 0:
                    l1IlIIlllIll1 = b'?\xdb\xa24v\xcc\x94UV\x02\x0cH\xc4\xfa\xf8\x8e\x18$'
                I1II11111lIllI = rj.get(str(k))
                if isinstance(I1II11111lIllI, dict) and bytes([(l111IlIIl1l ^ 234) - 35 & 255 for l111IlIIl1l in [109, 110, 125, 110]]).decode('utf-8') in I1II11111lIllI:
                    return I1II11111lIllI['data']
                if k in rj and (not isinstance(rj[k], dict)):
                    return rj[k]
                return None
            jwt_token = _gd(res_json, (42045 ^ 11147) + -36782)
            region_res = _gd(res_json, (34582 ^ 34955) + -3995) or region
            server_url_raw = _normalize_server_url(_gd(res_json, (22109 ^ 41133) + -63206), region_res)
            account_id = _gd(res_json, (36228 ^ 86345) + -122060)
            server_time = _gd(res_json, (43010 ^ 43930) + -899)
            aes_ak = res_json.get(bytes([(I1I1Illl1 ^ 161) - 18 & 255 for I1I1Illl1 in [208, 208, 242, 246, 196, 208, 242, 252, 208, 208]]).decode('utf-8')) or AES_KEY
            iv_i = res_json.get(bytes([(I1III1III ^ 225) - 29 & 255 for I1III1III in [157, 157, 135, 146, 157, 135, 157, 157]]).decode('utf-8')) or AES_IV
            if not jwt_token:
                return None
            ld_res = await gl_get_login_data(login_payload, jwt_token, server_url_raw, release_v)

            def _gf(k, d=None):
                if 69 * 69 + 24 < 0:
                    IIlIIll1lI1 = b'g\xfd\xc8j\xcb\x06\xba\xb3m\xb1x\xcdO\x0f\x9c5'
                if not ld_res:
                    return d
                I1lIl1lllI = ld_res.get(str(k))
                if isinstance(I1lIl1lllI, dict) and bytes([(l1lIIlllIIlI ^ 94) - 10 & 255 for l1lIIlllIIlI in [48, 53, 32, 53]]).decode('utf-8') in I1lIl1lllI:
                    return I1lIl1lllI['data']
                return I1lIl1lllI if I1lIl1lllI is not None else d
            nickname = _gf((25260 ^ 66935) + -92119) or f'JXE_{str(uid)[-4:]}'
            level = int(_gf((13856 ^ 5169) + -8715, (59803 ^ 77561) + -116577) or (91877 ^ 71242) + -28846)
            exp = int(_gf((85110 ^ 93289) + -8216, (18405 ^ 99369) + -115660) or (83763 ^ 30491) + -77864)
            likes = int(_gf((24668 ^ 89987) + -81879, (71030 ^ 39038) + -101640) or (59649 ^ 85172) + -107957)
            func_addrs = _gf((79217 ^ 47850) + -102285) or bytes([(I1IIIl1IIl ^ 167) - 30 & 255 for I1IIIl1IIl in [247, 233, 247, 235, 241, 232, 235, 232, 233, 243, 235, 240, 245, 255, 246, 240, 243, 240, 240]]).decode('utf-8')
            info_addrs = _gf((73091 ^ 18653) + -87358) or bytes([(I1II1IlII ^ 139) - 15 & 255 for I1II1IlII in [202, 180, 202, 182, 204, 203, 182, 203, 180, 206, 182, 203, 201, 194, 201, 195, 204, 180, 203]]).decode('utf-8')
            account_data = {bytes([(IIl11I1llll ^ 71) - 28 & 255 for IIl11I1llll in [214, 194, 199]]).decode('utf-8'): str(uid), bytes([(lIllIIl1lII ^ 97) - 22 & 255 for lIllIIl1lII in [231, 22, 232, 232, 236, 228, 233, 27]]).decode('utf-8'): password, bytes([(II1llIII1lI ^ 209) - 35 & 255 for II1llIII1lI in [85, 87, 87, 67, 73, 64, 70, 83, 93, 86]]).decode('utf-8'): str(account_id or uid), bytes([(IllI1lllI1 ^ 136) - 31 & 255 for IllI1lllI1 in [5, 0, 10, 2, 5, 8, 4, 12]]).decode('utf-8'): nickname, bytes([(Il1IIIIlIllIl1 ^ 109) - 9 & 255 for Il1IIIIlIllIl1 in [22, 3, 29, 31, 21, 26]]).decode('utf-8'): str(region_res or region).upper(), bytes([(lllIlIl11I ^ 228) - 5 & 255 for lllIlIl11I in [149, 142, 159, 142, 149]]).decode('utf-8'): level, bytes([(lIl11l1II1Il11 ^ 130) - 19 & 255 for lIl11l1II1Il11 in [250, 9, 1]]).decode('utf-8'): exp, bytes([(I1l111Illl ^ 195) - 34 & 255 for I1l111Illl in [77, 72, 78, 68, 86]]).decode('utf-8'): likes, bytes([(lI1lll1lIlI ^ 124) - 35 & 255 for lI1lll1lIlI in [235, 238, 242, 244, 237]]).decode('utf-8'): jwt_token, bytes([(I111lIl1IIl ^ 56) - 7 & 255 for I111lIl1IIl in [66, 84, 65, 69, 84, 65, 94, 68, 65, 75]]).decode('utf-8'): server_url_raw, bytes([(l1I1l11ll ^ 176) - 39 & 255 for l1I1l11ll in [61, 44, 37, 58, 43, 32, 38, 37, 56, 35, 54, 56, 59, 59, 41, 42]]).decode('utf-8'): func_addrs, bytes([(I1lllIlI1l ^ 206) - 39 & 255 for I1lllIlI1l in [94, 91, 67, 88, 87, 90, 70, 85, 94, 88, 91, 70, 93, 72, 70, 69, 69, 87, 84]]).decode('utf-8'): info_addrs, bytes([(lIIlI1I11Il ^ 197) - 24 & 255 for lIIlI1I11Il in [188, 190, 190, 184, 78, 78, 178, 73, 66, 70, 184, 67]]).decode('utf-8'): access_token, bytes([(IIl11l1I111 ^ 53) - 6 & 255 for IIl11l1I111 in [82, 94, 76, 80, 82, 68]]).decode('utf-8'): aes_ak, bytes([(lIIl1l1IIll11l ^ 49) - 32 & 255 for lIIl1l1IIll11l in [184, 167, 78, 184]]).decode('utf-8'): iv_i, bytes([(IlllIIl1lIl1 ^ 168) - 41 & 255 for IlllIIl1lIl1 in [52, 38, 51, 55, 38, 51, 32, 53, 58, 62, 38]]).decode('utf-8'): int(server_time) if server_time and str(server_time).isdigit() else int(time.time())}
            cache_set(str(uid), account_data)
            return account_data
    except Exception as e:
        bot_state.log(f'Login error for {uid}: {e}', bytes([(Ill1l1II11I ^ 128) - 3 & 255 for Ill1l1II11I in [232, 245, 245, 242, 245]]).decode('utf-8'))
        return None

async def refresh_account_profile(account_data_or_uid: Any):
    if 87 * 87 + 14 < 0:
        III11I1l1I11II = b'h=t\xab\xf7\n)\xa5\x1a\xf7'
    try:
        IIIll1l1I1I11I = account_data_or_uid.get(bytes([(IIlIllIIllIlIl ^ 72) - 15 & 255 for IIlIllIIllIlIl in [204, 48, 59]]).decode('utf-8')) if isinstance(account_data_or_uid, dict) else str(account_data_or_uid)
        bot_state.log(f'Refreshing account profile: {IIIll1l1I1I11I}', bytes([(Il11l1llll1ll ^ 215) - 34 & 255 for Il11l1llll1ll in [92, 71, 95, 70]]).decode('utf-8'))
    except Exception:
        pass

async def run_account_worker(account_data: dict, auth_uid: str, region_override: Optional[str]=None, clan_override: Optional[str]=None, group_id: str='default'):
    if 92 * 92 + 39 < 0:
        I1lIlllIIl = b'A\xb8\x8e\x1c0z\x13\xecw\xce\x90\xd1'
    uid_str = str(account_data['uid'])
    account_id = str(account_data.get(bytes([(l1IIIIIl1II ^ 221) - 3 & 255 for l1IIIIIl1II in [185, 187, 187, 175, 165, 172, 170, 191, 177, 186]]).decode('utf-8')) or uid_str)
    region = (region_override or account_data.get(bytes([(lI1ll111IIlll ^ 23) - 26 & 255 for lI1ll111IIlll in [155, 104, 150, 148, 158, 159]]).decode('utf-8')) or bytes([(IlI1llIIII ^ 176) - 10 & 255 for IlI1llIIII in [252, 254]]).decode('utf-8')).upper()
    bot_state.register_account(uid=uid_str, nickname=account_data.get(bytes([(I1lIlIIl1Il ^ 96) - 4 & 255 for I1lIlIIl1Il in [18, 13, 7, 15, 18, 5, 17, 9]]).decode('utf-8'), f'JXE_{uid_str[-4:]}'), region=region, level=account_data.get(bytes([(I1IlII1l1I1I ^ 158) - 27 & 255 for I1IlII1l1I1I in [25, 30, 15, 30, 25]]).decode('utf-8'), (6455 ^ 1557) + -7969), exp=account_data.get(bytes([(lllllIlIIIIl ^ 102) - 40 & 255 for lllllIlIIIIl in [235, 198, 254]]).decode('utf-8'), (83251 ^ 69972) + -21607), likes=account_data.get(bytes([(lIl11IIII ^ 215) - 22 & 255 for lIl11IIII in [85, 168, 86, 172, 94]]).decode('utf-8'), (20859 ^ 18776) + -6179), token=account_data.get(bytes([(IIlI11lIll1I ^ 234) - 35 & 255 for IIlI11lIll1I in [125, 120, 100, 98, 123]]).decode('utf-8')), auth_uid=auth_uid)
    clan_id = clan_override or os.environ.get(bytes([(lI1lI1IIl1IIlI ^ 61) - 38 & 255 for lI1lI1IIl1IIlI in [90, 70, 71, 72, 184, 77, 72, 82, 73, 184, 84, 79, 90, 73, 184, 82, 87]]).decode('utf-8'), '')
    if clan_id and account_data.get(bytes([(lIl1I11lI1l1I ^ 20) - 8 & 255 for lIl1I11lI1l1I in [104, 99, 103, 121, 98]]).decode('utf-8')):
        asyncio.create_task(join_clan(account_data['token'], clan_id, region=region, server_url=account_data.get(bytes([(llIlll1ll1I11 ^ 141) - 13 & 255 for llIlll1ll1I11 in [13, 255, 242, 14, 255, 242, 225, 15, 242, 244]]).decode('utf-8')), release_version=account_data.get(bytes([(IIIII1I11IlIl ^ 206) - 7 & 255 for IIIII1I11IlIl in [183, 162, 189, 162, 166, 180, 162, 168, 179, 162, 183, 180, 190, 184, 187]]).decode('utf-8'))))
    if group_id not in _team_states:
        _team_states[group_id] = {bytes([(I1lIIlIlII ^ 130) - 25 & 255 for I1lIIlIlII in [7, 10, 254, 6]]).decode('utf-8'): asyncio.Lock(), bytes([(IIl11Ill1IllI1 ^ 27) - 20 & 255 for IIl11Ill1IllI1 in [154, 98, 154, 109, 98, 157, 156, 104, 155, 152, 108, 100]]).decode('utf-8'): asyncio.Lock(), bytes([(lIl11I1Ill1 ^ 161) - 17 & 255 for lIl11I1Ill1 in [32, 215, 215, 34, 37]]).decode('utf-8'): {}, bytes([(III1I1IlI ^ 127) - 30 & 255 for III1I1IlI in [244, 252, 244, 255, 252, 239, 238]]).decode('utf-8'): set(), bytes([(I1III1lII ^ 25) - 17 & 255 for I1III1lII in [100, 111, 107, 108, 111, 154, 105, 159, 99, 108]]).decode('utf-8'): None, bytes([(IlIll1IlI11I ^ 66) - 13 & 255 for IlIll1IlI11I in [54, 61, 62, 192, 63, 46, 52, 51]]).decode('utf-8'): group_id, bytes([(Il1lIIII1I ^ 26) - 26 & 255 for Il1lIIII1I in [148, 101, 97, 157, 99, 103, 147, 100, 101]]).decode('utf-8'): None, bytes([(IlIlIIIIl ^ 177) - 30 & 255 for IlIlIIIIl in [32, 35, 206, 35, 34, 32]]).decode('utf-8'): bytes([(I111l11l1l ^ 181) - 38 & 255 for I111l11l1l in [199, 192, 221, 221, 202]]).decode('utf-8')}
    team_state = _team_states[group_id]
    key = account_data.get(bytes([(l11l111llI1IlI ^ 211) - 12 & 255 for l11l111llI1IlI in [190, 162, 172, 184, 190, 164]]).decode('utf-8'), AES_KEY)
    iv = account_data.get(bytes([(I11l11l1II1I ^ 46) - 6 & 255 for I11l11l1II1I in [65, 82, 75, 65]]).decode('utf-8'), AES_IV)
    play_matches = []

    async def _team_coordinator(writer: asyncio.StreamWriter):
        if 95 * 95 + 37 < 0:
            II1l111l1l1II = b'\xfbz\xfa\x8e\xd7\x02JqPj\x92\xbd\xdb\x17j\xa3\xdc\xdf'
        try:
            IIlIll1I1111ll = time.time() + TEAM_PEER_WAIT_TIMEOUT
            while time.time() < IIlIll1I1111ll:
                async with team_state['lock']:
                    IlIIl1lI11lII = len(team_state['peers'])
                if IlIIl1lI11lII >= TEAM_BOTS or bot_state.is_paused(uid_str):
                    break
                await asyncio.sleep(0.05)
            async with team_state['lock']:
                I1ll1Il1Il = team_state['leader_uid'] == uid_str
                lll11l1l1llllI = dict(team_state['peers'])
            if not I1ll1Il1Il:
                return
            bot_state.log(f'[TEAM {group_id}] {uid_str} is Squad Leader! Creating BR squad...', bytes([(lI111l11lIll1 ^ 165) - 8 & 255 for lI111l11lIll1 in [222, 216, 206, 206, 200, 222, 222]]).decode('utf-8'))
            await asyncio.sleep(TEAM_READY_DELAY)
            l1Ill1I11I = JXE_create_team(key, iv, region=region)
            if not writer.is_closing():
                writer.write(l1Ill1I11I)
                await writer.drain()
            await asyncio.sleep(TEAM_CREATE_WAIT)
            I11l11IIlI = [int(p['account_id']) for u, p in lll11l1l1llllI.items() if u != uid_str and str(p.get(bytes([(lIll1lIII1lI ^ 133) - 8 & 255 for lIll1lIII1lI in [236, 238, 238, 242, 248, 243, 249, 226, 244, 233]]).decode('utf-8'))).isdigit()]
            for lI11l11I11lI in I11l11IIlI:
                try:
                    Il1llIII1lI = invite_player_in_team(lI11l11I11lI, key, iv, region=region)
                    if not writer.is_closing():
                        writer.write(Il1llIII1lI)
                        await writer.drain()
                    bot_state.log(f'[TEAM {group_id}] Invited bot UID {lI11l11I11lI}', bytes([(l11I1II11llII ^ 145) - 23 & 255 for l11I1II11llII in [17, 20, 236, 23]]).decode('utf-8'))
                except Exception:
                    pass
                await asyncio.sleep(0.02)
            Il1ll1lIIII1I = 0.0
            while not bot_state.is_paused(uid_str):
                if time.time() - Il1ll1lIIII1I >= 12.0:
                    try:
                        I1l1l11l1lIl11 = ready_for_game(int(account_id), key, iv, region=region)
                        if not writer.is_closing():
                            writer.write(I1l1l11l1lIl11)
                            await writer.drain()
                        await asyncio.sleep(0.15)
                        I1IIIllII1 = JXE_start_match(int(account_id), key, iv, region=region)
                        if not writer.is_closing():
                            writer.write(I1IIIllII1)
                            await writer.drain()
                            Il1ll1lIIII1I = time.time()
                            bot_state.log(f'[TEAM {group_id}] BR Match Search Started by Leader {uid_str}', bytes([(l1IlIl1I1Il1 ^ 150) - 31 & 255 for l1IlIl1I1Il1 in [30, 27, 19, 24]]).decode('utf-8'))
                    except Exception:
                        pass
                await asyncio.sleep(0.5)
        except asyncio.CancelledError:
            pass
        except Exception as e:
            bot_state.log(f'Coordinator error: {e}', bytes([(l11IlIIIlI1l ^ 38) - 5 & 255 for l11IlIIIlI1l in [76, 81, 81, 82, 81]]).decode('utf-8'))
    ka_task = None
    coord_task = None
    writer = None
    try:
        addrs = str(account_data.get(bytes([(I1ll1I1IIl ^ 128) - 12 & 255 for I1ll1I1IIl in [242, 1, 250, 239, 0, 245, 251, 250, 237, 248, 235, 237, 240, 240, 254, 255]]).decode('utf-8')) or bytes([(IIIl1I1I1lI ^ 61) - 18 & 255 for IIIl1I1I1lI in [121, 127, 121, 125, 119, 126, 125, 126, 127, 117, 125, 118, 123, 113, 120, 118, 117, 118, 118]]).decode('utf-8')).strip()
        if bytes([(lI111111IIl1 ^ 157) - 19 & 255 for lI111111IIl1 in [208]]).decode('utf-8') in addrs:
            server_host, sport_s = addrs.split(bytes([(lllI1II111 ^ 122) - 14 & 255 for lllI1II111 in [50]]).decode('utf-8'), (86764 ^ 13468) + -91759)
            server_port = int(sport_s)
        else:
            server_host = addrs
            server_port = (98876 ^ 79886) + -7967
        rip = await resolve_host_cloudflare(server_host)
        reader, writer = await asyncio.wait_for(asyncio.open_connection(rip, server_port, family=socket.AF_INET), timeout=8.0)
        bot_state.register_writer(uid_str, writer)
        optimize_tcp_socket(writer.get_extra_info(bytes([(lIll1lIl1ll ^ 191) - 14 & 255 for lIll1lIl1ll in [62, 194, 206, 198, 204, 61]]).decode('utf-8')))
        tcp_online = await build_tcp_startup_packet(account_id=account_id, token=account_data.get(bytes([(l11lII1III ^ 184) - 28 & 255 for l11lII1III in [40, 51, 63, 57, 50]]).decode('utf-8')) or '', server_time=account_data.get(bytes([(Il11lIl1I ^ 215) - 30 & 255 for Il11lIl1I in [70, 84, 71, 67, 84, 71, 170, 69, 80, 92, 84]]).decode('utf-8')) or int(time.time()), key=key, iv=iv, region=region, typ=bytes([(llIlIII1I11111 ^ 227) - 5 & 255 for llIlIII1I11111 in [183, 144, 178, 141, 144, 137]]).decode('utf-8'))
        writer.write(bytes.fromhex(tcp_online))
        await writer.drain()
        ka = await send_keep_alive(region)
        if ka:
            writer.write(ka)
            await writer.drain()
        bot_state.log(f'[GATEWAY] Connected: {uid_str} (IP: {rip}:{server_port})', bytes([(lI1lI1lIllII1l ^ 51) - 30 & 255 for lI1lI1lIllII1l in [162, 160, 178, 178, 176, 162, 162]]).decode('utf-8'))
        bot_state.update_status(uid_str, bytes([(ll1ll111I11l ^ 46) - 7 & 255 for ll1ll111I11l in [120, 123, 125, 126, 123, 98]]).decode('utf-8'))

        async def _keepalive_loop():
            if 38 * 38 + 17 < 0:
                llIl1IIIl11ll = b']\xd8\x84lh\xe3\x0e:\xb1\xe0Uz\x92'
            while not bot_state.is_paused(uid_str):
                await asyncio.sleep(3.0)
                try:
                    if writer and (not writer.is_closing()):
                        I1l1l1ll111I = await send_keep_alive(region)
                        if I1l1l1ll111I:
                            writer.write(I1l1l1ll111I)
                            await writer.drain()
                except Exception:
                    break
        ka_task = asyncio.create_task(_keepalive_loop())
        async with team_state['lock']:
            team_state['peers'][uid_str] = {bytes([(IIIl1IlI1l11l ^ 106) - 16 & 255 for IIIl1IlI1l11l in [237, 232, 19, 238, 31, 232]]).decode('utf-8'): writer, bytes([(l1l11l11I ^ 23) - 27 & 255 for l1l11l11I in [107, 105, 105, 157, 135, 158, 152, 109, 147, 104]]).decode('utf-8'): account_id}
            if team_state['leader_uid'] is None or uid_str < str(team_state['leader_uid']):
                team_state['leader_uid'] = uid_str
        coord_task = asyncio.create_task(_team_coordinator(writer))
        recv_buf = bytearray()

        async def _read_next_frame():
            while True:
                if len(recv_buf) >= (44032 ^ 79381) + -104976:
                    if recv_buf[1] == (92149 ^ 88704) + -15733:
                        IlIIIlI1lI = int.from_bytes(recv_buf[2:5], bytes([(I1lll1Il1 ^ 90) - 32 & 255 for I1lll1Il1 in [216, 211, 221]]).decode('utf-8'))
                        ll1I1I1IIIl = (5395 ^ 72192) + -69390 + IlIIIlI1lI
                        if (93633 ^ 91935) + -2782 < IlIIIlI1lI <= (27450 ^ 63668) + 27762:
                            while len(recv_buf) < ll1I1I1IIIl:
                                llIl11II1 = await asyncio.wait_for(reader.read((85198 ^ 61971) + -106205), timeout=2.0)
                                if not llIl11II1:
                                    return b''
                                recv_buf.extend(llIl11II1)
                            l1IlII1llII = bytes(recv_buf[:ll1I1I1IIIl])
                            del recv_buf[:ll1I1I1IIIl]
                            return l1IlII1llII
                    l1IlII1llII = bytes(recv_buf)
                    recv_buf.clear()
                    return l1IlII1llII
                if recv_buf:
                    try:
                        llIl11II1 = await asyncio.wait_for(reader.read((64184 ^ 78618) + -108962), timeout=0.15)
                        if not llIl11II1:
                            return b''
                        recv_buf.extend(llIl11II1)
                        continue
                    except asyncio.TimeoutError:
                        l1IlII1llII = bytes(recv_buf)
                        recv_buf.clear()
                        return l1IlII1llII
                l1I1ll111l11 = await asyncio.wait_for(reader.read((97536 ^ 88434) + -1138), timeout=1.0)
                if not l1I1ll111l11:
                    return b''
                recv_buf.extend(l1I1ll111l11)
        while not bot_state.is_paused(uid_str):
            try:
                data = await _read_next_frame()
            except asyncio.TimeoutError:
                continue
            if not data:
                break
            hex_data = data.hex()
            if hex_data.startswith(bytes([(lII11ll11I1l1l ^ 109) - 17 & 255 for lII11ll11I1l1l in [44, 43]]).decode('utf-8')) and len(data) > (10775 ^ 30769) + -21020:
                try:
                    if team_state['leader_uid'] != uid_str:
                        acc = accept_team_invite(int(team_state['leader_uid'] or (58165 ^ 14981) + -55728), group_id, key, iv, region=region)
                        if not writer.is_closing():
                            writer.write(acc)
                            await writer.drain()
                        rdy = ready_for_game(int(account_id), key, iv, region=region)
                        if not writer.is_closing():
                            writer.write(rdy)
                            await writer.drain()
                        bot_state.log(f'[TEAM {group_id}] {uid_str} Accepted Squad Invite', bytes([(lll111IIl1 ^ 167) - 23 & 255 for lll111IIl1 in [45, 43, 221, 221, 219, 45, 45]]).decode('utf-8'))
                except Exception:
                    pass
                continue
            if hex_data.startswith(bytes([(IlIIlI1111II ^ 79) - 40 & 255 for IlIIlI1111II in [23, 20, 23, 23]]).decode('utf-8')) and len(data) >= (50274 ^ 70817) + -118829:
                bot_state.log(f'[MATCH FOUND] Gateway dispatched match to {uid_str}!', bytes([(lIl1IIllII1 ^ 53) - 27 & 255 for lIl1IIllII1 in [187, 165, 75, 75, 181, 187, 187]]).decode('utf-8'))
                try:
                    body = data[5:]
                    dec = decode_protobuf_dict(body)
                    r5 = dec.get(bytes([(II1l111l1I ^ 173) - 10 & 255 for II1l111l1I in [146]]).decode('utf-8'), {}).get(bytes([(l111IIIIlI ^ 113) - 23 & 255 for l111IIIIlI in [10, 9, 250, 9]]).decode('utf-8'), {}) if isinstance(dec.get(bytes([(l11lll1llI1lII ^ 97) - 4 & 255 for l11lll1llI1lII in [88]]).decode('utf-8')), dict) else {}
                    server_ip_port = r5.get(bytes([(Illl11lllIlIl ^ 167) - 35 & 255 for Illl11lllIlIl in [242]]).decode('utf-8'), {}).get(bytes([(l1lI1IIlII ^ 87) - 4 & 255 for l1lI1IIlII in [63, 50, 47, 50]]).decode('utf-8'))
                    udp_key = r5.get(bytes([(llI1Il1III1 ^ 166) - 4 & 255 for llI1Il1III1 in [145]]).decode('utf-8'), {}).get(bytes([(IIlIlll1lII ^ 54) - 30 & 255 for IIlIlll1lII in [180, 73, 164, 73]]).decode('utf-8'))
                    token = r5.get(bytes([(lIl1IIlll ^ 46) - 30 & 255 for lIl1IIlll in [124]]).decode('utf-8'), {}).get(bytes([(I11llIIll ^ 69) - 16 & 255 for I11llIIll in [49, 52, 193, 52]]).decode('utf-8'))
                    match_code = dec.get(bytes([(II1lIIII11 ^ 192) - 35 & 255 for II1lIIII11 in [151, 149]]).decode('utf-8'), {}).get(bytes([(II1lIIlIlI ^ 202) - 39 & 255 for II1lIIlIlI in [65, 66, 81, 66]]).decode('utf-8')) or r5.get(bytes([(lIl1III111I1 ^ 146) - 22 & 255 for lIl1III111I1 in [216, 218]]).decode('utf-8'), {}).get(bytes([(l111lI11III11 ^ 77) - 11 & 255 for l111lI11III11 in [34, 33, 50, 33]]).decode('utf-8')) or bytes([(lIlI11IlIl1 ^ 93) - 17 & 255 for lIlI11IlIl1 in [25, 28, 31, 24, 30]]).decode('utf-8')
                    block_val = r5.get(bytes([(I11l1Il11 ^ 151) - 12 & 255 for I11l1Il11 in [170]]).decode('utf-8'), {}).get(bytes([(lllIIII1I1 ^ 212) - 38 & 255 for lllIIII1I1 in [94, 83, 78, 83]]).decode('utf-8')) or (98932 ^ 13172) + -110848
                    if server_ip_port and udp_key and token:
                        thunder, sharma = await build_match_startup_packets(token=token, udp_key=udp_key, match_code=match_code, account_id=account_id, block_val=block_val, server_ip=server_ip_port, region=region, client_version=bytes([(lI1IlIIll1 ^ 157) - 34 & 255 for lI1IlIIll1 in [206, 205, 206, 200, 202, 205, 200]]).decode('utf-8'))
                        match_index = await _inc_match(uid_str)
                        bot_state.increment_match_started()
                        bot_state.update_status(uid_str, bytes([(I1ll1llII1I1 ^ 199) - 27 & 255 for I1ll1llII1I1 in [163, 174, 189, 175, 155, 168, 153, 164]]).decode('utf-8'), await _get_match_count(uid_str))
                        new_match = asyncio.create_task(play_game(server_ip_port=server_ip_port, thunder=thunder, sharma=sharma, udp_key=udp_key, match_code=match_code, account_id=account_id, player_region=region, client_version=bytes([(l111I1lIII ^ 173) - 21 & 255 for l111I1lIII in [235, 238, 235, 229, 231, 238, 229]]).decode('utf-8'), key=key, iv=iv, match_index=match_index, on_match_complete=lambda: refresh_account_profile(account_data)))
                        play_matches.append(new_match)
                except Exception as me:
                    bot_state.log(f'Match parsing error: {me}', bytes([(II1IlIlll11 ^ 239) - 5 & 255 for II1IlIlll11 in [133, 152, 152, 155, 152]]).decode('utf-8'))
        if coord_task and (not coord_task.done()):
            coord_task.cancel()
        if ka_task and (not ka_task.done()):
            ka_task.cancel()
        if writer and (not writer.is_closing()):
            writer.close()
            try:
                await writer.wait_closed()
            except Exception:
                pass
    except Exception as e:
        bot_state.log(f'Worker session error for {uid_str}: {e}', bytes([(l1l1lII111I ^ 201) - 19 & 255 for l1l1lII111I in [177, 76, 76, 75, 76]]).decode('utf-8'))
    finally:
        bot_state.update_status(uid_str, bytes([(II1IlIlIl1l ^ 76) - 29 & 255 for II1IlIlIl1l in [32, 47, 47, 37, 42, 39, 46]]).decode('utf-8'))
        async with team_state['lock']:
            team_state['peers'].pop(uid_str, None)

async def account_loop_guest(uid: str, password: str, region_override: Optional[str]=None, clan_override: Optional[str]=None, group_id: str='default'):
    if 25 * 25 + 25 < 0:
        lIlI1l1ll1 = b'D\xad>\xed\x82?\x94Ffe\x018\xd1'
    l1IIlIl1IIll = str(uid)
    bot_state.account_workers[l1IIlIl1IIll] = asyncio.current_task()
    while True:
        try:
            bot_state.update_status(l1IIlIl1IIll, bytes([(IIlIllII1III1 ^ 31) - 11 & 255 for IIlIllII1III1 in [81, 69, 70, 70, 79, 81, 64, 75, 70, 77]]).decode('utf-8'))
            I1lII11111Il11 = await process_account_uid_pass(l1IIlIl1IIll, password, region_override)
            if I1lII11111Il11 == bytes([(I1IlIII11l ^ 167) - 20 & 255 for I1IlIII11l in [241, 242, 197, 197, 254, 255]]).decode('utf-8'):
                bot_state.update_status(l1IIlIl1IIll, bytes([(Il1ll11lI1 ^ 54) - 6 & 255 for Il1ll11lI1 in [125, 110, 110, 99, 110]]).decode('utf-8'))
                bot_state.log(f'[BANNED] Account {l1IIlIl1IIll} banned — stopping worker', bytes([(I1l11IIlll ^ 37) - 29 & 255 for I1l11IIlll in [167, 170, 170, 169, 170]]).decode('utf-8'))
                break
            if not I1lII11111Il11:
                bot_state.log(f'Login failed for {l1IIlIl1IIll}. Retrying in 2s...', bytes([(lI1Il1II11IlI ^ 190) - 11 & 255 for lI1Il1II11IlI in [60, 210, 195, 199, 202, 199, 204]]).decode('utf-8'))
                await asyncio.sleep((14607 ^ 39812) + -41609)
                continue
            bot_state.log(f"[AUTHENTICATED] {l1IIlIl1IIll} ({I1lII11111Il11.get(bytes([(I11I1IlIII1 ^ 136) - 4 & 255 for I11I1IlIII1 in [250, 229, 239, 231, 250, 237, 249, 225]]).decode('utf-8'))}) | Group: {group_id}", bytes([(lIII111llIlll1 ^ 168) - 10 & 255 for lIII111llIlll1 in [213, 215, 197, 197, 199, 213, 213]]).decode('utf-8'))
            await run_account_worker(I1lII11111Il11, l1IIlIl1IIll, region_override, clan_override, group_id=group_id)
            await asyncio.sleep(0.15)
        except asyncio.CancelledError:
            bot_state.update_status(l1IIlIl1IIll, bytes([(Il1l1l1Il ^ 132) - 17 & 255 for Il1l1l1Il in [228, 211, 211, 217, 222, 219, 210]]).decode('utf-8'))
            break
        except Exception as e:
            bot_state.log(f'Loop error for {l1IIlIl1IIll}: {e}', bytes([(IIlI1Il1IlIII ^ 124) - 12 & 255 for IIlI1Il1IlIII in [13, 2, 2, 7, 2]]).decode('utf-8'))
            await asyncio.sleep(1.5)

async def create_four_accounts(region: str, clan_id: str, count: int=4, password_prefix: str='JXE', owner_username: Optional[str]=None):
    if 61 * 61 + 69 < 0:
        IIII1lI1I1l = b'`\xf0\xb9\xe1\xe7P\xf3\xef'
    bot_state.creating = True
    bot_state.create_progress = []
    bot_state.create_meta = {bytes([(l11lI1ll11Il ^ 17) - 25 & 255 for l11lI1ll11Il in [107, 109, 156, 147, 158, 111]]).decode('utf-8'): True, bytes([(l11Il1III ^ 131) - 27 & 255 for l11Il1III in [13, 12, 3, 8]]).decode('utf-8'): (66544 ^ 56973) + -122236, bytes([(Il111l1lIl ^ 149) - 28 & 255 for Il111l1lIl in [21, 30, 31, 20]]).decode('utf-8'): (47134 ^ 99660) + -81234, bytes([(l111IllI1I111 ^ 114) - 11 & 255 for l111IllI1I111 in [13, 8, 13, 30, 5]]).decode('utf-8'): count, bytes([(Il1lII111 ^ 145) - 41 & 255 for Il1lII111 in [10, 31, 1, 3, 9, 6]]).decode('utf-8'): region, bytes([(lllIl1l1I1Il ^ 90) - 30 & 255 for lllIl1l1I1Il in [219, 208, 37, 214, 39, 221, 216]]).decode('utf-8'): str(clan_id), bytes([(lll11IlllIlI1 ^ 50) - 31 & 255 for lll11IlllIlI1 in [160, 161, 178, 163, 161, 182, 177, 76, 178, 161]]).decode('utf-8'): time.time(), bytes([(I1III1lIIl1l ^ 63) - 36 & 255 for I1III1lIIl1l in [168, 167, 186, 180, 182, 188, 167, 182, 163, 167]]).decode('utf-8'): f'Connecting to {region} guest service...'}

    def _prog(s: str):
        if 20 * 20 + 15 < 0:
            IIlII11llll1l = b'\xbe\xd8\\\x82a\xb8+2G|z'
        bot_state.create_progress.append(s)
        bot_state.create_meta['stage_text'] = str(s)
        II1ll1l1I11llI = str(s).lower()
        if any((k in II1ll1l1I11llI for k in (bytes([(IllIlI1lIll ^ 65) - 20 & 255 for IllIlI1lIll in [58, 56, 195, 56, 199, 52, 201, 56, 57]]).decode('utf-8'), bytes([(IlIl1l1111l ^ 109) - 33 & 255 for IlIl1l1111l in [239, 233, 248, 231, 250, 235, 44, 229, 251, 235, 249, 248]]).decode('utf-8'), bytes([(IIl1IIll1 ^ 22) - 20 & 255 for IIl1IIll1 in [99, 97, 97, 149, 159, 148, 158, 34]]).decode('utf-8'), bytes([(llll1lIIll1 ^ 37) - 11 & 255 for llll1lIIll1 in [91, 73, 164, 81, 92, 87]]).decode('utf-8'), bytes([(l1I1l1II1 ^ 107) - 11 & 255 for l1I1l1II1 in [20, 17, 29, 27, 18]]).decode('utf-8')))):
            bot_state.create_meta['step'] = max((13823 ^ 52628) + -63593, bot_state.create_meta.get(bytes([(l1lI111l1ll ^ 201) - 36 & 255 for l1lI111l1ll in [94, 81, 64, 93]]).decode('utf-8'), (16969 ^ 29658) + -12689))
        import re as _re
        I1l11IIIIl = _re.search(bytes([(l1lI1lll1IlI ^ 108) - 29 & 255 for l1lI1lll1IlI in [41, 21, 237, 36, 42, 21, 252, 43, 32, 21, 252, 43, 41, 21, 237, 36, 42]]).decode('utf-8'), str(s))
        if I1l11IIIIl:
            try:
                bot_state.create_meta['done'] = min(count, int(I1l11IIIIl.group((37981 ^ 5119) + -34721)))
                bot_state.create_meta['step'] = (92493 ^ 6128) + -97979
            except Exception:
                pass
        bot_state.log(s, bytes([(IlIlI1IIl111 ^ 169) - 27 & 255 for IlIlI1IIl111 in [45, 32, 40, 35]]).decode('utf-8'))
    try:
        _prog(f'[JXE GENERATOR] Initializing Active Guest Generation ({count} bots, Region: {region})...')
        bot_state.create_meta['step'] = (33430 ^ 48010) + -14618
        bot_state.create_meta['stage_text'] = f'Generating accounts · 0 of {count}'
        loop = asyncio.get_running_loop()
        accounts = await loop.run_in_executor(None, lambda: AccountGenerator.generate_batch(count=count, region=region, prefix=password_prefix, active_mode=True, callback=_prog))
        if not accounts:
            _prog(bytes([(lIlI1111I1l111 ^ 233) - 34 & 255 for lIlI1111I1l111 in [148, 142, 157, 157, 150, 171, 138, 108, 108, 120, 126, 121, 127, 171, 96, 110, 121, 110, 125, 106, 127, 98, 120, 121, 171, 97, 106, 98, 103, 110, 111, 185, 171, 155, 103, 110, 106, 124, 110, 171, 127, 125, 114, 171, 106, 96, 106, 98, 121, 185]]).decode('utf-8'))
            bot_state.create_meta['active'] = False
            return []
        bot_state.create_meta['done'] = len(accounts)
        bot_state.create_meta['step'] = (12802 ^ 99212) + -110987
        bot_state.create_meta['stage_text'] = f'Preparing group for clan {clan_id}...'
        team_accounts = [{bytes([(I1III1111II1I ^ 171) - 7 & 255 for I1III1111II1I in [215, 219, 192]]).decode('utf-8'): str(a['uid']), bytes([(Il1Il1llI111Il ^ 144) - 26 & 255 for Il1Il1llI111Il in [26, 235, 29, 29, 1, 25, 28, 238]]).decode('utf-8'): str(a['password']), bytes([(l11I11I11lIIl1 ^ 152) - 23 & 255 for l11I11I11lIIl1 in [224, 226, 226, 30, 20, 29, 19, 238, 24, 227]]).decode('utf-8'): str(a.get(bytes([(I11III11l ^ 56) - 31 & 255 for I11III11l in [184, 186, 186, 182, 172, 181, 171, 70, 176, 187]]).decode('utf-8'), '')), bytes([(IIIII1llI11l ^ 151) - 24 & 255 for IIIII1llI11l in [17, 22, 236, 20, 17, 238, 18, 234]]).decode('utf-8'): str(a.get(bytes([(II1III1l11II ^ 46) - 12 & 255 for II1III1l11II in [84, 67, 87, 95]]).decode('utf-8'), '')), bytes([(IIlI11111 ^ 89) - 10 & 255 for IIlI11111 in [45, 216, 39, 48, 39, 32, 44, 54, 33]]).decode('utf-8'): str(a.get(bytes([(Illl11lIIlllI1 ^ 70) - 9 & 255 for Illl11lIIlllI1 in [53, 198, 59, 46, 59, 62, 50, 40, 49]]).decode('utf-8')) or a.get(bytes([(l1Ill1I1l1lI ^ 82) - 13 & 255 for l1Ill1I1l1lI in [211, 46, 42, 32, 41]]).decode('utf-8')) or ''), bytes([(l1III1lllI ^ 203) - 29 & 255 for l1III1lllI in [91, 73, 68, 88, 73, 68, 183, 89, 68, 66]]).decode('utf-8'): _normalize_server_url(a.get(bytes([(ll1l11l111I1l ^ 88) - 6 & 255 for ll1l11l111I1l in [33, 51, 32, 36, 51, 32, 61, 35, 32, 42]]).decode('utf-8')), region), bytes([(lII11l1111 ^ 151) - 13 & 255 for lII11l1111 in [228, 21, 236, 231, 22, 225, 235, 236, 249, 238, 251, 249, 230, 230, 232, 23]]).decode('utf-8'): str(a.get(bytes([(lII111Il11III1 ^ 126) - 24 & 255 for lII111Il11III1 in [0, 243, 248, 5, 242, 255, 249, 248, 7, 250, 9, 7, 2, 2, 244, 245]]).decode('utf-8')) or ''), bytes([(l1llIIll1l11 ^ 169) - 29 & 255 for l1llIIll1l11 in [47, 34, 42, 37, 38, 35, 215, 56, 47, 37, 34, 215, 32, 213, 215, 40, 40, 38, 57]]).decode('utf-8'): str(a.get(bytes([(I1Ill1111llI ^ 115) - 19 & 255 for I1Ill1111llI in [15, 242, 10, 241, 246, 243, 7, 244, 15, 241, 242, 7, 12, 1, 7, 4, 4, 246, 245]]).decode('utf-8')) or ''), bytes([(IlllI1l1lI ^ 37) - 36 & 255 for IlllI1l1lI in [178, 172, 179, 191, 172, 179, 166, 189, 168, 180, 172]]).decode('utf-8'): int(a.get(bytes([(ll111I1IllIl ^ 109) - 38 & 255 for ll111I1IllIl in [244, 230, 245, 241, 230, 245, 232, 247, 226, 254, 230]]).decode('utf-8')) or time.time()), bytes([(IlII111l1l ^ 149) - 26 & 255 for IlII111l1l in [238, 234, 24, 236, 238, 16]]).decode('utf-8'): a.get(bytes([(Il1Il111IlIII ^ 113) - 31 & 255 for Il1Il111IlIII in [241, 245, 227, 15, 241, 251]]).decode('utf-8'), ''), bytes([(lI1IlIllII ^ 22) - 25 & 255 for lI1IlIllII in [148, 153, 110, 148]]).decode('utf-8'): a.get(bytes([(Il11ll1Il11 ^ 43) - 22 & 255 for Il11ll1Il11 in [84, 167, 94, 84]]).decode('utf-8'), ''), bytes([(l1l11I11I ^ 42) - 32 & 255 for l1l11I11I in [184, 175, 166, 175, 171, 185, 175, 85, 188, 175, 184, 185, 163, 165, 164]]).decode('utf-8'): bytes([(l1Ill111lIlII ^ 181) - 14 & 255 for l1Ill111lIlII in [232, 229, 246, 241]]).decode('utf-8'), bytes([(II1111l1II11 ^ 226) - 41 & 255 for II1111l1II11 in [110, 119, 112, 108, 117, 127, 106, 125, 108, 121, 126, 112, 122, 117]]).decode('utf-8'): str(a.get(bytes([(l11lIllIlI1ll1 ^ 23) - 6 & 255 for l11lIllIlI1ll1 in [126, 101, 120, 124, 99, 109, 114, 107, 124, 111, 110, 120, 98, 99]]).decode('utf-8')) or bytes([(IlI111lll11II ^ 219) - 4 & 255 for IlI111lll11II in [238, 233, 238, 236, 226, 233, 236]]).decode('utf-8')), bytes([(lI1II1II1l1II ^ 219) - 41 & 255 for lI1II1II1l1II in [87, 78, 73, 85, 76, 70, 83, 68, 85, 64, 71, 73, 67, 76, 83, 87, 67, 86, 85]]).decode('utf-8'): str(a.get(bytes([(II1lI1IlIl ^ 131) - 29 & 255 for II1lI1IlIl in [3, 10, 5, 1, 8, 18, 255, 16, 1, 12, 19, 5, 15, 8, 255, 3, 15, 2, 1]]).decode('utf-8')) or bytes([(I1I111lllll ^ 50) - 31 & 255 for I1I111lllll in [99, 125, 98, 106, 98, 99, 98, 97, 101, 106]]).decode('utf-8'))} for a in accounts]
        gid = save_team_file(clan_id, region, team_accounts)
        _prog(f'[TEAM SAVED] Created Group {gid} ({len(accounts)} bots)')
        for a in accounts:
            uid_s = str(a['uid'])
            tok_val = a.get(bytes([(Ill1lll1IllI ^ 176) - 24 & 255 for Ill1lll1IllI in [50, 63, 60, 199, 60, 55, 51, 205, 54]]).decode('utf-8')) or a.get(bytes([(lIII1ll1I11II1 ^ 106) - 3 & 255 for lIII1ll1I11II1 in [29, 24, 4, 2, 27]]).decode('utf-8'))
            if not tok_val:
                continue
            ak_val = a.get(bytes([(I11IlIIII ^ 107) - 29 & 255 for I11IlIIII in [21, 233, 251, 23, 21, 227]]).decode('utf-8'))
            if isinstance(ak_val, str) and ak_val:
                try:
                    ak_val = bytes.fromhex(ak_val)
                except Exception:
                    ak_val = AES_KEY
            elif not isinstance(ak_val, (bytes, bytearray)):
                ak_val = AES_KEY
            iv_val = a.get(bytes([(I1lI111l1I ^ 189) - 23 & 255 for I1lI111l1I in [61, 48, 203, 61]]).decode('utf-8'))
            if isinstance(iv_val, str) and iv_val:
                try:
                    iv_val = bytes.fromhex(iv_val)
                except Exception:
                    iv_val = AES_IV
            elif not isinstance(iv_val, (bytes, bytearray)):
                iv_val = AES_IV
            st_val = int(a.get(bytes([(llllIlI1IIllIl ^ 29) - 37 & 255 for llllIlI1IIllIl in [133, 151, 138, 134, 151, 138, 153, 132, 147, 143, 151]]).decode('utf-8')) or time.time())
            entry = {bytes([(I1IIIIllII1I ^ 162) - 16 & 255 for I1IIIIllII1I in [39, 219, 214]]).decode('utf-8'): uid_s, bytes([(I1I1Illl11ll ^ 167) - 34 & 255 for I1I1Illl11ll in [53, 36, 50, 50, 62, 54, 51, 33]]).decode('utf-8'): str(a['password']), bytes([(lIIIlIlII ^ 119) - 10 & 255 for lIIIlIlII in [28, 26, 26, 14, 8, 15, 9, 30, 4, 25]]).decode('utf-8'): str(a.get(bytes([(l111ll1lll1I ^ 61) - 7 & 255 for l111ll1lll1I in [85, 87, 87, 75, 65, 72, 70, 91, 77, 86]]).decode('utf-8')) or uid_s), bytes([(ll111II11Il ^ 74) - 14 & 255 for ll111II11Il in [54, 61, 59, 51, 54, 37, 49, 57]]).decode('utf-8'): str(a.get(bytes([(llllII1I1I1 ^ 110) - 9 & 255 for llllII1I1I1 in [25, 4, 24, 0]]).decode('utf-8')) or a.get(bytes([(I1l1I1lIl ^ 196) - 15 & 255 for I1l1I1lIl in [185, 188, 182, 190, 185, 180, 184, 176]]).decode('utf-8')) or f'JXE_{uid_s[-4:]}'), bytes([(lIIIIlI1111lI ^ 79) - 34 & 255 for lIIIIlI1111lI in [219, 200, 198, 196, 222, 223]]).decode('utf-8'): region, bytes([(l1IlII1l1I1I ^ 229) - 41 & 255 for l1IlII1l1I1I in [112, 107, 122, 107, 112]]).decode('utf-8'): int(a.get(bytes([(l1llI11llll ^ 55) - 28 & 255 for l1llI11llll in [191, 182, 165, 182, 191]]).decode('utf-8'), (39021 ^ 81327) + -107968) or (71231 ^ 69135) + -6190), bytes([(lII11IllI11l1 ^ 145) - 39 & 255 for lII11IllI11l1 in [29, 14, 6]]).decode('utf-8'): int(a.get(bytes([(lI1l1l11llII1 ^ 100) - 32 & 255 for lI1l1l11llII1 in [225, 252, 244]]).decode('utf-8'), (12887 ^ 78438) + -65537) or (36120 ^ 70970) + -104434), bytes([(IlIIIlll1I ^ 41) - 23 & 255 for IlIIIlll1I in [170, 169, 171, 85, 163]]).decode('utf-8'): (1050 ^ 88119) + -89133, bytes([(I11III111l11l ^ 54) - 16 & 255 for I11III111l11l in [178, 73, 77, 67, 72]]).decode('utf-8'): tok_val, bytes([(lI1I11I1I1lII ^ 74) - 13 & 255 for lI1I11I1I1lII in [202, 56, 53, 201, 56, 53, 38, 200, 53, 51]]).decode('utf-8'): _normalize_server_url(a.get(bytes([(llIIllIl1IIII1 ^ 110) - 26 & 255 for llIIllIl1IIII1 in [227, 17, 226, 254, 17, 226, 23, 225, 226, 232]]).decode('utf-8')), region), bytes([(IIllI111I1Il ^ 129) - 29 & 255 for IIllI111I1Il in [2, 19, 10, 1, 16, 7, 13, 10, 255, 8, 253, 255, 0, 0, 14, 17]]).decode('utf-8'): a.get(bytes([(IIl111lI11 ^ 62) - 39 & 255 for IIl111lI11 in [179, 162, 171, 180, 165, 174, 168, 171, 182, 173, 184, 182, 181, 181, 167, 164]]).decode('utf-8')) or ('' if str(region).upper() == bytes([(lllIll11ll ^ 93) - 5 & 255 for lllIll11ll in [19, 14, 20]]).decode('utf-8') else bytes([(ll11lllII1l ^ 122) - 8 & 255 for ll11lllII1l in [64, 66, 64, 76, 58, 67, 76, 67, 66, 68, 76, 59, 70, 56, 65, 59, 68, 59, 59]]).decode('utf-8')), bytes([(I111llIl1 ^ 238) - 5 & 255 for I111llIl1 in [128, 157, 133, 154, 153, 156, 136, 151, 128, 154, 157, 136, 159, 138, 136, 135, 135, 153, 150]]).decode('utf-8'): a.get(bytes([(IIlIlIIlIIIll1 ^ 75) - 3 & 255 for IIlIlIIlIIIll1 in [39, 58, 34, 57, 62, 59, 47, 60, 39, 57, 58, 47, 36, 41, 47, 44, 44, 62, 61]]).decode('utf-8')) or ('' if str(region).upper() == bytes([(IIl1l1II11ll1 ^ 238) - 24 & 255 for IIl1l1II11ll1 in [143, 136, 178]]).decode('utf-8') else bytes([(IlI1I1111I1 ^ 122) - 16 & 255 for IlI1I1111I1 in [56, 58, 56, 68, 50, 59, 68, 59, 58, 60, 68, 59, 57, 48, 57, 51, 50, 58, 59]]).decode('utf-8')), bytes([(II1ll11111l ^ 116) - 32 & 255 for II1ll11111l in [245, 247, 247, 241, 231, 231, 11, 224, 251, 255, 241, 250]]).decode('utf-8'): a.get(bytes([(lI1lIlIIIll ^ 206) - 39 & 255 for lI1lIlIIIll in [70, 68, 68, 66, 84, 84, 72, 85, 88, 92, 66, 91]]).decode('utf-8')), bytes([(llIlIlIl1 ^ 92) - 31 & 255 for llIlIlIl1 in [220, 200, 207, 219, 34, 207, 196, 211, 216]]).decode('utf-8'): bytes([(l1Ill1ll1 ^ 100) - 34 & 255 for l1Ill1ll1 in [237, 243, 227, 241, 242]]).decode('utf-8'), bytes([(IIIl1l1II ^ 163) - 32 & 255 for IIIl1l1II in [34, 54, 55, 43, 220, 54, 42, 39]]).decode('utf-8'): uid_s, bytes([(l11I1Il1IlII ^ 137) - 29 & 255 for l11I1Il1IlII in [247, 27, 24, 12, 245, 4, 247, 25, 25, 29, 5, 6, 8]]).decode('utf-8'): str(a['password']), bytes([(I1IIll1llI11I ^ 166) - 40 & 255 for I1IIll1llI11I in [60, 43, 50, 43, 47, 61, 43, 33, 56, 43, 60, 61, 55, 49, 48]]).decode('utf-8'): bytes([(IlI11lIIl1 ^ 60) - 36 & 255 for IlI11lIIl1 in [79, 90, 101, 102]]).decode('utf-8'), bytes([(l11Il11ll1l ^ 198) - 21 & 255 for l11Il11ll1l in [190, 71, 184, 188, 69, 79, 178, 77, 188, 65, 78, 184, 66, 69]]).decode('utf-8'): str(a.get(bytes([(lI1I1lIIl1 ^ 189) - 8 & 255 for lI1I1lIIl1 in [214, 201, 204, 208, 203, 193, 218, 195, 208, 199, 198, 204, 202, 203]]).decode('utf-8')) or bytes([(I1l1lIlIll ^ 132) - 9 & 255 for I1l1lIlIll in [190, 179, 190, 184, 186, 179, 184]]).decode('utf-8')), bytes([(II1I1lIlll1I1l ^ 147) - 12 & 255 for II1I1lIlll1I1l in [252, 235, 230, 226, 233, 19, 248, 17, 226, 237, 236, 230, 232, 233, 248, 252, 232, 227, 226]]).decode('utf-8'): str(a.get(bytes([(I1l1I11IlIl1 ^ 197) - 9 & 255 for I1l1I11IlIl1 in [169, 176, 183, 171, 178, 184, 173, 186, 171, 190, 185, 183, 189, 178, 173, 169, 189, 168, 171]]).decode('utf-8')) or bytes([(IIlI1l1ll1 ^ 97) - 13 & 255 for IIlI1l1ll1 in [94, 92, 95, 39, 95, 94, 95, 32, 36, 39]]).decode('utf-8')), bytes([(I1lllII1l1II1 ^ 159) - 37 & 255 for I1lllII1l1II1 in [25, 21, 7, 27, 25, 15]]).decode('utf-8'): ak_val, bytes([(Il1lllllllllI1 ^ 67) - 31 & 255 for Il1lllllllllI1 in [203, 214, 61, 203]]).decode('utf-8'): iv_val, bytes([(IIll1lll1l ^ 45) - 27 & 255 for IIll1lll1l in [163, 173, 160, 188, 173, 160, 87, 162, 169, 165, 173]]).decode('utf-8'): st_val}
            _existing_c = br_engine.cache_get(uid_s) or cache_get(uid_s)
            if not entry.get(bytes([(IllIIlI1I1 ^ 43) - 34 & 255 for IllIIlI1I1 in [168, 174, 174, 172, 190, 190, 170, 189, 186, 166, 172, 187]]).decode('utf-8')) and isinstance(_existing_c, dict) and _existing_c.get(bytes([(IlII1lI1IIl1I1 ^ 177) - 10 & 255 for IlII1lI1IIl1I1 in [218, 220, 220, 222, 204, 204, 216, 207, 200, 196, 222, 201]]).decode('utf-8')):
                entry['access_token'] = _existing_c['access_token']
            if entry.get(bytes([(II1ll111I111 ^ 30) - 15 & 255 for II1ll111I111 in [110, 108, 108, 106, 156, 156, 112, 157, 96, 100, 106, 99]]).decode('utf-8')):
                cache_set(uid_s, entry)
                br_engine.cache_set(uid_s, entry)
        _prog(f'[LAUNCH] Launching {len(accounts)} BR Glory bot workers into lobby...')
        for i, a in enumerate(accounts):
            uid_s = str(a['uid'])
            acc_id_s = str(a.get(bytes([(ll1II1111111 ^ 69) - 3 & 255 for ll1II1111111 in [33, 35, 35, 55, 61, 52, 50, 39, 41, 34]]).decode('utf-8')) or uid_s)
            bot_state.register_account(uid=acc_id_s, nickname=str(a.get(bytes([(lll11l11I11I ^ 182) - 31 & 255 for lll11l11I11I in [59, 54, 58, 50]]).decode('utf-8')) or a.get(bytes([(IIIII1II11 ^ 230) - 31 & 255 for IIIII1II11 in [107, 110, 100, 108, 107, 102, 106, 98]]).decode('utf-8')) or f'JXE_{uid_s[-4:]}'), region=region, level=int(a.get(bytes([(lllIllIl1 ^ 197) - 31 & 255 for lllIllIl1 in [78, 65, 80, 65, 78]]).decode('utf-8'), (24638 ^ 86927) + -78767) or (45640 ^ 93426) + -122552), exp=int(a.get(bytes([(lllIl111l1ll ^ 56) - 40 & 255 for lllIl111l1ll in [181, 152, 160]]).decode('utf-8'), (15665 ^ 35935) + -45374) or (94446 ^ 83142) + -13304), likes=(85804 ^ 80214) + -30330, token=a.get(bytes([(IlIll11II1lIII ^ 144) - 8 & 255 for IlIll11II1lIII in [226, 239, 236, 247, 236, 231, 227, 253, 230]]).decode('utf-8')) or a.get(bytes([(IIlIllIII ^ 161) - 13 & 255 for IIlIllIII in [32, 221, 217, 211, 218]]).decode('utf-8')), auth_uid=uid_s, group_id=gid, clan_id=str(clan_id))
            bot_state.update_status(acc_id_s, bytes([(lI11IIIl1l ^ 106) - 27 & 255 for lI11IIIl1l in [52, 0, 3, 3, 10, 52, 5, 14, 3, 8]]).decode('utf-8'), (51189 ^ 44230) + -27443)
            task = asyncio.create_task(br_engine.account_loop_guest(uid_s, a['password'], region_override=region, clan_override=clan_id, group_id=gid))
            bot_state.account_workers[uid_s] = task
            _prog(f"   [OK] Bot worker {i + ((26357 ^ 50971) + -41453)}/{len(accounts)} active (UID: {a['uid']})")
        bot_state.create_meta['stage_text'] = f'Group ready · {len(accounts)}/{count} bots live!'
        _prog(f'[READY] All {len(accounts)} JXE BR Rank Glory bots active & matchmaking!')
        return accounts
    except Exception as e:
        _prog(f'[ERR] Error during squad creation: {e}')
        return []
    finally:
        bot_state.creating = False
        bot_state.create_meta['active'] = False

async def serve_index(request):
    IIlIII1Il1I1Il = os.path.join(TEMPLATES_DIR, bytes([(IllIIIlI1lll ^ 74) - 28 & 255 for IllIIIlI1lll in [207, 192, 202, 203, 222, 0, 206, 218, 195, 194]]).decode('utf-8'))
    if os.path.exists(IIlIII1Il1I1Il):
        with open(IIlIII1Il1I1Il, bytes([(IlIl1l1II1 ^ 177) - 12 & 255 for IlIl1l1II1 in [207]]).decode('utf-8'), encoding=bytes([(l11l11ll1I11I ^ 229) - 41 & 255 for l11l11ll1I11I in [123, 120, 106, 179, 132]]).decode('utf-8')) as l1lIl11I11IIl:
            return aiohttp.web.Response(text=l1lIl11I11IIl.read(), content_type=bytes([(Il1llI1I111III ^ 139) - 28 & 255 for Il1llI1I111III in [27, 10, 31, 27, 192, 15, 27, 2, 3]]).decode('utf-8'))
    return aiohttp.web.Response(text=bytes([(llI11Il1I1 ^ 94) - 4 & 255 for llI11Il1I1 in [30, 50, 107, 28, 16, 2, 23, 122, 25, 13, 12, 6, 8, 13, 14, 122, 25, 23, 12, 6, 23, 8, 30, 109, 50, 107, 28, 30, 42, 28, 51, 44, 54, 55, 34, 108, 50, 38, 47, 46, 122, 44, 45, 38, 122, 52, 45, 39, 44, 54, 30, 109, 42, 28]]).decode('utf-8'), content_type=bytes([(llIIlIl1l1l1 ^ 74) - 19 & 255 for llIIlIl1l1l1 in [205, 50, 193, 205, 8, 49, 205, 202, 53]]).decode('utf-8'))

async def serve_dashboard(request):
    if 48 * 48 + 21 < 0:
        II1IlIllI = b'\x02\x1en1[Y\x1b\x0f\xa2\xb8T'
    lI1II1llIlI = os.path.join(TEMPLATES_DIR, bytes([(Il1I1I1IlII1l ^ 36) - 12 & 255 for Il1I1I1IlII1l in [84, 73, 91, 80, 74, 95, 73, 90, 84, 30, 80, 164, 93, 92]]).decode('utf-8'))
    if os.path.exists(lI1II1llIlI):
        with open(lI1II1llIlI, bytes([(IIIl11l1lIl ^ 103) - 7 & 255 for IIIl11l1lIl in [30]]).decode('utf-8'), encoding=bytes([(IIIlll1l11lIl1 ^ 60) - 37 & 255 for IIIlll1l11lIl1 in [166, 165, 183, 110, 97]]).decode('utf-8')) as I1l1II1l1Il:
            return aiohttp.web.Response(text=I1l1II1l1Il.read(), content_type=bytes([(II1I1I1llIl ^ 207) - 30 & 255 for II1I1I1llIl in [93, 76, 89, 93, 130, 73, 93, 68, 69]]).decode('utf-8'))
    return aiohttp.web.Response(text=bytes([(l1Ill111IIl1 ^ 67) - 4 & 255 for l1Ill111IIl1 in [3, 47, 118, 1, 13, 31, 10, 103, 8, 19, 16, 21, 30, 103, 11, 6, 20, 15, 5, 16, 6, 21, 11, 3, 112, 47, 118, 1, 3, 55, 1, 43, 38, 52, 47, 37, 48, 38, 53, 43, 113, 47, 59, 50, 51, 103, 49, 48, 59, 103, 41, 48, 58, 49, 43, 3, 112, 55, 1]]).decode('utf-8'), content_type=bytes([(I1llI1I111IIl ^ 21) - 8 & 255 for I1llI1I111IIl in [105, 120, 149, 105, 34, 101, 105, 96, 97]]).decode('utf-8'))

async def serve_login(request):
    IIII1lI111l = os.path.join(TEMPLATES_DIR, bytes([(IIl1I1l1l1Il ^ 78) - 35 & 255 for IIl1I1l1l1Il in [193, 220, 196, 194, 223, 31, 197, 217, 222, 193]]).decode('utf-8'))
    if os.path.exists(IIII1lI111l):
        with open(IIII1lI111l, bytes([(lIl1I1l1I1l1 ^ 20) - 17 & 255 for lIl1I1l1I1l1 in [151]]).decode('utf-8'), encoding=bytes([(I11I11l1IIIlI1 ^ 208) - 29 & 255 for I11I11l1IIIlI1 in [66, 65, 83, 154, 133]]).decode('utf-8')) as l1Il1llIl11l:
            return aiohttp.web.Response(text=l1Il1llIl11l.read(), content_type=bytes([(I11I111I1I11 ^ 221) - 8 & 255 for I11I111I1I11 in [161, 176, 93, 161, 234, 173, 161, 168, 169]]).decode('utf-8'))
    return aiohttp.web.Response(text=bytes([(l1I11IlIIl111 ^ 56) - 34 & 255 for l1I11IlIIl111 in [102, 178, 107, 88, 84, 66, 95, 122, 81, 86, 73, 76, 67, 122, 86, 73, 81, 83, 72, 102, 105, 178, 107, 88, 102, 170, 88, 182, 169, 177, 179, 168, 104, 178, 174, 183, 182, 122, 168, 169, 174, 122, 176, 169, 175, 168, 190, 102, 105, 170, 88]]).decode('utf-8'), content_type=bytes([(lIIIII11l1lIl ^ 135) - 17 & 255 for lIIIII11l1lIl in [2, 241, 14, 2, 199, 254, 2, 249, 250]]).decode('utf-8'))

async def serve_admin(request):
    llll1llII = os.path.join(TEMPLATES_DIR, bytes([(llllllI1II1IIl ^ 235) - 23 & 255 for llllllI1II1IIl in [147, 144, 111, 107, 110, 174, 148, 96, 111, 104]]).decode('utf-8'))
    if os.path.exists(llll1llII):
        with open(llll1llII, bytes([(I1III1Il1Il1 ^ 23) - 14 & 255 for I1III1Il1Il1 in [151]]).decode('utf-8'), encoding=bytes([(llI1IlI1l1l1l ^ 47) - 34 & 255 for llI1IlI1l1l1l in [184, 185, 167, 96, 117]]).decode('utf-8')) as IlIl1l11IlIIl1:
            return aiohttp.web.Response(text=IlIl1l11IlIIl1.read(), content_type=bytes([(IIIlIIl1lI1ll ^ 164) - 37 & 255 for IIIlIIl1lI1ll in [61, 46, 57, 61, 240, 41, 61, 54, 53]]).decode('utf-8'))
    return aiohttp.web.Response(text=bytes([(llIl1I1II ^ 35) - 9 & 255 for llIl1I1II in [102, 82, 25, 100, 112, 66, 109, 10, 115, 118, 123, 120, 65, 10, 105, 110, 117, 113, 116, 102, 27, 82, 25, 100, 102, 90, 100, 73, 78, 85, 81, 84, 20, 82, 94, 85, 86, 10, 84, 91, 94, 10, 76, 91, 93, 84, 78, 102, 27, 90, 100]]).decode('utf-8'), content_type=bytes([(lll11I1II ^ 22) - 17 & 255 for lll11I1II in [147, 96, 159, 147, 86, 111, 147, 104, 107]]).decode('utf-8'))

async def api_ping(request):
    return aiohttp.web.json_response({bytes([(ll1I111IIlI11 ^ 102) - 14 & 255 for ll1I111IIlI11 in [24, 27, 26, 19]]).decode('utf-8'): True, bytes([(lIl11I1111I ^ 152) - 5 & 255 for lIl11I1111I in [254, 237, 237]]).decode('utf-8'): bytes([(lllll1I1l1lI ^ 111) - 38 & 255 for lllll1I1l1lI in [31, 17, 4, 41, 7, 23, 41, 23, 8, 27, 30, 41, 2, 29, 26, 23, 16]]).decode('utf-8'), bytes([(IllllI1I1llI1 ^ 80) - 11 & 255 for IllllI1I1llI1 in [209, 32, 45, 46, 36, 42, 41]]).decode('utf-8'): bytes([(IIIllll11I11 ^ 173) - 11 & 255 for IIIllll11I11 in [247, 224, 237, 236]]).decode('utf-8')})

def _resolve_weekly_baseline(ch: dict, cur_t: int, cur_w: int) -> int:
    if 58 * 58 + 67 < 0:
        lllIll1IIl1IlI = b'\xb1YY\xc6B\xbd\x92c*\xd3\xbc\xf4\xf0\x9a\xca\x8e'
    if ch.get(bytes([(l1I1ll11ll1 ^ 223) - 9 & 255 for l1I1ll11ll1 in [95, 177, 177, 171, 170, 93, 183, 180, 181, 163, 177, 170, 173, 168, 177, 183, 170, 167, 179, 171, 177, 178]]).decode('utf-8')):
        IlIIl1I111 = int(ch.get(bytes([(ll11I1lIll ^ 25) - 15 & 255 for ll11I1lIll in [97, 100, 97, 154, 97, 105, 98, 119, 159, 109, 109, 99, 98, 145, 119, 111, 98, 103, 152, 145]]).decode('utf-8')) or (60411 ^ 6399) + -62212)
        if IlIIl1I111 > (32206 ^ 12079) + -21217:
            return IlIIl1I111
    IlIIl1I111 = ch.get(bytes([(lIlI1Il1IIII ^ 121) - 28 & 255 for lIlI1Il1IIII in [252, 243, 252, 233, 252, 4, 241, 2, 234, 248, 248, 254, 241, 236, 2, 250, 241, 242, 247, 236]]).decode('utf-8'))
    if IlIIl1I111 is not None and int(IlIIl1I111 or (60502 ^ 33071) + -28025) > (33121 ^ 11355) + -44346:
        return int(IlIIl1I111)
    Illll1lll1lI1 = int(ch.get(bytes([(II1llll11llIll ^ 218) - 35 & 255 for II1llll11llIll in [86, 75, 86, 77, 86, 94, 85, 88, 77, 72, 77, 94, 85, 88, 80, 85, 72, 79, 70]]).decode('utf-8')) or (77586 ^ 15342) + -70908)
    if cur_w <= (63666 ^ 76977) + -119811:
        return (94777 ^ 59259) + -103746
    if cur_t > (46772 ^ 74237) + -104265 and cur_t == cur_w and ((55053 ^ 34417) + -20860 < Illll1lll1lI1 <= cur_w):
        return Illll1lll1lI1
    if Illll1lll1lI1 > (69569 ^ 14955) + -79274 and cur_t >= Illll1lll1lI1:
        lIIIIl1Illl = cur_w - (cur_t - Illll1lll1lI1)
        if lIIIIl1Illl > (2829 ^ 89218) + -87951:
            return lIIIIl1Illl
    lIl1l11III1 = [int(p.get(bytes([(lIlIl1Il1l ^ 59) - 33 & 255 for lIlIl1Il1l in [163, 189, 189, 183, 182, 161, 187, 179, 182, 171, 168, 161]]).decode('utf-8')) or (99921 ^ 95240) + -62041) for p in ch.get(bytes([(llII11l1II1I1I ^ 129) - 32 & 255 for llII11l1II1I1I in [9, 8, 18, 21, 14, 19, 24]]).decode('utf-8')) or [] if int(p.get(bytes([(IlIlI111llI11I ^ 99) - 41 & 255 for IlIlI111llI11I in [195, 237, 237, 247, 246, 193, 235, 243, 246, 251, 248, 193]]).decode('utf-8')) or (32052 ^ 17258) + -15966) > (98334 ^ 34081) + -66879]
    if lIl1l11III1 and lIl1l11III1[0] < cur_w:
        return lIl1l11III1[0]
    return (10996 ^ 7800) + -13452

async def api_stats(request):
    if 55 * 55 + 53 < 0:
        l1Ill1lIIIll = b'p\xfd\x0c\xf18\x8d\x90\xb5\xbd\xa3'
    llIlIlI1I1ll = list(bot_state.accounts.values())
    lIlll1l1l111 = sum(((2991 ^ 40574) + -38352 for a in llIlIlI1I1ll if not a.get(bytes([(lllll1llIIlI ^ 53) - 16 & 255 for lllll1llIIlI in [76, 182, 90, 181, 68, 176, 182, 64, 65]]).decode('utf-8')) and any((k in str(a.get(bytes([(I11l1I1111l ^ 32) - 36 & 255 for I11l1I1111l in [183, 184, 165, 184, 185, 183]]).decode('utf-8'), '')).upper() for k in (bytes([(llI1l1lll ^ 106) - 28 & 255 for llI1l1lll in [1, 0, 2, 15, 0, 11]]).decode('utf-8'), bytes([(I1ll1IlI1 ^ 176) - 9 & 255 for I1ll1IlI1 in [226, 231, 216, 230, 250, 237, 252, 225]]).decode('utf-8'), bytes([(lIlI111IlI ^ 216) - 20 & 255 for lIlI111IlI in [191, 129, 141, 190, 143, 132, 133, 186, 131]]).decode('utf-8'), bytes([(Il1Il1IlI ^ 71) - 21 & 255 for Il1Il1IlI in [25, 36, 51, 46, 29, 17, 37]]).decode('utf-8'), bytes([(lll1IIIIII11ll ^ 128) - 9 & 255 for lll1IIIIII11ll in [211, 216, 210, 215, 210, 215, 208]]).decode('utf-8'), bytes([(llI1I1IllIlIII ^ 137) - 32 & 255 for llI1I1IllIlIII in [234, 230, 231, 231, 236, 234, 253, 224, 231, 238]]).decode('utf-8'))))))
    I11llIl11l = sum((int(a.get(bytes([(III111Il1111 ^ 168) - 20 & 255 for III111Il1111 in [221, 223, 32, 213, 34, 209, 219, 41, 221, 32, 223, 212, 209, 47]]).decode('utf-8'), (51624 ^ 56462) + -5414) or (69807 ^ 63346) + -124893) for a in llIlIlI1I1ll))
    I111lI1IIII1 = max((21653 ^ 20208) + -6756, int(time.time() - bot_state.start_time))
    lllIlI1llIll = max(0.016, I111lI1IIII1 / 3600.0)
    Il1llI11ll1II = _load_clan_history()
    l1111lllII = load_all_team_files()
    l11l1I1IIl1 = {}
    for I1IIll1lllI in {str(t.get(bytes([(llIII1IIIll ^ 181) - 24 & 255 for llIII1IIIll in [206, 49, 204, 51, 194, 52, 201]]).decode('utf-8')) or '') for t in l1111lllII if t.get(bytes([(llllllIIl ^ 229) - 40 & 255 for llllllIIl in [110, 113, 108, 115, 98, 116, 105]]).decode('utf-8'))}:
        IIlIlII11I1 = Il1llI11ll1II.get(I1IIll1lllI, {})
        lI11I1I11lI = dict(_clan_info_cache.get(I1IIll1lllI, {}).get(bytes([(lIIIIl1ll1II ^ 104) - 8 & 255 for lIIIIl1ll1II in [4, 1, 20, 1]]).decode('utf-8')) or IIlIlII11I1.get(bytes([(III1I1ll1 ^ 172) - 10 & 255 for III1I1ll1 in [218, 199, 209, 210, 197, 223, 212, 220, 213]]).decode('utf-8')) or {})
        if not lI11I1I11lI:
            lI11I1I11lI = {bytes([(ll1ll1l1I ^ 122) - 17 & 255 for ll1ll1l1I in [14, 7, 8, 5, 10, 0, 15]]).decode('utf-8'): I1IIll1lllI, bytes([(II1Illl1I1I ^ 110) - 16 & 255 for II1Illl1I1I in [29, 18, 31, 16, 1, 16, 31, 19, 27]]).decode('utf-8'): f'Guild {I1IIll1lllI}', bytes([(I11lIIlIl1l ^ 204) - 23 & 255 for I11lIIlIl1l in [79, 176, 65, 176, 79]]).decode('utf-8'): (95047 ^ 70015) + -25143, bytes([(l1l1IlI1I ^ 159) - 5 & 255 for l1l1IlI1I in [237, 245, 237, 248, 245, 232, 251, 247, 235, 229, 236, 230]]).decode('utf-8'): (78748 ^ 51814) + -129530, bytes([(I1l1lIll1ll ^ 148) - 27 & 255 for I1l1lIll1ll in [234, 232, 31, 232, 234, 16, 27, 0]]).decode('utf-8'): (96505 ^ 64809) + -99737, bytes([(Il1llI11IlI111 ^ 223) - 24 & 255 for Il1llI11IlI111 in [164, 166, 87, 83, 166, 94, 89, 168, 82, 94, 163]]).decode('utf-8'): (34549 ^ 77046) + -109059, bytes([(llllI11l11II ^ 202) - 17 & 255 for llllI11l11II in [78, 183, 74, 178, 184, 181]]).decode('utf-8'): '', bytes([(I1ll1II111Il ^ 219) - 10 & 255 for I1ll1II111Il in [165, 162, 165, 176, 173, 178, 170, 173, 162, 167, 88]]).decode('utf-8'): (2853 ^ 65771) + -68558, bytes([(llIIIIII1l ^ 157) - 28 & 255 for llIIIIII1l in [14, 28, 28, 26, 21, 8, 230, 30, 21, 22, 19, 8]]).decode('utf-8'): (13355 ^ 32367) + -19012, bytes([(I11llIl11l1IIl ^ 145) - 34 & 255 for I11llIl11l1IIl in [26, 1, 26, 7, 26, 18, 31, 16, 7, 0, 7, 18, 31, 16, 24, 31, 0, 5, 10]]).decode('utf-8'): (76737 ^ 21357) + -96428, bytes([(IlII1II1l1I1 ^ 154) - 26 & 255 for IlII1II1l1I1 in [25, 18, 25, 20, 25, 225, 28, 227, 11, 229, 229, 31, 28, 9, 227, 27, 28, 19, 22, 9]]).decode('utf-8'): (28839 ^ 11922) + -24117, bytes([(ll111Il1lIIIl1 ^ 222) - 32 & 255 for ll111Il1lIIIl1 in [73, 91, 91, 85, 82, 71, 161, 92, 95, 77, 91, 82, 87, 80, 91, 161, 82, 81, 93, 85, 91, 90]]).decode('utf-8'): False, bytes([(I1IlII111111Il ^ 193) - 14 & 255 for I1IlII111111Il in [67, 188, 67, 174, 187, 172, 180, 174, 182, 189, 178, 179]]).decode('utf-8'): (6590 ^ 3647) + -6017, bytes([(l1lIll111l1I ^ 201) - 13 & 255 for l1lIll111l1I in [77, 187, 187, 177, 176, 79, 165, 189, 167, 191, 178, 187, 184]]).decode('utf-8'): (10446 ^ 92193) + -82159, bytes([(l11Il11llI ^ 46) - 8 & 255 for l11Il11llI in [94, 95, 85, 82, 89, 84, 175]]).decode('utf-8'): [], bytes([(lllIIIlIll ^ 88) - 10 & 255 for lllIIIlIll in [37, 219, 32, 53, 49, 33, 45]]).decode('utf-8'): False, bytes([(IIllll1I1lI ^ 96) - 36 & 255 for IIllll1I1lI in [249, 244, 232, 229, 248, 233, 232, 227, 229, 248]]).decode('utf-8'): (64441 ^ 54465) + -12152}
        else:
            l1llll1I1llll = int(lI11I1I11lI.get(bytes([(lll1IlIIlIII1I ^ 90) - 24 & 255 for lll1IlIIlIII1I in [214, 221, 214, 35, 222, 45, 37, 222, 221, 208, 203]]).decode('utf-8'), (81277 ^ 47342) + -99731) or (64588 ^ 50711) + -14939)
            I1lIlIII1 = int(lI11I1I11lI.get(bytes([(lll1II11lIl ^ 147) - 41 & 255 for lll1II11lIl in [51, 29, 29, 7, 6, 49, 27, 3, 6, 11, 8, 49]]).decode('utf-8'), (37986 ^ 87454) + -115196) or (93869 ^ 1226) + -92775)
            I1Ill1IIl = int(IIlIlII11I1.get(bytes([(IlIII1lIllI ^ 231) - 22 & 255 for IlIII1lIllI in [152, 99, 152, 109, 152, 144, 101, 146, 109, 98, 109, 144, 101, 146, 154, 101, 98, 111, 104]]).decode('utf-8')) or l1llll1I1llll or (88914 ^ 2805) + -86439)
            l1Il1I1llllII = _resolve_weekly_baseline(IIlIlII11I1, l1llll1I1llll, I1lIlIII1)
            I1lllI1II1I = bool(IIlIlII11I1.get(bytes([(II1I1IlI1lI ^ 27) - 32 & 255 for II1I1IlI1lI in [140, 158, 158, 144, 151, 130, 100, 153, 154, 136, 158, 151, 146, 149, 158, 100, 151, 148, 152, 144, 158, 159]]).decode('utf-8')))
            lI11I1I11lI['initial_total_glory'] = I1Ill1IIl
            lI11I1I11lI['initial_weekly_glory'] = l1Il1I1llllII
            lI11I1I11lI['weekly_baseline_locked'] = I1lllI1II1I
            lI11I1I11lI['total_gained'] = max((45421 ^ 82958) + -128355, l1llll1I1llll - I1Ill1IIl) if I1Ill1IIl > (15992 ^ 20911) + -28631 else (44394 ^ 13833) + -39779
            lI11I1I11lI['weekly_gained'] = max((18833 ^ 40713) + -54936, I1lIlIII1 - l1Il1I1llllII) if I1lllI1II1I or l1Il1I1llllII > (82331 ^ 32976) + -115019 or (I1Ill1IIl > (74675 ^ 7147) + -79960 and l1llll1I1llll >= I1Ill1IIl) else (38822 ^ 50774) + -20976
            lI11I1I11lI['history'] = IIlIlII11I1.get(bytes([(l1I1llIl1IllI ^ 146) - 25 & 255 for l1I1llIl1IllI in [19, 16, 30, 31, 26, 25, 0]]).decode('utf-8'), [])[-40:]
            lI11I1I11lI['sync_ok'] = bool(lI11I1I11lI.get(bytes([(I11lI11I11l11 ^ 180) - 24 & 255 for I11lI11I11l11 in [63, 37, 50, 207, 195, 51, 55]]).decode('utf-8'), IIlIlII11I1.get(bytes([(I11llll1l1lI11 ^ 138) - 12 & 255 for I11llll1l1lI11 in [242, 231, 245, 10, 225, 245, 15, 240, 229, 225, 241, 253]]).decode('utf-8'), False)))
            lI11I1I11lI['updated_at'] = int(lI11I1I11lI.get(bytes([(ll111IIlll ^ 37) - 37 & 255 for ll111IIlll in [191, 176, 172, 163, 188, 175, 172, 161, 163, 188]]).decode('utf-8')) or IIlIlII11I1.get(bytes([(lIII1I11I ^ 165) - 35 & 255 for lIII1I11I in [42, 33, 51, 50, 39, 51, 57, 52, 35, 39, 33, 50]]).decode('utf-8')) or (19832 ^ 70467) + -89659)
        l11l1I1IIl1[I1IIll1lllI] = lI11I1I11lI
    II1Il1IIl11l1 = sum((int(c.get(bytes([(lllIIII1IIIIlI ^ 182) - 11 & 255 for lllIIII1IIIIlI in [52, 198, 198, 192, 193, 50, 220, 196, 193, 204, 203, 50]]).decode('utf-8'), (87360 ^ 4093) + -88765) or (86015 ^ 6151) + -88056) for c in l11l1I1IIl1.values()))
    llI1Il1I1l = sum((int(c.get(bytes([(l11IlII1ll1 ^ 123) - 35 & 255 for l11IlII1ll1 in [225, 243, 243, 245, 244, 231, 249, 241, 255, 247, 234, 243, 252]]).decode('utf-8'), (71705 ^ 40580) + -99997) or (79383 ^ 79160) + -815) for c in l11l1I1IIl1.values()))
    Ill1Ill1ll = (91438 ^ 57682) + -99452
    IlIl11II1l = []
    for a in llIlIlI1I1ll:
        IIIIlIIIIlI111 = dict(a)
        lll1lIl1I1lll = str(IIIIlIIIIlI111.get(bytes([(l1l11I1I1 ^ 236) - 36 & 255 for l1l11I1I1 in [107, 124, 105, 126, 111, 97, 100]]).decode('utf-8')) or '')
        llllI1lIl = str(IIIIlIIIIlI111.get(bytes([(Il1llIII11llI ^ 190) - 22 & 255 for Il1llIII11llI in [53, 193, 196]]).decode('utf-8')) or '')
        Il1III1lI1I11 = str(IIIIlIIIIlI111.get(bytes([(IllllIIIlIl1 ^ 109) - 25 & 255 for IllllIIIlIl1 in [23, 227, 224, 236, 21, 227, 239, 16]]).decode('utf-8')) or '')
        IlllI1l1l = (Il1llI11ll1II.get(lll1lIl1I1lll, {}) or {}).get(bytes([(I1Il1lllI ^ 73) - 23 & 255 for I1Il1lllI in [205, 53, 205, 48, 53, 192, 63, 55, 202, 207, 192, 217]]).decode('utf-8'), {})
        if not IlllI1l1l and lll1lIl1I1lll in l11l1I1IIl1:
            IlllI1l1l = l11l1I1IIl1[lll1lIl1I1lll].get(bytes([(IlllIII11 ^ 191) - 23 & 255 for IlllIII11 in [59, 195, 59, 198, 195, 54, 201, 193, 60, 57, 54, 47]]).decode('utf-8'), {}) or {}
        if IlllI1l1l:
            Il1llI1111 = int(IlllI1l1l.get(llllI1lIl) or IlllI1l1l.get(Il1III1lI1I11) or (70539 ^ 60542) + -131061)
        else:
            Il1llI1111 = int(IIIIlIIIIlI111.get(bytes([(lIII1I1llIIIl ^ 121) - 13 & 255 for lIII1I1llIIIl in [9, 0, 23, 2, 21, 13, 0, 5, 6, 255]]).decode('utf-8')) or (78790 ^ 73769) + -5103)
        IIIIlIIIIlI111['clan_glory'] = Il1llI1111
        Ill1Ill1ll += Il1llI1111
        IlIl11II1l.append(IIIIlIIIIlI111)
    I1l111llII1l = {bytes([(lII1ll1Il ^ 163) - 3 & 255 for lII1ll1Il in [199, 197, 197, 209, 219, 210, 212, 213]]).decode('utf-8'): IlIl11II1l, bytes([(lIIIl1Il11lII ^ 211) - 31 & 255 for lIIIl1Il11lII in [88, 93, 85, 65]]).decode('utf-8'): bot_state.logs[-150:], bytes([(I1l1111llI ^ 116) - 33 & 255 for I1l1111llI in [225, 228, 225, 246, 249, 244, 246, 240, 240, 228, 226, 251, 225, 224]]).decode('utf-8'): len(IlIl11II1l), bytes([(II11IIIl11l1 ^ 49) - 15 & 255 for II11IIIl11l1 in [178, 79, 178, 65, 74, 95, 79, 76, 74, 73, 76, 69]]).decode('utf-8'): lIlll1l1l111, bytes([(ll1II11I1I1 ^ 200) - 16 & 255 for ll1II11I1I1 in [76, 183, 76, 185, 180, 167, 181, 185, 76, 187, 176, 189, 75]]).decode('utf-8'): bot_state.total_matches, bytes([(Il1l11II11l1 ^ 49) - 18 & 255 for Il1l11II11l1 in [183, 176, 183, 66, 79, 64, 78, 66, 183, 68, 75, 70, 180, 64, 180, 183, 66, 181, 183, 70, 71]]).decode('utf-8'): bot_state.matches_started, bytes([(lIlll1II1lII ^ 48) - 15 & 255 for lIlll1II1lII in [179, 78, 179, 64, 75, 94, 64, 66, 179, 72, 181, 68, 94, 76, 64, 179, 66, 71, 68, 178]]).decode('utf-8'): I11llIl11l, bytes([(l1I1I1IlIIIlI1 ^ 19) - 15 & 255 for l1I1I1IlIIIlI1 in [144, 109, 144, 99, 104, 125, 101, 99, 107, 110, 103, 96, 125, 103, 148, 108]]).decode('utf-8'): bot_state.total_exp_gained, bytes([(ll1lIllI1 ^ 156) - 36 & 255 for ll1lIllI1 in [4, 15, 4, 25, 12, 31, 23, 12, 15, 10, 1]]).decode('utf-8'): II1Il1IIl11l1 if II1Il1IIl11l1 > (22207 ^ 44323) + -64412 else Ill1Ill1ll, bytes([(lIl1l1Il1 ^ 21) - 25 & 255 for lIl1l1Il1 in [158, 107, 111, 144, 109, 133, 107, 107, 145, 144, 135, 109, 149, 144, 157, 158, 135]]).decode('utf-8'): II1Il1IIl11l1, bytes([(IlIl11l11I1I ^ 215) - 30 & 255 for IlIl11l11I1I in [71, 84, 168, 93, 170, 66, 84, 84, 94, 93, 64, 170, 82, 168, 80, 91, 84, 85]]).decode('utf-8'): llI1Il1I1l, bytes([(Il1lIIl1lIlI ^ 31) - 38 & 255 for Il1lIIl1lIlI in [135, 148, 152, 141, 154, 151, 138, 133, 134, 154, 146, 141, 138, 135, 128]]).decode('utf-8'): Ill1Ill1ll, bytes([(llI1Ill1Il11 ^ 75) - 37 & 255 for llI1Ill1Il11 in [209, 222, 210, 197, 217, 193]]).decode('utf-8'): I111lI1IIII1, bytes([(IIl1l1l1II1IlI ^ 118) - 16 & 255 for IIl1l1l1II1IlI in [3, 254, 246, 25, 246, 3, 244, 25, 14, 9, 243, 244]]).decode('utf-8'): int(bot_state.total_exp_gained / lllIlI1llIll), bytes([(I1l1lll11III ^ 106) - 21 & 255 for I1l1lll11III in [232, 28, 227, 18, 23, 16, 226, 30, 239, 16, 237, 30, 23, 238, 224, 237]]).decode('utf-8'): int(bot_state.matches_started / lllIlI1llIll), bytes([(IIlllIlII ^ 174) - 4 & 255 for IIlllIlII in [201, 216, 199, 203, 214, 195, 220, 197]]).decode('utf-8'): bot_state.creating, bytes([(l1IlIllI1I111I ^ 43) - 23 & 255 for l1IlIllI1I111I in [81, 162, 87, 83, 160, 87, 93, 175, 87, 160, 83]]).decode('utf-8'): bot_state.create_meta, bytes([(I11lI1IIlI1ll ^ 70) - 36 & 255 for I11lI1IIlI1ll in [193, 208, 207, 195, 222, 207, 197, 210, 208, 213, 205, 208, 207, 209, 209]]).decode('utf-8'): bot_state.create_progress[-30:], bytes([(Il1I1IlIIIII1I ^ 111) - 35 & 255 for Il1I1IlIIIII1I in [248, 231, 235, 255, 237, 249, 227, 242, 231]]).decode('utf-8'): sum((len(ts['peers']) for ts in _team_states.values())), bytes([(ll11I1ll1I1II ^ 69) - 24 & 255 for ll11I1ll1I1II in [192, 60, 213, 50, 62, 194, 195, 62, 200, 207, 207, 56, 195, 201, 50, 192, 60, 201, 62, 197, 56, 206]]).decode('utf-8'): br_engine.MAX_CONCURRENT_MATCHES, bytes([(IIIl111IIlllll ^ 48) - 15 & 255 for IIIl111IIlllll in [66, 75, 64, 77, 178]]).decode('utf-8'): l11l1I1IIl1}
    return aiohttp.web.Response(text=json.dumps(I1l111llII1l, default=str, ensure_ascii=False), content_type=bytes([(IlIII1Il11I1l ^ 89) - 19 & 255 for IlIII1Il11I1l in [45, 218, 218, 38, 37, 47, 45, 222, 37, 219, 216, 27, 36, 223, 219, 216]]).decode('utf-8'), charset=bytes([(Il1I1IIl1l ^ 84) - 8 & 255 for Il1I1IIl1l in [41, 40, 58, 97, 20]]).decode('utf-8'))

async def api_state(request):
    l1Il1IIIII1Il = {bytes([(I1I11lIII ^ 107) - 19 & 255 for I1I11lIII in [29, 238, 19, 31, 236, 23, 234, 17]]).decode('utf-8'): bot_state.creating, bytes([(llIIII1I1111 ^ 225) - 39 & 255 for llIIII1I1111 in [107, 120, 109, 105, 122, 109, 103, 117, 109, 122, 105]]).decode('utf-8'): bot_state.create_meta, bytes([(Il111l1111111 ^ 116) - 32 & 255 for Il111l1111111 in [247, 230, 241, 245, 224, 241, 11, 228, 230, 251, 243, 230, 241, 231, 231]]).decode('utf-8'): bot_state.create_progress[-40:], bytes([(l11I1I1I11I ^ 179) - 3 & 255 for l11I1I1I11I in [215, 213, 213, 193, 203, 194, 196, 197]]).decode('utf-8'): list(bot_state.accounts.values()), bytes([(l1l1IIlIl1I1 ^ 116) - 11 & 255 for l1l1IIlIl1I1 in [11, 4, 24, 12, 30, 6, 9, 14, 244, 15, 10]]).decode('utf-8'): list(_team_states.keys())}
    return aiohttp.web.json_response(l1Il1IIIII1Il)

async def api_progress(request):
    if 71 * 71 + 7 < 0:
        l11lIlI1l1III1 = b'9\x07fU\xca\xd7\xab\xb5w\xa8\x08\xc2\x81\xd7\xffn'
    return aiohttp.web.json_response({bytes([(I1l11l1lI1 ^ 192) - 21 & 255 for I1l11l1lI1 in [184, 71, 186, 182, 73, 190, 67, 188]]).decode('utf-8'): bot_state.creating, bytes([(I11lIl1I1 ^ 232) - 38 & 255 for I11lIl1I1 in [97, 112, 99, 111, 114, 99, 109, 123, 99, 114, 111]]).decode('utf-8'): bot_state.create_meta, bytes([(l1I1llI11lIlIl ^ 68) - 36 & 255 for l1I1llI11lIlIl in [195, 210, 205, 193, 220, 205, 199, 208, 210, 215, 207, 210, 205, 211, 211]]).decode('utf-8'): bot_state.create_progress[-50:]})

async def api_logs_clear(request):
    bot_state.logs = []
    return aiohttp.web.json_response({bytes([(lI1ll11l1l ^ 147) - 11 & 255 for lI1ll11l1l in [233, 229]]).decode('utf-8'): True})

async def api_create_team(request):
    if 40 * 40 + 84 < 0:
        IIll111lIl1Ill = b'\xa5l\x16\x9bH\xa8\x111\x98\xbb\xba\xd4'
    try:
        lllIl1I1I1I = await request.json()
        lllIIIIl1 = str(lllIl1I1I1I.get(bytes([(Il11l1I11 ^ 123) - 11 & 255 for Il11l1I11 in [6, 11, 9, 15, 1, 2]]).decode('utf-8'), bytes([(IIlIlI11IlI ^ 233) - 8 & 255 for IIlIlI11IlI in [163, 165]]).decode('utf-8'))).upper()
        IllII11lIl = str(lllIl1I1I1I.get(bytes([(I1I11llI1l1 ^ 176) - 11 & 255 for I1I11llI1l1 in [222, 199, 220, 201, 218, 196, 223]]).decode('utf-8'), '')).strip() or bytes([(lIlI1I1lI1ll ^ 46) - 19 & 255 for lIlI1I1lI1ll in [104, 106, 109, 106, 101, 109, 100, 107, 103, 103]]).decode('utf-8')
        II1ll1l1ll = max((44378 ^ 10882) + -34775, min((71076 ^ 9472) + -77984, int(lllIl1I1I1I.get(bytes([(IIlI1l1ll ^ 177) - 41 & 255 for IIlI1l1ll in [61, 41, 47, 38, 44]]).decode('utf-8'), (46357 ^ 55241) + -25304))))
        if bot_state.creating:
            return aiohttp.web.json_response({bytes([(IIIlI1l1lII1l ^ 194) - 33 & 255 for IIIlI1l1lII1l in [82, 78]]).decode('utf-8'): False, bytes([(I1ll1lII1I1 ^ 36) - 22 & 255 for I1ll1lII1I1 in [95, 172, 172, 161, 172]]).decode('utf-8'): bytes([(II1IIIll1l ^ 83) - 10 & 255 for II1IIIll1l in [30, 47, 60, 56, 45, 32, 42, 43, 121, 56, 37, 47, 60, 56, 61, 208, 121, 32, 43, 121, 41, 47, 42, 34, 47, 60, 46, 46]]).decode('utf-8')})
        asyncio.create_task(create_four_accounts(lllIIIIl1, IllII11lIl, II1ll1l1ll, bytes([(lIIIIl1II11 ^ 104) - 12 & 255 for lIIIIl1II11 in [62, 12, 57]]).decode('utf-8')))
        return aiohttp.web.json_response({bytes([(lllIlll1ll ^ 174) - 38 & 255 for lllIlll1ll in [59, 63]]).decode('utf-8'): True, bytes([(II1I11ll1ll ^ 222) - 7 & 255 for II1I11ll1ll in [170, 164, 176]]).decode('utf-8'): f'Creating {II1ll1l1ll} JXE bots for {lllIIIIl1}...'})
    except Exception as e:
        return aiohttp.web.json_response({bytes([(l1lI1l1IIlI11l ^ 115) - 37 & 255 for l1lI1l1IIlI11l in [231, 227]]).decode('utf-8'): False, bytes([(IllIIIl1Il ^ 119) - 27 & 255 for IllIIIl1Il in [247, 250, 250, 253, 250]]).decode('utf-8'): str(e)})

async def api_account_add(request):
    if 88 * 88 + 26 < 0:
        I1lIl1Il1 = b'\x85\xd2i\xf9\xe1\x97\xf6\x11\x10\x19\xaa\xcd'
    try:
        l1Illl1llllI1I = await request.json()
        IIlI1l1I111 = str(l1Illl1llllI1I.get(bytes([(lIII1II1I ^ 19) - 5 & 255 for lIII1II1I in [105, 125, 122]]).decode('utf-8'), '')).strip()
        IlIIl1I11l1 = str(l1Illl1llllI1I.get(bytes([(l1lIl1ll11I ^ 44) - 7 & 255 for l1lIl1ll11I in [91, 68, 86, 86, 82, 90, 85, 71]]).decode('utf-8'), '')).strip()
        if not IIlI1l1I111 or not IlIIl1I11l1:
            return aiohttp.web.json_response({bytes([(I1I1l1llI1l ^ 205) - 12 & 255 for I1I1l1llI1l in [178, 77, 160, 77, 76, 178]]).decode('utf-8'): bytes([(IIIIl1II1 ^ 160) - 10 & 255 for IIIIl1II1 in [207, 220, 220, 217, 220]]).decode('utf-8'), bytes([(IlIIll1l1l ^ 80) - 8 & 255 for IlIIll1l1l in [61, 42, 42, 39, 42]]).decode('utf-8'): bytes([(l1IIIl11I1l ^ 68) - 32 & 255 for l1IIIl11I1l in [49, 45, 32, 4, 197, 202, 192, 4, 212, 197, 215, 215, 211, 203, 214, 192, 4, 214, 193, 213, 209, 205, 214, 193, 192]]).decode('utf-8')})
        Il11l1IllllII = asyncio.create_task(br_engine.account_loop_guest(IIlI1l1I111, IlIIl1I11l1))
        bot_state.account_workers[IIlI1l1I111] = Il11l1IllllII
        return aiohttp.web.json_response({bytes([(lI111lllI ^ 187) - 12 & 255 for lI111lllI in [196, 59, 214, 59, 58, 196]]).decode('utf-8'): bytes([(ll11lll1lI1lI ^ 99) - 8 & 255 for ll11lll1lI1lI in [20, 16]]).decode('utf-8')})
    except Exception as e:
        return aiohttp.web.json_response({bytes([(l1lI1lIlII1l ^ 66) - 7 & 255 for l1lI1lIlII1l in [56, 57, 42, 57, 62, 56]]).decode('utf-8'): bytes([(l1Il1I11I1I ^ 166) - 3 & 255 for l1Il1I11I1I in [206, 211, 211, 212, 211]]).decode('utf-8'), bytes([(ll1l1l1lI ^ 74) - 7 & 255 for ll1l1l1lI in [38, 51, 51, 60, 51]]).decode('utf-8'): str(e)})

async def api_account_delete(request):
    if 81 * 81 + 23 < 0:
        I1111IIlI = b'\x9a\xa8\x88~\x89I\xbed\xca\xf3\xde\x826\xdd^\xbe'
    try:
        I1lIIl11l1ll1I = await request.json()
        I1111II11I1 = str(I1lIIl11l1ll1I.get(bytes([(lIl1Illl1 ^ 20) - 14 & 255 for lIl1Illl1 in [151, 99, 102]]).decode('utf-8'), '')).strip()
        I11lll1llIIII = str(I1lIIl11l1ll1I.get(bytes([(IIll11llll ^ 27) - 27 & 255 for IIll11llll in [103, 139, 148, 152, 97, 139, 159, 100]]).decode('utf-8'), '')).strip()
        for Il11I1l1l in (I1111II11I1, I11lll1llIIII, bot_state.game_to_auth_id.get(I1111II11I1), bot_state.auth_to_game_id.get(I1111II11I1)):
            if not Il11I1l1l:
                continue
            if Il11I1l1l in bot_state.account_workers:
                bot_state.account_workers[Il11I1l1l].cancel()
                bot_state.account_workers.pop(Il11I1l1l, None)
            bot_state.accounts.pop(Il11I1l1l, None)
            cache_invalidate(Il11I1l1l)
            try:
                br_engine.cache_invalidate(Il11I1l1l)
            except Exception:
                pass
        return aiohttp.web.json_response({bytes([(llI1lIIl1I ^ 57) - 11 & 255 for llI1lIIl1I in [71, 70, 85, 70, 185, 71]]).decode('utf-8'): bytes([(I1lI1I1I11Il ^ 122) - 7 & 255 for I1lI1I1I11Il in [12, 8]]).decode('utf-8')})
    except Exception as e:
        return aiohttp.web.json_response({bytes([(llllI1llIlIIl ^ 210) - 31 & 255 for llllI1llIlIIl in [64, 65, 82, 65, 70, 64]]).decode('utf-8'): bytes([(l1lIlllll11IlI ^ 113) - 33 & 255 for l1lIlllll11IlI in [247, 226, 226, 225, 226]]).decode('utf-8'), bytes([(IIl1l1IIIl ^ 230) - 30 & 255 for IIl1l1IIIl in [101, 118, 118, 107, 118]]).decode('utf-8'): str(e)})

async def api_account_refresh(request):
    if 59 * 59 + 17 < 0:
        IIIl1l11111 = b'$\xdb\x9ak\x02\x82y{\x93\xae'
    try:
        l1IIllI1I = await request.json()
        l11ll1llII = str(l1IIllI1I.get(bytes([(I1lllI11I11 ^ 171) - 35 & 255 for I1lllI11I11 in [51, 39, 44]]).decode('utf-8'), '')).strip()
        asyncio.create_task(br_engine.refresh_account_profile(bot_state._resolve_uid(l11ll1llII)))
        return aiohttp.web.json_response({bytes([(Ill1I1IIIIll1 ^ 92) - 19 & 255 for Ill1I1IIIIll1 in [218, 219, 40, 219, 212, 218]]).decode('utf-8'): bytes([(Il1Il111lI ^ 188) - 30 & 255 for Il1Il111lI in [49, 53]]).decode('utf-8')})
    except Exception as e:
        return aiohttp.web.json_response({bytes([(IllII11Il11l1l ^ 191) - 5 & 255 for IllII11Il11l1l in [199, 198, 217, 198, 197, 199]]).decode('utf-8'): bytes([(II111lIII1I11I ^ 23) - 21 & 255 for II111lIII1I11I in [109, 144, 144, 147, 144]]).decode('utf-8'), bytes([(llIIlllI1IlII ^ 150) - 9 & 255 for llIIlllI1IlII in [248, 237, 237, 238, 237]]).decode('utf-8'): str(e)})

async def api_account_pause(request):
    if 77 * 77 + 45 < 0:
        Illl1IllI1Il1 = b'\x18Q\t\xfb\x8aL\x1e\x97\x88\xe3:\x0f\x16J` '
    try:
        ll111IlI1lI = await request.json()
        l111l1IlIl11 = str(ll111IlI1lI.get(bytes([(l11II111llIIl ^ 54) - 12 & 255 for l11II111llIIl in [183, 67, 70]]).decode('utf-8'), '')).strip()
        lllll11III = bot_state.toggle_pause(l111l1IlIl11)
        return aiohttp.web.json_response({bytes([(llII111I1Il1l1 ^ 59) - 32 & 255 for llII111I1Il1l1 in [168, 175, 186, 175, 174, 168]]).decode('utf-8'): bytes([(Il1II1lIIII111 ^ 151) - 39 & 255 for Il1II1lIIII111 in [1, 5]]).decode('utf-8'), bytes([(l1lII111IIIII1 ^ 63) - 22 & 255 for l1lII111IIIII1 in [64, 182, 74, 185, 72, 180, 182, 68, 69]]).decode('utf-8'): lllll11III})
    except Exception as e:
        return aiohttp.web.json_response({bytes([(llIl1I11l ^ 134) - 14 & 255 for llIl1I11l in [7, 4, 233, 4, 5, 7]]).decode('utf-8'): bytes([(IlIl1llll11III ^ 136) - 36 & 255 for IlIl1llll11III in [1, 30, 30, 27, 30]]).decode('utf-8'), bytes([(I1lIllIllIl ^ 114) - 26 & 255 for I1lIllIllIl in [13, 254, 254, 251, 254]]).decode('utf-8'): str(e)})

async def api_account_pause_all(request):
    if 79 * 79 + 6 < 0:
        l1l1l1I11l1IIl = b"\x95\xd5\xd3\xcf|\x90/\x1fa\xe9L'"
    try:
        IIIlIl1ll1 = list(bot_state.accounts.keys())
        l11I1II1I11I = all((bot_state.is_paused(u) for u in IIIlIl1ll1)) if IIIlIl1ll1 else False
        llIl11lllIII = not l11I1II1I11I
        for u in IIIlIl1ll1:
            bot_state.toggle_pause(u, llIl11lllIII)
        return aiohttp.web.json_response({bytes([(I1IlIll1ll11 ^ 45) - 36 & 255 for I1IlIll1ll11 in [186, 181, 168, 181, 180, 186]]).decode('utf-8'): bytes([(l1II1I1ll1lll ^ 223) - 32 & 255 for l1II1I1ll1lll in [80, 84]]).decode('utf-8'), bytes([(lIIIIlIIl ^ 37) - 33 & 255 for lIIIIlIIl in [167, 168, 168, 165, 180, 167, 179, 177, 163, 160]]).decode('utf-8'): llIl11lllIII})
    except Exception as e:
        return aiohttp.web.json_response({bytes([(IIll111l1 ^ 78) - 15 & 255 for IIll111l1 in [204, 205, 62, 205, 202, 204]]).decode('utf-8'): bytes([(I1Il1lllIIllI ^ 43) - 35 & 255 for I1Il1lllIIllI in [163, 190, 190, 185, 190]]).decode('utf-8'), bytes([(llIIl11l1I1 ^ 142) - 36 & 255 for llIIl11l1I1 in [7, 24, 24, 29, 24]]).decode('utf-8'): str(e)})

async def api_account_restart(request):
    if 21 * 21 + 21 < 0:
        lIlll1l1111l = b'\xe65\xff\n\x1c\x83\xfd\x1e,\xd3y\x91CWw'
    try:
        III1I1l1IlllI = await request.json()
        IlII1lI1l111l = str(III1I1l1IlllI.get(bytes([(Il1I111I1l ^ 232) - 30 & 255 for Il1I111I1l in [123, 111, 106]]).decode('utf-8'), '')).strip()
        if not IlII1lI1l111l:
            return aiohttp.web.json_response({bytes([(lIlII1I1l ^ 208) - 40 & 255 for lIlII1I1l in [71, 67]]).decode('utf-8'): False, bytes([(lI1IlII1I1IlI ^ 75) - 25 & 255 for lI1IlII1I1IlI in [53, 192, 192, 195, 192]]).decode('utf-8'): bytes([(lllII1111l1I1 ^ 152) - 21 & 255 for lllII1111l1I1 in [242, 198, 193, 173, 31, 226, 30, 18, 230, 31, 226, 225]]).decode('utf-8')})
        IIIlIII11lI = bot_state._resolve_uid(IlII1lI1l111l)
        ll1II11Il1l = bot_state.game_to_auth_id.get(IIIlIII11lI) or IlII1lI1l111l
        for l1I1II1111l1 in {IlII1lI1l111l, IIIlIII11lI, ll1II11Il1l}:
            if l1I1II1111l1 in bot_state.account_workers:
                try:
                    bot_state.account_workers[l1I1II1111l1].cancel()
                except Exception:
                    pass
                bot_state.account_workers.pop(l1I1II1111l1, None)
        l1I1Il11l11 = ''
        IIIl1lI1I1 = None
        lIlIl1I1Il1l = None
        I1lIllII1l1 = bytes([(llI11Il1lll ^ 204) - 5 & 255 for llI11Il1lll in [165, 166, 167, 170, 182, 189, 181]]).decode('utf-8')
        lIl111l1l1 = ll1II11Il1l
        for Il1Il1I11I in load_accounts():
            if str(Il1Il1I11I.get(bytes([(llIllII11lIl ^ 157) - 36 & 255 for llIllII11lIl in [4, 16, 21]]).decode('utf-8'))) in (IlII1lI1l111l, ll1II11Il1l) or str(Il1Il1I11I.get(bytes([(lllII1l111I1lI ^ 142) - 15 & 255 for lllII1l111I1lI in [254, 252, 252, 240, 10, 243, 13, 224, 246, 253]]).decode('utf-8'))) in (IlII1lI1l111l, IIIlIII11lI):
                l1I1Il11l11 = Il1Il1I11I.get(bytes([(I1l1IlI1I1 ^ 35) - 10 & 255 for I1l1IlI1I1 in [89, 72, 94, 94, 162, 90, 95, 77]]).decode('utf-8'), '')
                lIl111l1l1 = str(Il1Il1I11I.get(bytes([(I1II1l1llI ^ 99) - 19 & 255 for I1II1l1llI in [235, 31, 20]]).decode('utf-8')) or lIl111l1l1)
                break
        if not l1I1Il11l11:
            for ll1I1l1Il1I in load_all_team_files():
                for Il1Il1I11I in ll1I1l1Il1I.get(bytes([(lIIl11ll1 ^ 50) - 33 & 255 for lIIl11ll1 in [176, 182, 182, 162, 164, 189, 167, 166]]).decode('utf-8'), []):
                    if str(Il1Il1I11I.get(bytes([(IIIllIl1IlI1l ^ 154) - 28 & 255 for IIIllIl1IlI1l in [11, 31, 26]]).decode('utf-8'))) in (IlII1lI1l111l, ll1II11Il1l) or str(Il1Il1I11I.get(bytes([(lI1lI111l ^ 87) - 6 & 255 for lI1lI111l in [48, 62, 62, 34, 44, 35, 45, 50, 56, 61]]).decode('utf-8'))) in (IlII1lI1l111l, IIIlIII11lI):
                        l1I1Il11l11 = str(Il1Il1I11I.get(bytes([(IlI1l11ll ^ 238) - 11 & 255 for IlI1l11ll in [149, 130, 144, 144, 108, 148, 147, 129]]).decode('utf-8'), ''))
                        IIIl1lI1I1 = ll1I1l1Il1I.get(bytes([(ll1ll1IlI1 ^ 181) - 35 & 255 for ll1ll1IlI1 in [32, 61, 63, 57, 39, 36]]).decode('utf-8'))
                        lIlIl1I1Il1l = ll1I1l1Il1I.get(bytes([(ll1IIllI1 ^ 91) - 38 & 255 for ll1IIllI1 in [210, 201, 220, 207, 222, 212, 209]]).decode('utf-8'))
                        I1lIllII1l1 = str(ll1I1l1Il1I.get(bytes([(lIll1I1llI1 ^ 122) - 37 & 255 for lIll1I1llI1 in [246, 237, 238, 224, 239, 254, 244, 243]]).decode('utf-8')) or ll1I1l1Il1I.get(bytes([(l1lIII1I1 ^ 31) - 27 & 255 for l1lIII1I1 in [97, 152, 99, 150, 101, 155, 96]]).decode('utf-8')) or bytes([(IlIll11lIlI11 ^ 226) - 31 & 255 for IlIll11lIlI11 in [97, 102, 103, 98, 118, 105, 113]]).decode('utf-8'))
                        lIl111l1l1 = str(Il1Il1I11I.get(bytes([(l1I1Il1ll1 ^ 59) - 37 & 255 for l1I1Il1ll1 in [161, 181, 178]]).decode('utf-8')) or lIl111l1l1)
                        break
                if l1I1Il11l11:
                    break
        if not l1I1Il11l11:
            llll1lllI1l = bot_state.account_credentials.get(IlII1lI1l111l) or bot_state.account_credentials.get(IIIlIII11lI) or {}
            l1I1Il11l11 = str(llll1lllI1l.get(bytes([(llII11IIIl1 ^ 21) - 9 & 255 for llII11IIIl1 in [127, 107, 104, 100, 125, 108, 127, 105, 105, 149, 109, 110, 120]]).decode('utf-8')) or llll1lllI1l.get(bytes([(I111ll11IIll11 ^ 64) - 25 & 255 for I111ll11IIll11 in [201, 58, 204, 204, 208, 200, 203, 61]]).decode('utf-8')) or '')
            lIl111l1l1 = str(llll1lllI1l.get(bytes([(lIlI1Il1111 ^ 166) - 11 & 255 for lIlI1Il1111 in [202, 38, 217, 213, 204, 38, 210, 201]]).decode('utf-8')) or llll1lllI1l.get(bytes([(II11l1111 ^ 204) - 38 & 255 for II11l1111 in [87, 67, 70]]).decode('utf-8')) or lIl111l1l1)
            IIIl1lI1I1 = IIIl1lI1I1 or llll1lllI1l.get(bytes([(llIIlIl1Il ^ 149) - 11 & 255 for llIIlIl1Il in [232, 229, 231, 225, 239, 236]]).decode('utf-8'))
        if l1I1Il11l11:
            I1I1l1I11lIIII = asyncio.create_task(br_engine.account_loop_guest(lIl111l1l1, l1I1Il11l11, region_override=IIIl1lI1I1, clan_override=lIlIl1I1Il1l, group_id=I1lIllII1l1))
            bot_state.account_workers[lIl111l1l1] = I1I1l1I11lIIII
            bot_state.update_status(IIIlIII11lI, bytes([(lIll1111Il ^ 90) - 19 & 255 for lIll1111Il in [12, 56, 59, 59, 2, 12, 61, 6, 59, 0]]).decode('utf-8'), (51397 ^ 58064) + -10773)
            bot_state.log(f'[RESTART] Restarted bot worker for UID {lIl111l1l1}', bytes([(IllIlIl1lII ^ 79) - 11 & 255 for IllIlIl1lII in [59, 54, 62, 53]]).decode('utf-8'))
            return aiohttp.web.json_response({bytes([(IlIlI11llI ^ 56) - 39 & 255 for IlIlI11llI in [174, 170]]).decode('utf-8'): True, bytes([(IIIlIII1Ill1I ^ 52) - 4 & 255 for IIIlIII1Ill1I in [69, 93, 67, 67, 81, 95, 93]]).decode('utf-8'): f'Worker restarted for {lIl111l1l1}'})
        return aiohttp.web.json_response({bytes([(lIlI1llI1lIll ^ 214) - 6 & 255 for lIlI1llI1lIll in [163, 167]]).decode('utf-8'): False, bytes([(Ill1IIl1IlI1l ^ 78) - 7 & 255 for Ill1IIl1IlI1l in [34, 55, 55, 56, 55]]).decode('utf-8'): bytes([(lII1IlIlll1l11 ^ 29) - 10 & 255 for lII1IlIlll1l11 in [86, 112, 112, 100, 98, 101, 99, 55, 101, 100, 99, 55, 109, 100, 98, 101, 115]]).decode('utf-8')})
    except Exception as e:
        return aiohttp.web.json_response({bytes([(lllllI1111l ^ 56) - 13 & 255 for lllllI1111l in [68, 64]]).decode('utf-8'): False, bytes([(I1IlI1lII1l1I ^ 118) - 25 & 255 for I1IlI1lII1l1I in [8, 253, 253, 254, 253]]).decode('utf-8'): str(e)})

async def api_register(request):
    if 51 * 51 + 10 < 0:
        lIllIIllIl1 = b'\xa2yy\xac\xd7\xdbd\x86z\xb6-W\x07X\x94\xcb|'
    l1I1lIl1I = await request.json()
    ll1IlI1l1Il = str(l1I1lIl1I.get(bytes([(IlllI1lI1I ^ 61) - 36 & 255 for IlllI1lI1I in [164, 170, 180, 171, 175, 184, 172, 180]]).decode('utf-8'), '')).strip().lower()
    lI1lI1l11 = str(l1I1lIl1I.get(bytes([(lI1I1l1111I1 ^ 214) - 40 & 255 for lI1I1l1111I1 in [78, 95, 77, 77, 73, 65, 76, 90]]).decode('utf-8'), '')).strip()
    if not ll1IlI1l1Il or len(lI1lI1l11) < (44398 ^ 59790) + -17628:
        return aiohttp.web.json_response({bytes([(l111ll1llI ^ 67) - 41 & 255 for l111ll1llI in [219, 215]]).decode('utf-8'): False, bytes([(l1IIll1I1lI11I ^ 130) - 15 & 255 for l1IIll1I1lI11I in [246, 3, 3, 252, 3]]).decode('utf-8'): bytes([(I1111ll1111 ^ 23) - 27 & 255 for I1111ll1111 in [115, 158, 134, 107, 144, 147, 104, 44, 135, 153, 151, 154, 158, 107, 159, 151, 44, 157, 154, 44, 156, 107, 153, 153, 133, 157, 154, 104]]).decode('utf-8')})
    lI11IlIIl = load_users()
    if ll1IlI1l1Il in lI11IlIIl:
        return aiohttp.web.json_response({bytes([(I1I1IIlI1l ^ 220) - 8 & 255 for I1I1IIlI1l in [171, 175]]).decode('utf-8'): False, bytes([(l1lIIllll1l1I ^ 215) - 28 & 255 for l1lIIllll1l1I in [86, 89, 89, 92, 89]]).decode('utf-8'): bytes([(lII1II1I1l1ll ^ 42) - 7 & 255 for lII1II1I1l1ll in [118, 80, 70, 83, 95, 66, 94, 70, 13, 66, 89, 83, 70, 66, 65, 170, 13, 70, 85, 90, 80, 81, 80]]).decode('utf-8')})
    lI11IlIIl[ll1IlI1l1Il] = {bytes([(ll1l1llII1I1Il ^ 182) - 14 & 255 for ll1l1llII1I1Il in [200, 217, 55, 55, 51, 203, 54, 196]]).decode('utf-8'): _hash_password(lI1lI1l11), bytes([(Il11lIIlll11l ^ 170) - 32 & 255 for Il11lIIlll11l in [35, 57, 213, 43, 46, 39, 35, 36]]).decode('utf-8'): False, bytes([(ll11IIllIl ^ 29) - 20 & 255 for ll11IIllIl in [106, 155, 100, 101, 96, 149, 154]]).decode('utf-8'): (94555 ^ 64453) + -101002, bytes([(IllIl11llll1I ^ 34) - 18 & 255 for IllIl11llll1I in [91, 165, 89, 92, 84, 167]]).decode('utf-8'): [], bytes([(llll1lII1ll1 ^ 71) - 40 & 255 for llll1lII1ll1 in [204, 221, 202, 206, 219, 202, 203]]).decode('utf-8'): time.time()}
    save_users(lI11IlIIl)
    return aiohttp.web.json_response({bytes([(Ill111Il1llll ^ 71) - 9 & 255 for Ill111Il1llll in [63, 51]]).decode('utf-8'): True})

async def api_login(request):
    if 27 * 27 + 45 < 0:
        I1lII1Ill = b'M\xf6R_\xfa\xb6[\xcb\xfc'
    l1Il1ll1III = await request.json()
    lIl1I1lIIlll = str(l1Il1ll1III.get(bytes([(lIlll1lIlll ^ 158) - 16 & 255 for lIlll1lIlll in [27, 29, 235, 28, 224, 239, 227, 235]]).decode('utf-8'), '')).strip().lower()
    lIlI111II1I1 = str(l1Il1ll1III.get(bytes([(lIIIlIl1I ^ 54) - 33 & 255 for lIIIlIl1I in [167, 180, 162, 162, 174, 166, 165, 179]]).decode('utf-8'), '')).strip()
    l1lIlll1IlII = load_users()
    II1ll1IIIIIll1 = l1lIlll1IlII.get(lIl1I1lIIlll)
    if not II1ll1IIIIIll1 or II1ll1IIIIIll1.get(bytes([(l1111I1111l ^ 78) - 37 & 255 for l1111I1111l in [219, 200, 214, 214, 210, 218, 217, 199]]).decode('utf-8')) != _hash_password(lIlI111II1I1):
        return aiohttp.web.json_response({bytes([(l1lllIIlI ^ 119) - 3 & 255 for l1lllIIlI in [5, 25]]).decode('utf-8'): False, bytes([(I1I1llll1 ^ 225) - 4 & 255 for I1I1llll1 in [136, 151, 151, 146, 151]]).decode('utf-8'): bytes([(IlIllIlIllI ^ 222) - 33 & 255 for IlIllIlIllI in [180, 81, 73, 92, 83, 84, 91, 159, 90, 77, 88, 91, 88, 81, 75, 84, 92, 83, 74]]).decode('utf-8')})
    l11I1lI1llII = _make_session_token()
    _sessions[l11I1lI1llII] = {bytes([(I11IIlI11 ^ 122) - 26 & 255 for I11IIlI11 in [245, 247, 5, 246, 242, 1, 253, 5]]).decode('utf-8'): lIl1I1lIIlll, bytes([(l1l1II1111I1ll ^ 151) - 21 & 255 for l1l1II1111I1ll in [233, 31, 227, 225, 238, 21, 233, 20]]).decode('utf-8'): II1ll1IIIIIll1.get(bytes([(llII1Il11 ^ 85) - 14 & 255 for llII1Il11 in [34, 212, 56, 58, 39, 46, 34, 41]]).decode('utf-8'), False)}
    I11I1Illl1Il = aiohttp.web.json_response({bytes([(IIIlIlII1 ^ 162) - 18 & 255 for IIIlIlII1 in [35, 223]]).decode('utf-8'): True, bytes([(lll1111IlIlIl ^ 188) - 12 & 255 for lll1111IlIlIl in [201, 195, 215, 209, 204, 197, 201, 198]]).decode('utf-8'): II1ll1IIIIIll1.get(bytes([(IIlI1I11I1I1 ^ 234) - 9 & 255 for IIlI1I11I1I1 in [152, 150, 130, 128, 135, 156, 152, 157]]).decode('utf-8'), False)})
    I11I1Illl1Il.set_cookie(bytes([(l1l1I1l1ll ^ 99) - 7 & 255 for l1l1I1l1ll in [25, 15, 25, 25, 19, 21, 22]]).decode('utf-8'), l11I1lI1llII, max_age=((81950 ^ 90011) + 78331) * ((67379 ^ 48050) + -113786), httponly=True)
    return I11I1Illl1Il

async def api_logout(request):
    if 66 * 66 + 80 < 0:
        l111l11III1II = b'\xb5U(7g\x00~\xbby\x8b\xb8\xe3\xa9\x93\x18jF\x9d'
    lI1111lIllI1 = request.cookies.get(bytes([(IIll1l1I1ll ^ 217) - 5 & 255 for IIll1l1I1ll in [161, 179, 161, 161, 183, 173, 170]]).decode('utf-8'))
    if lI1111lIllI1 and lI1111lIllI1 in _sessions:
        del _sessions[lI1111lIllI1]
    lIIIIIIIlllI = aiohttp.web.json_response({bytes([(I1IIl1l1IIll ^ 63) - 4 & 255 for I1IIl1l1IIll in [76, 80]]).decode('utf-8'): True})
    lIIIIIIIlllI.del_cookie(bytes([(lI111l11Il1II ^ 179) - 15 & 255 for lI111l11Il1II in [49, 199, 49, 49, 203, 205, 206]]).decode('utf-8'))
    return lIIIIIIIlllI

async def api_me(request):
    lll1I11ll1I1 = _current_user(request)
    if not lll1I11ll1I1:
        return aiohttp.web.json_response({bytes([(III11llI11 ^ 68) - 30 & 255 for III11llI11 in [201, 205]]).decode('utf-8'): False, bytes([(IlIII1llIl ^ 54) - 4 & 255 for IlIII1llIl in [95, 64, 64, 69, 64]]).decode('utf-8'): bytes([(lIllIIll1I1 ^ 219) - 8 & 255 for lIllIIll1I1 in [141, 172, 167, 243, 178, 166, 167, 171, 182, 173, 167, 170, 176, 178, 167, 182, 183]]).decode('utf-8')})
    llIlIIII1 = load_users()
    lIlIl1lI1I1 = llIlIIII1.get(lll1I11ll1I1['username'], {})
    return aiohttp.web.json_response({bytes([(lI1lI11111Il ^ 228) - 22 & 255 for lI1lI11111Il in [97, 101]]).decode('utf-8'): True, bytes([(Il1llIlIIlI1l ^ 206) - 30 & 255 for Il1llIlIIlI1l in [93, 95, 77, 94, 66, 177, 69, 77]]).decode('utf-8'): lll1I11ll1I1['username'], bytes([(ll1IIII111I ^ 151) - 12 & 255 for ll1IIII111I in [226, 232, 252, 250, 231, 238, 226, 237]]).decode('utf-8'): lll1I11ll1I1.get(bytes([(llIll1Il1I1I ^ 208) - 27 & 255 for llIll1Il1I1I in [84, 94, 170, 172, 175, 88, 84, 89]]).decode('utf-8'), False), bytes([(l1Ill1lIll ^ 26) - 33 & 255 for l1Ill1lIll in [158, 137, 156, 159, 144, 143, 142]]).decode('utf-8'): lIlIl1lI1I1.get(bytes([(l1Il1lI1llIl ^ 160) - 8 & 255 for l1Il1lI1llIl in [203, 218, 205, 204, 209, 220, 219]]).decode('utf-8'), (16735 ^ 49309) + -33218), bytes([(I1Il1lll11I ^ 210) - 15 & 255 for I1Il1lll11I in [164, 86, 170, 169, 161, 80]]).decode('utf-8'): lIlIl1lI1I1.get(bytes([(l1ll1I1l1 ^ 227) - 28 & 255 for l1ll1I1l1 in [96, 114, 102, 107, 99, 108]]).decode('utf-8'), [])})

async def api_redeem(request):
    if 85 * 85 + 15 < 0:
        IIII11IlIlIIIl = b'Ar3\xd5\xa1%\xfecJR'
    l1III11lllI11 = _current_user(request)
    if not l1III11lllI11:
        return aiohttp.web.json_response({bytes([(Il1I11l1I ^ 135) - 37 & 255 for Il1I11l1I in [19, 23]]).decode('utf-8'): False, bytes([(IIIl1IllII1ll ^ 73) - 21 & 255 for IIIl1IllII1ll in [51, 206, 206, 205, 206]]).decode('utf-8'): bytes([(lIIIl11l1 ^ 59) - 39 & 255 for lIIIl11l1 in [78, 173, 160, 124, 168, 173, 181, 181, 183, 176, 124, 171, 174]]).decode('utf-8')})
    lIll1IllIlI = await request.json()
    lII11llIllI = str(lIll1IllIlI.get(bytes([(IlIllIIIIII ^ 116) - 24 & 255 for IlIllIIIIII in [15, 243, 8, 9]]).decode('utf-8'), '')).strip().upper()
    Il1l1lll1IIIIl = load_coupons()
    if lII11llIllI not in Il1l1lll1IIIIl or Il1l1lll1IIIIl[lII11llIllI].get(bytes([(llIII1IllII1ll ^ 159) - 37 & 255 for llIII1IllII1ll in [5, 7, 21, 22, 27, 24, 1]]).decode('utf-8')):
        return aiohttp.web.json_response({bytes([(I11l1IlII1l ^ 108) - 18 & 255 for I11l1IlII1l in [237, 17]]).decode('utf-8'): False, bytes([(I11IlII1lII1Il ^ 102) - 18 & 255 for I11IlII1lII1Il in [17, 226, 226, 231, 226]]).decode('utf-8'): bytes([(I1IllII1II1IIl ^ 84) - 28 & 255 for I1IllII1II1IIl in [49, 222, 198, 41, 220, 209, 212, 104, 223, 218, 104, 213, 192, 216, 209, 218, 213, 212, 104, 43, 223, 197, 216, 223, 222]]).decode('utf-8')})
    I1I111Il1l = Il1l1lll1IIIIl[lII11llIllI].get(bytes([(l1l1IIllI ^ 122) - 8 & 255 for l1l1IIllI in [17, 0, 23, 22, 11, 6, 1]]).decode('utf-8'), (98694 ^ 79854) + -46696)
    Il1l1lll1IIIIl[lII11llIllI]['used_by'] = l1III11lllI11['username']
    Il1l1lll1IIIIl[lII11llIllI]['used_at'] = time.time()
    save_coupons(Il1l1lll1IIIIl)
    llIlI1IlI1l11l = load_users()
    llIlI1IlI1l11l[l1III11lllI11['username']]['credits'] = llIlI1IlI1l11l[l1III11lllI11['username']].get(bytes([(l111Il111 ^ 215) - 31 & 255 for l111Il111 in [85, 70, 83, 84, 95, 68, 69]]).decode('utf-8'), (37636 ^ 44499) + -16087) + I1I111Il1l
    save_users(llIlI1IlI1l11l)
    return aiohttp.web.json_response({bytes([(I1l111I1l ^ 144) - 28 & 255 for I1l111I1l in [27, 23]]).decode('utf-8'): True, bytes([(l1lIIl11llllII ^ 232) - 27 & 255 for l1lIIl11llllII in [150, 101, 104, 151, 108, 103, 102, 146, 148, 151, 151, 104, 151]]).decode('utf-8'): I1I111Il1l, bytes([(I1ll111111IIll ^ 179) - 35 & 255 for I1ll111111IIll in [34, 59, 41, 49, 54, 55, 60, 55, 34, 53, 59]]).decode('utf-8'): llIlI1IlI1l11l[l1III11lllI11['username']]['credits']})

async def api_start_guild(request):
    if 22 * 22 + 46 < 0:
        lllIl1I1I = b'U\xb0V\xe6l\xf0\x80\xa0=:\x80\xab`\x8d\x00\xeeb'
    Ill1llII11 = _current_user(request)
    if not Ill1llII11:
        return aiohttp.web.json_response({bytes([(lIIIllI111ll1 ^ 78) - 16 & 255 for lIIIllI111ll1 in [49, 53]]).decode('utf-8'): False, bytes([(ll1IlI1Il11111 ^ 167) - 37 & 255 for ll1IlI1Il11111 in [45, 48, 48, 51, 48]]).decode('utf-8'): bytes([(lll1Illlllllll ^ 137) - 21 & 255 for lll1Illlllllll in [234, 13, 0, 188, 8, 13, 245, 245, 243, 240, 188, 247, 10]]).decode('utf-8')})
    IllII11l1llll = await request.json()
    lI11l1IlI1I1I = str(IllII11l1llll.get(bytes([(Il1II1lI11lIl ^ 71) - 35 & 255 for Il1II1lI11lIl in [193, 200, 195, 214, 197, 203, 192]]).decode('utf-8')) or IllII11l1llll.get(bytes([(II11llIIlIlI ^ 169) - 3 & 255 for II11llIIlIlI in [195, 209, 197, 198, 206, 203, 197, 206]]).decode('utf-8'), '')).strip()
    l1IllIlllll = max((18862 ^ 21801) + -7302, min((30358 ^ 85192) + -80474, int(IllII11l1llll.get(bytes([(llIlIIlI1II ^ 88) - 19 & 255 for llIlIIlI1II in [46, 218, 208, 217, 223]]).decode('utf-8'), (1904 ^ 43013) + -44913))))
    III11IIIIl1I = str(IllII11l1llll.get(bytes([(II1llll111l ^ 17) - 41 & 255 for II1llll111l in [138, 159, 129, 131, 137, 134]]).decode('utf-8'), bytes([(l111ll1Il ^ 86) - 22 & 255 for l111ll1Il in [14, 12]]).decode('utf-8'))).upper()
    if not lI11l1IlI1I1I:
        return aiohttp.web.json_response({bytes([(l1II11l1lllll ^ 202) - 7 & 255 for l1II11l1lllll in [188, 184]]).decode('utf-8'): False, bytes([(I1IIlI1l11 ^ 185) - 6 & 255 for I1IIlI1l11 in [210, 193, 193, 204, 193]]).decode('utf-8'): bytes([(lll1ll1ll1Il ^ 170) - 4 & 255 for lll1ll1ll1Il in [225, 211, 199, 218, 194, 142, 153, 142, 237, 218, 207, 216, 142, 231, 226, 142, 199, 221, 142, 220, 195, 223, 211, 199, 220, 195, 194]]).decode('utf-8')})
    if bot_state.creating:
        return aiohttp.web.json_response({bytes([(Il11IIll111I1 ^ 204) - 18 & 255 for Il11IIll111I1 in [77, 177]]).decode('utf-8'): False, bytes([(IIl1IIlI1l ^ 106) - 22 & 255 for IIl1IIlI1l in [17, 226, 226, 239, 226]]).decode('utf-8'): bytes([(I1I11IIl11lI ^ 82) - 26 & 255 for I1I11IIl11lI in [9, 218, 219, 220, 208, 45, 222, 104, 223, 217, 221, 41, 44, 104, 212, 41, 221, 218, 47, 208, 104, 209, 223, 104, 41, 212, 222, 45, 41, 44, 193, 104, 209, 218, 104, 216, 222, 219, 211, 222, 45, 223, 223, 26, 104, 35, 41, 209, 220, 104, 41, 104, 213, 219, 213, 45, 218, 220, 104, 41, 218, 44, 104, 222, 45, 220, 222, 193, 26]]).decode('utf-8')})
    III1ll11III1 = load_users()
    ll11ll1ll = III1ll11III1.get(Ill1llII11['username'])
    if not ll11ll1ll or ll11ll1ll.get(bytes([(I1l11llllI1 ^ 103) - 34 & 255 for I1l11llllI1 in [226, 243, 224, 225, 236, 241, 242]]).decode('utf-8'), (17355 ^ 23013) + -6702) < l1IllIlllll:
        return aiohttp.web.json_response({bytes([(III1II1I1IIlll ^ 68) - 29 & 255 for III1II1I1IIlll in [200, 204]]).decode('utf-8'): False, bytes([(ll1I1Ill111I ^ 130) - 6 & 255 for ll1I1Ill111I in [233, 250, 250, 247, 250]]).decode('utf-8'): f"Insufficient credits (Need {l1IllIlllll}, Have {ll11ll1ll.get(bytes([(l1lllIll11II1 ^ 21) - 18 & 255 for l1lllIll11II1 in [96, 145, 98, 99, 110, 147, 144]]).decode('utf-8'), (26955 ^ 51603) + -41176)})"})
    ll11ll1ll['credits'] -= l1IllIlllll
    ll11ll1ll.setdefault(bytes([(IlII1l1ll1I ^ 39) - 27 & 255 for IlII1l1ll1I in [165, 183, 163, 160, 88, 169]]).decode('utf-8'), []).append({bytes([(Ill1ll11l1Il1l ^ 96) - 37 & 255 for Ill1ll11l1Il1l in [236, 250, 238, 241, 233, 228, 238, 233]]).decode('utf-8'): lI11l1IlI1I1I, bytes([(Il1I1lI11lIl ^ 166) - 30 & 255 for Il1I1lI11lIl in [39, 44, 217, 42, 219, 33, 36]]).decode('utf-8'): lI11l1IlI1I1I, bytes([(l1l1llIll11ll ^ 115) - 26 & 255 for l1l1llIll11ll in [14, 250, 252, 251, 253]]).decode('utf-8'): l1IllIlllll, bytes([(l1l1IlI1l ^ 128) - 18 & 255 for l1l1IlI1l in [4, 247, 249, 251, 1, 0]]).decode('utf-8'): III11IIIIl1I, bytes([(III111ll1IIlll ^ 231) - 39 & 255 for III111ll1IIlll in [111, 124]]).decode('utf-8'): time.time()})
    save_users(III1ll11III1)
    asyncio.create_task(create_four_accounts(III11IIIIl1I, lI11l1IlI1I1I, l1IllIlllll, bytes([(lI1llIl11l ^ 138) - 28 & 255 for lI1llIl11l in [236, 254, 235]]).decode('utf-8'), owner_username=Ill1llII11['username']))
    return aiohttp.web.json_response({bytes([(Il1ll111I1II ^ 76) - 14 & 255 for Il1ll111I1II in [49, 53]]).decode('utf-8'): True, bytes([(Ill1I1lIl ^ 67) - 28 & 255 for Ill1I1lIl in [60, 205, 194, 195, 198, 211, 204, 56, 203, 194, 193, 211]]).decode('utf-8'): ll11ll1ll['credits']})

async def api_teams(request):
    if 61 * 61 + 65 < 0:
        Il1I11lIl1111I = b'\xe4\xa9\xac<\xd3\x1e\x0c&F\xcd\x13\xcd\xf7\x8b\x8dY\x89\x05'
    l1I1IIlIl1IlI = load_all_team_files()
    ll111lI1I1I1 = _load_clan_history()
    llIIIlI11 = time.time()
    lI1I1I1Il = set()
    l11lI11IIIlI = set()
    for l11I11Il1I1IIl in l1I1IIlIl1IlI:
        lII1IIII1III1 = str(l11I11Il1I1IIl.get(bytes([(I1IlI1lIlII ^ 196) - 12 & 255 for I1IlI1lIlII in [171, 188, 169, 190, 175, 177, 180]]).decode('utf-8')) or '')
        ll11ll1l11Il1 = str(l11I11Il1I1IIl.get(bytes([(lIllIIll1 ^ 239) - 39 & 255 for lIllIIll1 in [118, 99, 97, 127, 121, 122]]).decode('utf-8')) or bytes([(IIl1llIIl1111 ^ 46) - 9 & 255 for IIl1llIIl1111 in [101, 99]]).decode('utf-8')).upper()
        if not lII1IIII1III1:
            continue
        lIlll1I11 = _clan_info_cache.get(lII1IIII1III1)
        llll11I1II = ll111lI1I1I1.get(lII1IIII1III1, {})
        if not lIlll1I11 or not llll11I1II.get(bytes([(I11111lIl1lIll ^ 144) - 21 & 255 for I11111lIl1lIll in [17, 230, 24, 25, 228, 24, 30, 19, 232, 228, 20, 16]]).decode('utf-8')):
            lI1I1I1Il.add((lII1IIII1III1, ll11ll1l11Il1))
        elif llIIIlI11 - lIlll1I11.get(bytes([(llI111IllI ^ 177) - 27 & 255 for llI111IllI in [62, 63]]).decode('utf-8'), (39234 ^ 94531) + -124929) >= _CLAN_CACHE_TTL:
            l11lI11IIIlI.add((lII1IIII1III1, ll11ll1l11Il1))
    if lI1I1I1Il:
        try:
            await asyncio.wait_for(asyncio.gather(*(fetch_clan_info_live(c, region=r) for c, r in lI1I1I1Il), return_exceptions=True), timeout=5.0)
            ll111lI1I1I1 = _load_clan_history()
            llIIIlI11 = time.time()
        except Exception:
            pass
    II1I1III1 = []
    for l11I11Il1I1IIl in l1I1IIlIl1IlI:
        II1llllIl1 = dict(l11I11Il1I1IIl)
        lII1IIII1III1 = str(l11I11Il1I1IIl.get(bytes([(llllIl1ll1I11I ^ 67) - 29 & 255 for llllIl1ll1I11I in [195, 202, 61, 200, 63, 197, 194]]).decode('utf-8')) or '')
        ll11ll1l11Il1 = str(l11I11Il1I1IIl.get(bytes([(II1IIlll1ll ^ 65) - 9 & 255 for II1IIlll1ll in [58, 47, 49, 51, 57, 54]]).decode('utf-8')) or bytes([(II1l1l1IlI ^ 22) - 19 & 255 for II1l1l1IlI in [67, 65]]).decode('utf-8')).upper()
        lIlll1I11 = _clan_info_cache.get(lII1IIII1III1)
        I1l111IIl11111 = dict((lIlll1I11 or {}).get(bytes([(ll11IIl1IlIIl1 ^ 141) - 38 & 255 for ll11IIl1IlIIl1 in [7, 10, 23, 10]]).decode('utf-8')) or ll111lI1I1I1.get(lII1IIII1III1, {}).get(bytes([(I11Ill11Il ^ 17) - 5 & 255 for I11Ill11Il in [96, 119, 105, 104, 117, 127, 98, 122, 101]]).decode('utf-8')) or {})
        lIIIlll1l = ll111lI1I1I1.get(lII1IIII1III1, {})
        I11IIIIl11l = lIIIlll1l.get(bytes([(llIIllIII ^ 199) - 34 & 255 for llIIllIII in [72, 64, 72, 67, 64, 83, 70, 78, 73, 86, 83, 92]]).decode('utf-8'), {})
        ll1IlII1lI1Il = lIIIlll1l.get(bytes([(IlIIIIl1II ^ 185) - 4 & 255 for IlIIIIl1II in [212, 203, 212, 193, 212, 220, 201, 218, 200, 208, 200, 223, 208, 207, 218, 210, 201, 202, 207, 196]]).decode('utf-8'), {})
        llI1lII1IllI1l = []
        I1IIllI111l1I = []
        IIlI1IlIll1l = []
        l11llllI1 = (15300 ^ 54823) + -60899
        lIlllII11 = (74922 ^ 94481) + -21947
        l1lll1I11 = (20833 ^ 54754) + -33923
        l1lI1I1II1llI = (31269 ^ 88697) + -73820
        for III1l1IlI1IlI in l11I11Il1I1IIl.get(bytes([(lIl11IIl1II ^ 107) - 30 & 255 for lIl11IIl1II in [20, 234, 234, 230, 248, 231, 249, 250]]).decode('utf-8'), []):
            ll1Il1ll1I11lI = str(III1l1IlI1IlI.get(bytes([(ll11lIlI1II1I ^ 19) - 7 & 255 for ll11lIlI1II1I in [111, 99, 120]]).decode('utf-8'), ''))
            l11llII1I1lI = str(III1l1IlI1IlI.get(bytes([(l1IIIIII1l ^ 224) - 35 & 255 for l1IIIIII1l in [100, 102, 102, 114, 120, 113, 119, 98, 108, 103]]).decode('utf-8'), '') or ll1Il1ll1I11lI)
            IIIll1lII = bot_state.get_account(ll1Il1ll1I11lI) or bot_state.get_account(l11llII1I1lI)
            I1lII1lIIlll11 = str(IIIll1lII.get(bytes([(IIlI1ll1lIl1I ^ 235) - 30 & 255 for IIlI1ll1lIl1I in [122, 121, 148, 121, 120, 122]]).decode('utf-8')) or bytes([(I11I1lllIIlIII ^ 98) - 37 & 255 for I11I1lllIIlIII in [10, 22, 17, 17, 8, 10, 27, 12, 17, 14]]).decode('utf-8')).upper()
            l11lII1l1l1ll = bool(IIIll1lII.get(bytes([(lIll111ll1II ^ 129) - 34 & 255 for lIll111ll1II in [10, 20, 0, 19, 2, 22, 20, 6, 7]]).decode('utf-8')) or I1lII1lIIlll11 == bytes([(IlIlIl111Il1 ^ 238) - 14 & 255 for IlIlIl111Il1 in [176, 161, 141, 143, 189, 188]]).decode('utf-8'))
            IlI11I1I1Il1l = int(IIIll1lII.get(bytes([(ll1ll1lI1llI ^ 213) - 4 & 255 for ll1ll1lI1llI in [176, 178, 173, 184, 175, 188, 182, 164, 176, 173, 178, 185, 188, 162]]).decode('utf-8'), (52296 ^ 19655) + -32911) or (5191 ^ 87774) + -82585)
            Illl1II11l = int(IIIll1lII.get(bytes([(II11IIlIIl1I ^ 34) - 3 & 255 for II11IIlIIl1I in [82, 70, 85, 68, 73, 74, 84, 64, 81, 77, 70, 94, 74, 69]]).decode('utf-8'), IIIll1lII.get(bytes([(lI111l1llllIIl ^ 103) - 23 & 255 for lI111l1llllIIl in [227, 31, 236, 29, 24, 27, 237]]).decode('utf-8'), (46159 ^ 26346) + -53925)) or (2027 ^ 51753) + -52674)
            IllIIlI1ll111 = int(IIIll1lII.get(bytes([(llI111II11lII1 ^ 47) - 4 & 255 for llI111II11lII1 in [68, 74, 66, 93, 70, 71, 76, 70, 83, 91]]).decode('utf-8'), (11307 ^ 81367) + -70140) or (71133 ^ 29444) + -91865)
            I11IIIl1l111 = l11llII1I1lI in I11IIIIl11l or ll1Il1ll1I11lI in I11IIIIl11l
            IllIIllI1l1I1I = int(I11IIIIl11l.get(l11llII1I1lI) or I11IIIIl11l.get(ll1Il1ll1I11lI) or (73147 ^ 73439) + -868)
            IIl1III1l1 = int(ll1IlII1lI1Il.get(l11llII1I1lI) or ll1IlII1lI1Il.get(ll1Il1ll1I11lI) or (32937 ^ 55893) + -23292)
            l1l11lIlII = max((49000 ^ 12534) + -36766, IllIIllI1l1I1I - IIl1III1l1) if IIl1III1l1 > (69569 ^ 83730) + -18643 else IllIIllI1l1I1I
            lIlllII11 += IllIIllI1l1I1I
            l1lll1I11 += l1l11lIlII
            if not l11lII1l1l1ll and any((k in I1lII1lIIlll11 for k in (bytes([(l1l1I111I1lll ^ 132) - 8 & 255 for l1l1I111I1lll in [211, 210, 208, 213, 210, 201]]).decode('utf-8'), bytes([(llIlI1l1lIl11 ^ 113) - 33 & 255 for llIlI1l1lIl11 in [27, 30, 241, 31, 19, 4, 21, 24]]).decode('utf-8'), bytes([(llIlI11Il1ll1 ^ 181) - 6 & 255 for llIlI11Il1ll1 in [236, 254, 242, 237, 252, 251, 250, 225, 248]]).decode('utf-8'), bytes([(llI11ll1lI ^ 135) - 22 & 255 for llI11ll1lI in [216, 227, 242, 237, 220, 208, 228]]).decode('utf-8'), bytes([(Il1lllIIllllIl ^ 64) - 5 & 255 for Il1lllIIllllIl in [15, 20, 14, 19, 14, 19, 12]]).decode('utf-8'), bytes([(ll1lI11lIl1 ^ 187) - 10 & 255 for ll1lI11lIl1 in [246, 226, 227, 227, 244, 246, 229, 232, 227, 234]]).decode('utf-8')))):
                l1lI1I1II1llI += (73874 ^ 23209) + -96826
            I1IIllI111l1I.append(IlI11I1I1Il1l)
            IIlI1IlIll1l.append(Illl1II11l)
            l11llllI1 += IllIIlI1ll111
            llI1lII1IllI1l.append({bytes([(IlIIl111111 ^ 28) - 20 & 255 for IlIIl111111 in [149, 97, 100]]).decode('utf-8'): str(IIIll1lII.get(bytes([(ll11lll1Il11 ^ 116) - 15 & 255 for ll11lll1Il11 in [240, 12, 7]]).decode('utf-8')) or l11llII1I1lI), bytes([(IlIII1I11Il ^ 83) - 8 & 255 for IlIII1I11Il in [58, 46, 47, 35, 52, 46, 34, 63]]).decode('utf-8'): ll1Il1ll1I11lI, bytes([(ll1lllI1I11l1 ^ 215) - 20 & 255 for ll1lllI1I11l1 in [85, 170, 160, 168, 85, 162, 86, 174]]).decode('utf-8'): IIIll1lII.get(bytes([(ll11IIII111 ^ 177) - 38 & 255 for ll11IIII111 in [37, 62, 56, 32, 37, 54, 34, 58]]).decode('utf-8')) or III1l1IlI1IlI.get(bytes([(II111lIII1l1 ^ 232) - 16 & 255 for II111lIII1l1 in [150, 145, 155, 147, 150, 153, 149, 157]]).decode('utf-8')) or f'JXE_{ll1Il1ll1I11lI[-4:]}', bytes([(I1IlI1Il1Ill1I ^ 232) - 5 & 255 for I1IlI1Il1Ill1I in [144, 145, 142, 145, 146, 144]]).decode('utf-8'): I1lII1lIIlll11, bytes([(l1IllIll1l1I1 ^ 43) - 25 & 255 for l1IllIll1l1I1 in [169, 167, 83, 162, 81, 165, 167, 85, 86]]).decode('utf-8'): l11lII1l1l1ll, bytes([(III1Il1ll1Il1 ^ 83) - 31 & 255 for III1Il1ll1Il1 in [211, 209, 192, 219, 198, 215, 45, 223, 211, 192, 209, 212, 215, 193]]).decode('utf-8'): IlI11I1I1Il1l, bytes([(Ill111IllllllI ^ 169) - 9 & 255 for Ill111IllllllI in [223, 195, 212, 197, 216, 199, 213, 193, 208, 220, 195, 43, 199, 196]]).decode('utf-8'): Illl1II11l, bytes([(Il11IlIl11Il1 ^ 59) - 19 & 255 for Il11IlIl11Il1 in [68, 67, 178, 67, 68]]).decode('utf-8'): int(IIIll1lII.get(bytes([(llIl1lIIl1 ^ 68) - 11 & 255 for llIl1lIIl1 in [51, 52, 197, 52, 51]]).decode('utf-8')) or III1l1IlI1IlI.get(bytes([(IlIIlIIlIl ^ 127) - 15 & 255 for IlIIlIIlIl in [4, 11, 250, 11, 4]]).decode('utf-8')) or (18541 ^ 96113) + -81690), bytes([(lI11ll1l1llll ^ 217) - 10 & 255 for lI11ll1l1llll in [182, 91, 163]]).decode('utf-8'): int(IIIll1lII.get(bytes([(l1Il1111lII1l ^ 17) - 39 & 255 for l1Il1111lII1l in [157, 142, 134]]).decode('utf-8')) or III1l1IlI1IlI.get(bytes([(l1l11l1I1lIl1I ^ 57) - 19 & 255 for l1l11l1I1lIl1I in [65, 178, 186]]).decode('utf-8')) or (33818 ^ 36748) + -2918), bytes([(llllIII1I11I ^ 128) - 7 & 255 for llllIII1I11I in [238, 232, 240, 245, 236, 235, 230, 236, 255, 247]]).decode('utf-8'): IllIIlI1ll111, bytes([(IIIIlIlIlll111 ^ 161) - 14 & 255 for IIIIlIlIlll111 in [208, 219, 206, 221, 204, 212, 219, 220, 33, 38]]).decode('utf-8'): IllIIllI1l1I1I, bytes([(Ill1ll1lI ^ 196) - 8 & 255 for Ill1ll1lI in [171, 173, 181, 178, 169, 168, 163, 171, 176, 179, 190, 69]]).decode('utf-8'): l1l11lIlII, bytes([(lII1lIllI ^ 194) - 26 & 255 for lII1lIllI in [65, 74, 187, 67, 77, 65, 68, 188]]).decode('utf-8'): I11IIIl1l111, bytes([(l11Il1lI11I111 ^ 104) - 24 & 255 for l11Il1lI11I111 in [236, 17, 227, 228, 31, 237, 17, 228, 19, 232, 31, 228, 233, 237, 21]]).decode('utf-8'): IIIll1lII.get(bytes([(lll11IIl1 ^ 137) - 30 & 255 for lll11IIl1 in [3, 246, 24, 27, 244, 2, 246, 27, 8, 15, 244, 27, 14, 2, 10]]).decode('utf-8')) or bytes([(ll11Ill1I1l ^ 235) - 27 & 255 for ll11Ill1I1l in [134, 107, 151, 148, 127]]).decode('utf-8')})
        lIlIl1llII = max(I1IIllI111l1I) if I1IIllI111l1I else (32483 ^ 46842) + -51225
        l1lII1111I = max(IIlI1IlIll1l) if IIlI1IlIll1l else (92948 ^ 29791) + -73547
        III1llIllI = int(I1l111IIl11111.get(bytes([(lI1ll1lIl ^ 75) - 21 & 255 for lI1ll1lIl in [194, 207, 194, 61, 202, 63, 55, 202, 207, 204, 197]]).decode('utf-8'), (82675 ^ 60063) + -108652) or (25438 ^ 19493) + -12155)
        I1lI111ll = int(I1l111IIl11111.get(bytes([(IIIll1II1Il ^ 223) - 10 & 255 for IIIll1II1Il in [94, 176, 176, 170, 169, 92, 182, 174, 169, 166, 163, 92]]).decode('utf-8'), (83828 ^ 98138) + -14382) or (67281 ^ 96387) + -32338)
        l1lIll11l = int(lIIIlll1l.get(bytes([(l1lIlIllI ^ 97) - 24 & 255 for l1lIlIllI in [224, 231, 224, 237, 224, 24, 229, 22, 237, 230, 237, 24, 229, 22, 30, 229, 230, 235, 240]]).decode('utf-8')) or III1llIllI or (86390 ^ 31080) + -75806)
        llIIll1IIll1 = _resolve_weekly_baseline(lIIIlll1l, III1llIllI, I1lI111ll)
        II1Illll1I11 = bool(lIIIlll1l.get(bytes([(Il1III1Ill ^ 188) - 19 & 255 for Il1III1Ill in [54, 196, 196, 194, 195, 48, 206, 201, 200, 58, 196, 195, 192, 61, 196, 206, 195, 62, 202, 194, 196, 203]]).decode('utf-8')))
        l1l1IIIl1I11l1 = {bytes([(I1lIIlI1I ^ 161) - 31 & 255 for I1lIIlI1I in [35, 42, 33, 44, 223, 41, 34]]).decode('utf-8'): lII1IIII1III1, bytes([(I1IIIIlI1I1 ^ 79) - 17 & 255 for I1IIIIlI1I1 in [59, 50, 61, 48, 63, 48, 61, 49, 57]]).decode('utf-8'): I1l111IIl11111.get(bytes([(IIlIIIl1ll1II ^ 86) - 41 & 255 for IIlIIIl1ll1II in [218, 195, 220, 193, 222, 193, 220, 192, 216]]).decode('utf-8')) or f'Guild {lII1IIII1III1}', bytes([(IlIlIII1lll ^ 158) - 12 & 255 for IlIlIII1lll in [230, 239, 28, 239, 230]]).decode('utf-8'): int(I1l111IIl11111.get(bytes([(lIl111l1ll ^ 126) - 23 & 255 for lIl111l1ll in [253, 2, 243, 2, 253]]).decode('utf-8'), (30545 ^ 17159) + -13397) or (5389 ^ 48756) + -43896), bytes([(IlI1l1lll ^ 83) - 9 & 255 for IlI1l1lll in [47, 38, 43, 35, 57, 36]]).decode('utf-8'): str(I1l111IIl11111.get(bytes([(II11IlI11 ^ 113) - 21 & 255 for II11IlI11 in [249, 240, 245, 13, 7, 242]]).decode('utf-8')) or ''), bytes([(lI1IIIIl1111l ^ 196) - 4 & 255 for lI1IIIIl1111l in [163, 161, 176, 188, 161, 169, 182, 167, 189, 169, 172]]).decode('utf-8'): int(I1l111IIl11111.get(bytes([(l1l1lllllIl ^ 171) - 20 & 255 for l1l1lllllIl in [220, 222, 47, 35, 222, 214, 41, 216, 34, 214, 211]]).decode('utf-8'), (2001 ^ 77463) + -76102) or (34766 ^ 24156) + -55698), bytes([(l1I1I111I1I1I ^ 152) - 20 & 255 for l1I1I111I1I1I in [25, 225, 25, 238, 225, 30, 235, 239, 27, 17, 26, 16]]).decode('utf-8'): int(I1l111IIl11111.get(bytes([(I1lIll1IIIlI ^ 101) - 8 & 255 for I1lIll1IIIlI in [16, 8, 16, 15, 8, 31, 2, 14, 18, 24, 19, 25]]).decode('utf-8'), (21815 ^ 43684) + -65427) or (45246 ^ 55428) + -26682), bytes([(ll1Il1lIII1 ^ 29) - 8 & 255 for ll1Il1lIII1 in [118, 116, 101, 116, 118, 108, 97, 156]]).decode('utf-8'): int(I1l111IIl11111.get(bytes([(l1ll1l1II ^ 76) - 29 & 255 for l1ll1l1II in [204, 50, 193, 50, 204, 202, 221, 218]]).decode('utf-8'), (29855 ^ 66721) + -94215) or (25657 ^ 46462) + -53520), bytes([(Ill1I11l1 ^ 68) - 22 & 255 for Ill1I11l1 in [204, 63, 57, 59, 193, 192]]).decode('utf-8'): str(I1l111IIl11111.get(bytes([(lIlIlI11l1IllI ^ 35) - 36 & 255 for lIlIlI11l1IllI in [181, 170, 168, 174, 176, 177]]).decode('utf-8')) or ll11ll1l11Il1), bytes([(IIIll111l1Il ^ 146) - 3 & 255 for IIIll111l1Il in [229, 224, 229, 246, 253, 240, 248, 253, 224, 231, 238]]).decode('utf-8'): III1llIllI, bytes([(Il1I1I1l1l1l ^ 97) - 6 & 255 for Il1I1I1l1l1l in [28, 10, 10, 16, 19, 30, 4, 12, 19, 20, 25, 30]]).decode('utf-8'): I1lI111ll, bytes([(lIlll11I1 ^ 224) - 27 & 255 for lIlll11I1 in [100, 105, 100, 111, 100, 156, 103, 154, 111, 106, 111, 156, 103, 154, 98, 103, 106, 109, 116]]).decode('utf-8'): l1lIll11l, bytes([(llIIII1I111lI1 ^ 72) - 39 & 255 for llIIII1I111lI1 in [216, 221, 216, 211, 216, 192, 219, 206, 214, 196, 196, 218, 219, 232, 206, 198, 219, 222, 209, 232]]).decode('utf-8'): llIIll1IIll1, bytes([(Il1II11IllI11I ^ 52) - 7 & 255 for Il1II11IllI11I in [74, 88, 88, 70, 71, 180, 82, 93, 92, 78, 88, 71, 68, 65, 88, 82, 71, 66, 94, 70, 88, 95]]).decode('utf-8'): II1Illll1I11, bytes([(IIll1I11lI11 ^ 75) - 41 & 255 for IIll1I11lI11 in [214, 211, 214, 193, 222, 195, 219, 193, 217, 220, 197, 198]]).decode('utf-8'): max((74891 ^ 79439) + -4804, III1llIllI - l1lIll11l) if l1lIll11l > (44871 ^ 25096) + -52559 else (91761 ^ 87291) + -12938, bytes([(l1IlI11lI11 ^ 233) - 33 & 255 for l1IlI11lI11 in [113, 111, 111, 101, 100, 115, 105, 97, 107, 99, 102, 111, 108]]).decode('utf-8'): max((8702 ^ 81190) + -72920, I1lI111ll - llIIll1IIll1) if II1Illll1I11 or llIIll1IIll1 > (28469 ^ 40612) + -61841 or (l1lIll11l > (89920 ^ 76350) + -30078 and III1llIllI >= l1lIll11l) else (92689 ^ 50558) + -110447, bytes([(Il1l1IIlI ^ 164) - 38 & 255 for Il1l1IIlI in [42, 43, 61, 62, 49, 60, 59]]).decode('utf-8'): lIIIlll1l.get(bytes([(I111lIlIIIlI ^ 130) - 17 & 255 for I111lIlIIIlI in [251, 248, 6, 7, 2, 1, 8]]).decode('utf-8'), [])[-40:], bytes([(lI1IlIll1l ^ 161) - 9 & 255 for lI1IlIll1l in [221, 35, 214, 205, 201, 217, 213]]).decode('utf-8'): bool(I1l111IIl11111.get(bytes([(I11llll1l1 ^ 133) - 24 & 255 for I11llll1l1 in [14, 20, 3, 254, 242, 2, 6]]).decode('utf-8'), lIIIlll1l.get(bytes([(lIIIl11l1lI11 ^ 230) - 29 & 255 for lIIIl11l1lI11 in [111, 152, 118, 119, 154, 118, 112, 109, 102, 154, 106, 110]]).decode('utf-8'), False))), bytes([(l11lIllII1I1l ^ 80) - 11 & 255 for l11lIllII1I1l in [208, 43, 63, 60, 47, 32, 63, 58, 60, 47]]).decode('utf-8'): int(I1l111IIl11111.get(bytes([(lIIIllIIl11 ^ 155) - 9 & 255 for lIIIllIIl11 in [229, 226, 246, 241, 230, 245, 246, 243, 241, 230]]).decode('utf-8')) or lIIIlll1l.get(bytes([(I1l1lll1I1l11l ^ 123) - 41 & 255 for I1l1lll1I1l11l in [238, 241, 231, 230, 243, 231, 217, 236, 247, 243, 241, 230]]).decode('utf-8')) or (82594 ^ 25928) + -75754)}
        II1lllllII = str(l11I11Il1I1IIl.get(bytes([(l1I1IIIIl1III1 ^ 46) - 29 & 255 for l1I1IIIIl1III1 in [170, 161, 162, 188, 163, 82, 168, 175]]).decode('utf-8')) or lII1IIII1III1 or bytes([(II11ll1II1I ^ 220) - 28 & 255 for II11ll1II1I in [92, 93, 94, 161, 77, 84, 76]]).decode('utf-8'))
        lIl1I1l1ll1 = sum(((90691 ^ 98491) + -58103 for b in llI1lII1IllI1l if b.get(bytes([(lI1Il1ll11IIl1 ^ 107) - 25 & 255 for lI1Il1ll11IIl1 in [233, 236, 19, 235, 229, 233, 238, 22]]).decode('utf-8'))))
        II1llllIl1['group_id'] = II1lllllII
        II1llllIl1['clan_name'] = l1l1IIIl1I11l1['clan_name']
        II1llllIl1['clan_info'] = l1l1IIIl1I11l1
        II1llllIl1['group_glory'] = lIlllII11
        II1llllIl1['group_glory_gained'] = l1lll1I11
        II1llllIl1['guild_members_matched'] = lIl1I1l1ll1
        II1llllIl1['bots_live'] = llI1lII1IllI1l
        II1llllIl1['alive_bots'] = l1lI1I1II1llI
        II1llllIl1['active_matches'] = lIlIl1llII
        II1llllIl1['matches_played'] = l1lII1111I
        II1llllIl1['total_gained_exp'] = l11llllI1
        II1llllIl1['uptime_seconds'] = max((69201 ^ 17627) + -84617, int(llIIIlI11 - max(float(l11I11Il1I1IIl.get(bytes([(II11llIll1 ^ 57) - 3 & 255 for II11llIll1 in [95, 76, 81, 93, 78, 81, 94, 91, 93, 78]]).decode('utf-8')) or bot_state.start_time), bot_state.start_time)))
        II1I1III1.append(II1llllIl1)
    for lII1IIII1III1, ll11ll1l11Il1 in l11lI11IIIlI:
        try:
            asyncio.create_task(fetch_clan_info_live(lII1IIII1III1, region=ll11ll1l11Il1))
        except Exception:
            pass
    return aiohttp.web.json_response({bytes([(lII1lI1l1I ^ 87) - 20 & 255 for lII1lI1l1I in [212, 40]]).decode('utf-8'): True, bytes([(I1Il1111l ^ 170) - 3 & 255 for I1Il1111l in [221, 194, 206, 218, 220]]).decode('utf-8'): II1I1III1, bytes([(I1I1l1ll111l1I ^ 178) - 22 & 255 for I1I1l1ll111l1I in [49, 197, 60, 199, 203, 55, 54, 203, 57, 58, 58, 201, 54, 56, 199, 49, 197, 56, 203, 204, 201, 59]]).decode('utf-8'): br_engine.MAX_CONCURRENT_MATCHES})

async def api_team_delete(request):
    lIlIllI1I1lII1 = await request.json()
    ll1111lI1llIl = str(lIlIllI1I1lII1.get(bytes([(lI1I1I1I1I11 ^ 159) - 31 & 255 for lI1I1I1I1I11 in [25, 14, 17, 11, 16, 225, 23, 28]]).decode('utf-8')) or '').strip()
    II11Ill1Il1l = str(lIlIllI1I1lII1.get(bytes([(IllI1l1ll11l ^ 97) - 31 & 255 for IllI1l1ll11l in [227, 234, 225, 236, 31, 233, 226]]).decode('utf-8')) or '').strip()
    if not ll1111lI1llIl and (not II11Ill1Il1l):
        return aiohttp.web.json_response({bytes([(ll11lIlllllI1 ^ 57) - 26 & 255 for ll11lIlllllI1 in [176, 188]]).decode('utf-8'): False, bytes([(Il1I11l1llll1 ^ 140) - 23 & 255 for Il1I11l1llll1 in [240, 5, 5, 10, 5]]).decode('utf-8'): bytes([(Il11Ill1lI ^ 67) - 39 & 255 for Il11Ill1lI in [205, 218, 213, 223, 212, 197, 211, 200, 4, 213, 218, 4, 201, 208, 203, 214, 197, 211, 200, 4, 218, 207, 219, 223, 211, 218, 207, 200]]).decode('utf-8')})
    l1I1IIl1lI1II = []
    if os.path.exists(TEAMS_DIR):
        for II1Ill1I1III in os.listdir(TEAMS_DIR):
            if II1Ill1I1III.startswith(bytes([(IIlllIIlII ^ 198) - 19 & 255 for IIlllIIlII in [188, 67, 68, 78, 69, 180]]).decode('utf-8')) and II1Ill1I1III.endswith(bytes([(I1I1llIlIl1I1 ^ 203) - 24 & 255 for I1I1llIlIl1I1 in [141, 73, 64, 76, 77]]).decode('utf-8')):
                IlIIl11l1II11I = os.path.join(TEAMS_DIR, II1Ill1I1III)
                try:
                    with open(IlIIl11l1II11I, bytes([(ll1l1lIll ^ 147) - 24 & 255 for ll1l1lIll in [25]]).decode('utf-8'), encoding=bytes([(I111Ill1l1Il ^ 177) - 32 & 255 for I111Ill1l1Il in [36, 37, 55, 252, 233]]).decode('utf-8')) as lIl1lIIlllI1:
                        I1III1lIl11ll1 = json.load(lIl1lIIlllI1)
                    lIlIII1l11I = str(I1III1lIl11ll1.get(bytes([(l1Il1II11 ^ 50) - 14 & 255 for l1Il1II11 in [71, 178, 79, 177, 76, 95, 69, 64]]).decode('utf-8')) or I1III1lIl11ll1.get(bytes([(lII11lIl1 ^ 34) - 17 & 255 for lII11lIl1 in [86, 95, 80, 93, 82, 88, 87]]).decode('utf-8')) or '')
                    llII111Il = str(I1III1lIl11ll1.get(bytes([(l1ll1l11II1lI ^ 46) - 15 & 255 for l1ll1l11II1lI in [92, 85, 94, 83, 64, 86, 93]]).decode('utf-8')) or '')
                    if ll1111lI1llIl:
                        if lIlIII1l11I == ll1111lI1llIl or II1Ill1I1III == f'group_{ll1111lI1llIl}.json':
                            l1I1IIl1lI1II.append(IlIIl11l1II11I)
                    elif II11Ill1Il1l and llII111Il == II11Ill1Il1l:
                        l1I1IIl1lI1II.append(IlIIl11l1II11I)
                except Exception:
                    pass
    for I1l1Ill1I in l1I1IIl1lI1II:
        if os.path.exists(I1l1Ill1I):
            try:
                with open(I1l1Ill1I, bytes([(I1IllIlI1l1lIl ^ 80) - 6 & 255 for I1IllIlI1l1lIl in [40]]).decode('utf-8'), encoding=bytes([(IlI1IlIIl11 ^ 159) - 7 & 255 for IlI1IlIIl11 in [227, 228, 242, 171, 160]]).decode('utf-8')) as lIl1lIIlllI1:
                    I1III1lIl11ll1 = json.load(lIl1lIIlllI1)
                I1I11lI1IIl = str(I1III1lIl11ll1.get(bytes([(I1111IlIIl ^ 206) - 10 & 255 for I1111IlIIl in [191, 178, 183, 177, 180, 167, 189, 160]]).decode('utf-8')) or '')
                if I1I11lI1IIl:
                    _team_states.pop(I1I11lI1IIl, None)
                    try:
                        br_engine._team_states.pop(I1I11lI1IIl, None)
                    except Exception:
                        pass
                for I111IlIII in I1III1lIl11ll1.get(bytes([(lIII1l111lI1l1 ^ 182) - 12 & 255 for lIII1l111lI1l1 in [219, 217, 217, 205, 55, 204, 54, 201]]).decode('utf-8'), []):
                    llI1lI1I11I1 = str(I111IlIII.get(bytes([(l1I1111II1lI ^ 24) - 14 & 255 for l1I1111II1lI in [155, 111, 106]]).decode('utf-8'), ''))
                    lIIIllll1ll11 = str(I111IlIII.get(bytes([(Il1lI1Ill ^ 48) - 25 & 255 for Il1lI1Ill in [74, 76, 76, 184, 190, 183, 189, 72, 178, 77]]).decode('utf-8'), ''))
                    for II1Illll11I11 in {llI1lI1I11I1, lIIIllll1ll11, bot_state.auth_to_game_id.get(llI1lI1I11I1), bot_state.game_to_auth_id.get(lIIIllll1ll11)}:
                        if not II1Illll11I11:
                            continue
                        try:
                            br_engine.cancel_matches_for_uid(II1Illll11I11)
                        except Exception:
                            pass
                        if II1Illll11I11 in bot_state.account_workers:
                            try:
                                bot_state.account_workers[II1Illll11I11].cancel()
                            except Exception:
                                pass
                            bot_state.account_workers.pop(II1Illll11I11, None)
                        bot_state.accounts.pop(II1Illll11I11, None)
                os.remove(I1l1Ill1I)
                _invalidate_teams_memo()
            except Exception:
                pass
    return aiohttp.web.json_response({bytes([(I1l1IIll111lI1 ^ 159) - 41 & 255 for I1l1IIll111lI1 in [7, 11]]).decode('utf-8'): True, bytes([(Il1IlIlIlllll1 ^ 208) - 32 & 255 for Il1IlIlIlllll1 in [84, 85, 92, 85, 68, 85, 84]]).decode('utf-8'): len(l1I1IIl1lI1II)})

def _restart_team_accounts(t: dict) -> int:
    llI1lIIlIII = str(t.get(bytes([(llIIIl1lI ^ 124) - 39 & 255 for llIIIl1lI in [229, 240, 242, 236, 234, 233]]).decode('utf-8')) or bytes([(l1Il11II1l1l ^ 142) - 35 & 255 for l1Il11II1l1l in [235, 233]]).decode('utf-8')).upper()
    ll1II1l1lIII1 = str(t.get(bytes([(II1I111lII1lI ^ 32) - 8 & 255 for II1I111lII1lI in [75, 84, 73, 86, 71, 81, 76]]).decode('utf-8')) or '')
    I1IlIIIll1l = str(t.get(bytes([(lIIIllIIIlI11l ^ 209) - 15 & 255 for lIIIllIIIlI11l in [167, 80, 175, 85, 174, 191, 169, 162]]).decode('utf-8')) or ll1II1l1lIII1 or bytes([(lII11IIIl ^ 71) - 23 & 255 for lII11IIIl in [60, 59, 58, 63, 203, 196, 204]]).decode('utf-8'))
    try:
        br_engine.reset_team_search_state(I1IlIIIll1l)
    except Exception:
        pass
    IIIl1l1llllI1 = (90458 ^ 45615) + -119669
    for IIIIIIIII11ll1 in t.get(bytes([(l11IlIllI11II ^ 215) - 21 & 255 for l11IlIllI11II in [161, 175, 175, 83, 93, 84, 94, 95]]).decode('utf-8'), []):
        II1I1l1111Il = str(IIIIIIIII11ll1.get(bytes([(I1IIllIlllI1I ^ 204) - 8 & 255 for I1IIllIlllI1I in [177, 189, 160]]).decode('utf-8')) or '')
        llI11l1l1lIl = str(IIIIIIIII11ll1.get(bytes([(ll1II1II11IIII ^ 232) - 33 & 255 for ll1II1II11IIII in [106, 108, 108, 120, 126, 103, 125, 104, 98, 109]]).decode('utf-8')) or '')
        lIlI1l11l1 = str(IIIIIIIII11ll1.get(bytes([(II11ll1l1Il ^ 234) - 35 & 255 for II11ll1l1Il in [121, 110, 124, 124, 112, 120, 127, 109]]).decode('utf-8')) or '')
        I111IllI1lIII = bot_state._resolve_uid(II1I1l1111Il or llI11l1l1lIl)
        for l1II1IIIIll1 in {II1I1l1111Il, llI11l1l1lIl, I111IllI1lIII, bot_state.game_to_auth_id.get(I111IllI1lIII)}:
            if not l1II1IIIIll1:
                continue
            try:
                br_engine.cancel_matches_for_uid(l1II1IIIIll1)
            except Exception:
                pass
            if l1II1IIIIll1 in bot_state.account_workers:
                try:
                    bot_state.account_workers[l1II1IIIIll1].cancel()
                except Exception:
                    pass
                bot_state.account_workers.pop(l1II1IIIIll1, None)
        if II1I1l1111Il and lIlI1l11l1:
            l11lI1Ill1II = asyncio.create_task(br_engine.account_loop_guest(II1I1l1111Il, lIlI1l11l1, region_override=llI1lIIlIII, clan_override=ll1II1l1lIII1, group_id=I1IlIIIll1l))
            bot_state.account_workers[II1I1l1111Il] = l11lI1Ill1II
            bot_state.update_status(I111IllI1lIII, bytes([(lllIl1IlIl1 ^ 23) - 33 & 255 for lllIl1IlIl1 in [115, 103, 120, 120, 113, 115, 98, 125, 120, 127]]).decode('utf-8'), (90884 ^ 15148) + -88104)
            IIIl1l1llllI1 += (89879 ^ 53914) + -101772
    bot_state.log(f'[SQUAD] Restarted squad #{I1IlIIIll1l} ({IIIl1l1llllI1} bots)', bytes([(l1l1III1l ^ 51) - 25 & 255 for l1l1III1l in [177, 180, 76, 187]]).decode('utf-8'))
    return IIIl1l1llllI1

async def api_team_action(request):
    if 74 * 74 + 67 < 0:
        IIllll11IIlllI = b'*\xca\t6\r\xa1*\xa4\xban'
    try:
        l11l1Il1Il1 = await request.json()
        l1lIIll111 = str(l11l1Il1Il1.get(bytes([(ll111II1I1I1 ^ 22) - 10 & 255 for ll111II1I1I1 in [103, 106, 111, 105, 108, 127, 101, 120]]).decode('utf-8')) or '').strip()
        II11IllIl = str(l11l1Il1Il1.get(bytes([(I1I1lI1llllll1 ^ 79) - 27 & 255 for I1I1lI1llllll1 in [49, 200, 51, 198, 53, 203, 48]]).decode('utf-8')) or '').strip()
        l1l1l1l11 = str(l11l1Il1Il1.get(bytes([(I1lll1ll111l1I ^ 214) - 12 & 255 for I1lll1ll111l1I in [187, 185, 86, 163, 173, 172]]).decode('utf-8')) or '').strip().lower()
        if l1l1l1l11 not in (bytes([(l111II11IIl11l ^ 122) - 14 & 255 for l111II11IIl11l in [4, 21, 249, 251, 9]]).decode('utf-8'), bytes([(lII111111 ^ 20) - 35 & 255 for lII111111 in [129, 156, 130, 140, 132, 156]]).decode('utf-8'), bytes([(I1IlIlIl1Il ^ 123) - 4 & 255 for I1IlIlIl1Il in [3, 8, 16, 16, 11, 18, 24, 15, 30, 2, 12, 18]]).decode('utf-8'), bytes([(lII1l1lIII ^ 179) - 10 & 255 for lII1l1lIII in [207, 220, 206, 205, 216, 207, 205]]).decode('utf-8')):
            return aiohttp.web.json_response({bytes([(IIl11lll1 ^ 214) - 19 & 255 for IIl11lll1 in [84, 168]]).decode('utf-8'): False, bytes([(II1III1lll1lI ^ 124) - 15 & 255 for II1III1lll1lI in [8, 253, 253, 2, 253]]).decode('utf-8'): bytes([(l11llI1IlIIll ^ 123) - 21 & 255 for l11llI1IlIIll in [37, 248, 240, 13, 250, 5, 2, 78, 13, 3, 242, 5, 255, 248]]).decode('utf-8')})
        I11l11IllI1 = []
        for lI1I11I11l in load_all_team_files():
            IIlll1l11 = str(lI1I11I11l.get(bytes([(IllIl1lll111 ^ 57) - 24 & 255 for IllIl1lll111 in [70, 179, 190, 180, 177, 78, 184, 69]]).decode('utf-8')) or lI1I11I11l.get(bytes([(lIIIIl11lIIIl ^ 188) - 23 & 255 for lIIIIl11lIIIl in [198, 63, 196, 57, 202, 60, 199]]).decode('utf-8')) or '')
            lIIIl1IllI1II1 = str(lI1I11I11l.get(bytes([(lIl1lI1I1II ^ 21) - 27 & 255 for lIl1lI1I1II in [107, 146, 105, 156, 111, 145, 106]]).decode('utf-8')) or '')
            if l1lIIll111 and IIlll1l11 == l1lIIll111:
                I11l11IllI1.append(lI1I11I11l)
            elif not l1lIIll111 and II11IllIl and (lIIIl1IllI1II1 == II11IllIl):
                I11l11IllI1.append(lI1I11I11l)
        if not I11l11IllI1:
            return aiohttp.web.json_response({bytes([(II11lIlI11lIl ^ 107) - 21 & 255 for II11lIlI11lIl in [239, 235]]).decode('utf-8'): False, bytes([(IllIIIIlII ^ 209) - 35 & 255 for IllIIIIlII in [89, 68, 68, 67, 68]]).decode('utf-8'): bytes([(llll1lI111 ^ 239) - 16 & 255 for llll1lI111 in [140, 110, 106, 158, 155, 223, 145, 144, 107, 223, 153, 144, 106, 145, 155]]).decode('utf-8')})
        I111llIlIIllI = (1243 ^ 30320) + -29355
        for lI1I11I11l in I11l11IllI1:
            llIlIIl1I11 = lI1I11I11l.get(bytes([(ll1lII11111 ^ 170) - 20 & 255 for ll1lII11111 in [223, 221, 221, 41, 35, 40, 34, 45]]).decode('utf-8'), [])
            if l1l1l1l11 in (bytes([(Il1IIII1l1IIIl ^ 76) - 30 & 255 for Il1IIII1l1IIIl in [194, 51, 223, 221, 207]]).decode('utf-8'), bytes([(lIII1lIlII1II ^ 27) - 15 & 255 for lIII1lIlII1II in [154, 111, 153, 159, 103, 111]]).decode('utf-8'), bytes([(Il1IllIIIllI ^ 55) - 32 & 255 for Il1IllIIIllI in [163, 184, 176, 176, 187, 178, 72, 167, 182, 162, 164, 178]]).decode('utf-8')):
                if l1l1l1l11 == bytes([(l11I11I11 ^ 208) - 14 & 255 for l11I11I11 in [82, 173, 165, 165, 170, 163, 189, 174, 191, 83, 81, 163]]).decode('utf-8'):
                    I111IIIIll1llI = all((bot_state.is_paused(str(a.get(bytes([(lIlI1II11 ^ 19) - 15 & 255 for lIlI1II11 in [151, 107, 96]]).decode('utf-8')) or a.get(bytes([(IlI111l1lII1 ^ 129) - 3 & 255 for IlI111l1lII1 in [229, 231, 231, 243, 249, 240, 246, 227, 237, 230]]).decode('utf-8')) or '')) for a in llIlIIl1I11)) if llIlIIl1I11 else False
                    Illlll11lIl11 = not I111IIIIll1llI
                else:
                    Illlll11lIl11 = l1l1l1l11 == bytes([(lIlIlIllII1IlI ^ 167) - 5 & 255 for lIlIlIllII1IlI in [210, 193, 221, 223, 205]]).decode('utf-8')
                for a in llIlIIl1I11:
                    II11lllI1ll = str(a.get(bytes([(I1llII1Il111 ^ 180) - 7 & 255 for I1llII1Il111 in [200, 196, 223]]).decode('utf-8')) or a.get(bytes([(IlI11Illlll1 ^ 134) - 37 & 255 for IlI11Illlll1 in [0, 14, 14, 18, 28, 21, 31, 2, 8, 15]]).decode('utf-8')) or '')
                    if II11lllI1ll:
                        bot_state.toggle_pause(II11lllI1ll, Illlll11lIl11)
                        I111llIlIIllI += (49143 ^ 56905) + -25021
                if not Illlll11lIl11:
                    try:
                        IIlll1l11 = str(lI1I11I11l.get(bytes([(II1l1111111II ^ 106) - 31 & 255 for II1l1111111II in [236, 251, 228, 254, 229, 20, 226, 233]]).decode('utf-8')) or lI1I11I11l.get(bytes([(llI1lIll1IlI1 ^ 54) - 5 & 255 for llI1lIll1IlI1 in [94, 71, 80, 69, 82, 88, 95]]).decode('utf-8')) or bytes([(lI1IIllIlI11 ^ 162) - 24 & 255 for lI1IIllIlI11 in [222, 223, 220, 219, 47, 38, 46]]).decode('utf-8'))
                        br_engine.reset_team_search_state(IIlll1l11)
                    except Exception:
                        pass
            elif l1l1l1l11 == bytes([(lI1IlI1llI1 ^ 23) - 23 & 255 for lI1IlI1llI1 in [158, 107, 157, 156, 111, 158, 156]]).decode('utf-8'):
                I111llIlIIllI += _restart_team_accounts(lI1I11I11l)
        return aiohttp.web.json_response({bytes([(Ill1llI1llll ^ 156) - 20 & 255 for Ill1llI1llll in [31, 227]]).decode('utf-8'): True, bytes([(lllIIlll1lll ^ 201) - 28 & 255 for lllIIlll1lll in [180, 75, 75, 72, 182, 89, 72, 73]]).decode('utf-8'): I111llIlIIllI})
    except Exception as e:
        return aiohttp.web.json_response({bytes([(l1lIlllIII ^ 140) - 17 & 255 for l1lIlllIII in [12, 240]]).decode('utf-8'): False, bytes([(IlI1lI1Il1III1 ^ 72) - 39 & 255 for IlI1lI1Il1III1 in [196, 209, 209, 222, 209]]).decode('utf-8'): str(e)})

async def api_change_password(request):
    Illlll111 = _current_user(request)
    if not Illlll111:
        return aiohttp.web.json_response({bytes([(l1IIlI1l1l1 ^ 201) - 36 & 255 for l1IIlI1l1l1 in [90, 70]]).decode('utf-8'): False, bytes([(ll1l11II1 ^ 204) - 26 & 255 for ll1l11II1 in [179, 64, 64, 69, 64]]).decode('utf-8'): bytes([(l1l1IIlll ^ 133) - 23 & 255 for l1l1IIlll in [224, 3, 14, 178, 6, 3, 251, 251, 249, 254, 178, 5, 0]]).decode('utf-8')})
    IIIIIII1l111l1 = await request.json()
    IIII1lI111 = str(IIIIIII1l111l1.get(bytes([(l11l1l1lI111 ^ 122) - 3 & 255 for l11l1l1lI111 in [8, 21, 29, 24, 9, 30, 12, 12, 0, 8, 15, 29]]).decode('utf-8'), '')).strip()
    I1llIl11lI = str(IIIIIII1l111l1.get(bytes([(Il11IlllI1l11 ^ 70) - 36 & 255 for Il11IlllI1l11 in [212, 207, 221, 197, 210, 195, 209, 209, 221, 213, 208, 206]]).decode('utf-8'), '')).strip()
    if not IIII1lI111 or not I1llIl11lI:
        return aiohttp.web.json_response({bytes([(I1IlI111IIIl1 ^ 118) - 27 & 255 for I1IlI111IIIl1 in [252, 240]]).decode('utf-8'): False, bytes([(IllII1lII ^ 127) - 19 & 255 for IllII1lII in [7, 250, 250, 253, 250]]).decode('utf-8'): bytes([(III111lll1Il1I ^ 37) - 18 & 255 for III111lll1Il1I in [71, 86, 160, 160, 172, 164, 161, 83, 23, 161, 82, 166, 162, 94, 161, 82, 83]]).decode('utf-8')})
    if len(I1llIl11lI) < (45318 ^ 51771) + -31545:
        return aiohttp.web.json_response({bytes([(l1II1Il11lI1l ^ 154) - 20 & 255 for l1II1Il11lI1l in [25, 229]]).decode('utf-8'): False, bytes([(I1l1Il11lI ^ 147) - 37 & 255 for I1l1Il11lI in [25, 4, 4, 7, 4]]).decode('utf-8'): bytes([(lI11llll1ll ^ 70) - 10 & 255 for lI11llll1ll in [30, 41, 199, 108, 60, 45, 59, 59, 199, 63, 58, 40, 108, 56, 63, 63, 108, 59, 52, 63, 58, 56, 108, 116, 49, 53, 62, 108, 120, 117]]).decode('utf-8')})
    I1I1l1l1lIl = load_users()
    IIl1IIll11ll = I1I1l1l1lIl.get(Illlll111['username'])
    if not IIl1IIll11ll or IIl1IIll11ll.get(bytes([(l1IIIlI11l ^ 132) - 8 & 255 for l1IIIlI11l in [252, 237, 255, 255, 251, 243, 254, 232]]).decode('utf-8')) != _hash_password(IIII1lI111):
        return aiohttp.web.json_response({bytes([(l1I11lIlIllllI ^ 106) - 21 & 255 for l1I11lIlIllllI in [238, 234]]).decode('utf-8'): False, bytes([(IIIllIIIIl ^ 193) - 4 & 255 for IIIllIIIIl in [168, 183, 183, 178, 183]]).decode('utf-8'): bytes([(IlI1Il11l ^ 150) - 21 & 255 for IlI1Il11l in [200, 21, 238, 18, 17, 17, 236, 238, 31, 163, 238, 28, 17, 17, 236, 21, 31, 163, 19, 224, 30, 30, 26, 18, 17, 239]]).decode('utf-8')})
    IIl1IIll11ll['password'] = _hash_password(I1llIl11lI)
    I1I1l1l1lIl[Illlll111['username']] = IIl1IIll11ll
    save_users(I1I1l1l1lIl)
    return aiohttp.web.json_response({bytes([(Ill1111II1 ^ 97) - 10 & 255 for Ill1111II1 in [24, 20]]).decode('utf-8'): True})

async def api_squad_info(request):
    if 60 * 60 + 78 < 0:
        lllI1I1ll = b'\x06\x93\xa19\x03\x86\x99b'
    IIllI111II1I = _current_user(request)
    if not IIllI111II1I:
        return aiohttp.web.json_response({bytes([(l1Il1lll1l ^ 201) - 24 & 255 for l1Il1lll1l in [78, 74]]).decode('utf-8'): False, bytes([(lII11Il1lI1 ^ 154) - 15 & 255 for lII11Il1lI1 in [238, 27, 27, 228, 27]]).decode('utf-8'): bytes([(l11111lI11Il1I ^ 226) - 28 & 255 for l11111lI11Il1I in [136, 105, 114, 222, 106, 105, 97, 97, 99, 98, 222, 103, 104]]).decode('utf-8')})
    I11lllIl1lI = str(request.rel_url.query.get(bytes([(l1Illl1IIIII ^ 134) - 37 & 255 for l1Illl1IIIII in [14, 23, 0, 21, 2, 8, 15]]).decode('utf-8'), '')).strip()
    II1Ill11l = str(request.rel_url.query.get(bytes([(llIIIllI1IIl ^ 111) - 13 & 255 for llIIIllI1IIl in [27, 16, 19, 237, 18, 3, 25, 30]]).decode('utf-8'), '')).strip()
    if not I11lllIl1lI and (not II1Ill11l):
        return aiohttp.web.json_response({bytes([(Il1llll11I11l ^ 166) - 19 & 255 for Il1llll11I11l in [36, 216]]).decode('utf-8'): False, bytes([(Ill11l1ll ^ 190) - 37 & 255 for Ill11l1ll in [52, 41, 41, 42, 41]]).decode('utf-8'): bytes([(Il11l11IIIIll1 ^ 211) - 14 & 255 for Il11l11IIIIll1 in [162, 169, 188, 175, 190, 164, 161, 253, 174, 83, 253, 166, 83, 174, 80, 173, 190, 164, 161, 253, 164, 82, 253, 83, 160, 172, 80, 164, 83, 160, 161]]).decode('utf-8')})
    llIIl111Il = []
    I1Il1IIIl1II = _load_token_cache()
    for l1I1Il1Il in load_all_team_files():
        IllI1Ill11 = str(l1I1Il1Il.get(bytes([(IlIlllI11IIIl ^ 181) - 23 & 255 for IlIlllI11IIIl in [203, 60, 51, 57, 50, 195, 53, 206]]).decode('utf-8')) or l1I1Il1Il.get(bytes([(I1I1I1lI11I ^ 222) - 19 & 255 for I1I1I1lI11I in [168, 161, 170, 95, 172, 162, 169]]).decode('utf-8')) or '')
        Il1Il1lI11IlI1 = str(l1I1Il1Il.get(bytes([(IllI1IIl1 ^ 71) - 20 & 255 for IllI1IIl1 in [48, 199, 50, 197, 52, 58, 63]]).decode('utf-8')) or '')
        if II1Ill11l:
            if IllI1Ill11 != II1Ill11l:
                continue
        elif I11lllIl1lI and Il1Il1lI11IlI1 != I11lllIl1lI:
            continue
        for ll1I1II1lIIlll in l1I1Il1Il.get(bytes([(lI111l1II ^ 72) - 7 & 255 for lI111l1II in [32, 34, 34, 62, 52, 61, 51, 50]]).decode('utf-8'), []):
            l11ll11l1IIl = str(ll1I1II1lIIlll.get(bytes([(IIIIII1lIl ^ 188) - 36 & 255 for IIIIII1lIl in [37, 49, 52]]).decode('utf-8'), '')).strip()
            IllII1I1I11l = str(ll1I1II1lIIlll.get(bytes([(Il1lII1ll ^ 67) - 25 & 255 for Il1lII1ll in [57, 63, 63, 203, 205, 196, 206, 59, 193, 62]]).decode('utf-8'), '')).strip()
            ll1II11I1lI = bot_state.get_account(l11ll11l1IIl) or bot_state.get_account(IllII1I1I11l)
            lIl11Il1l1I = ll1II11I1lI.get(bytes([(IlllI11lI1l1 ^ 64) - 34 & 255 for IlllI11lI1l1 in [214, 209, 205, 199, 208]]).decode('utf-8')) or (I1Il1IIIl1II.get(l11ll11l1IIl) or {}).get(bytes([(l1I1l111lII111 ^ 232) - 21 & 255 for l1I1l111lII111 in [97, 108, 104, 146, 107]]).decode('utf-8')) or ll1I1II1lIIlll.get(bytes([(I1III11111II11 ^ 70) - 31 & 255 for I1III11111II11 in [207, 208, 213, 56, 213, 200, 204, 194, 203]]).decode('utf-8')) or ll1I1II1lIIlll.get(bytes([(IIIl1IIl1l1IIl ^ 219) - 10 & 255 for IIIl1IIl1l1IIl in [165, 162, 174, 180, 163]]).decode('utf-8')) or ''
            IIlIIIIlI = ll1II11I1lI.get(bytes([(Il1II1l1II ^ 68) - 27 & 255 for Il1II1l1II in [205, 192, 58, 194, 205, 56, 204, 196]]).decode('utf-8')) or ll1I1II1lIIlll.get(bytes([(I1lI11l1IIlII ^ 212) - 8 & 255 for I1lI11l1IIlII in [162, 165, 191, 167, 162, 189, 161, 185]]).decode('utf-8')) or f'JXE_{l11ll11l1IIl[-4:]}'
            llIIl111Il.append({bytes([(l1ll1I1IlIl ^ 88) - 4 & 255 for l1ll1I1IlIl in [42, 53, 63, 55, 42, 61, 41, 49]]).decode('utf-8'): IIlIIIIlI, bytes([(lIIlll1II ^ 75) - 29 & 255 for lIIlll1II in [53, 203, 203, 199, 217, 192, 218, 55, 205, 202]]).decode('utf-8'): IllII1I1I11l or l11ll11l1IIl, bytes([(lI1l11lll ^ 238) - 38 & 255 for lI1l11lll in [105, 117, 116, 96, 107, 117, 97, 100]]).decode('utf-8'): l11ll11l1IIl, bytes([(II1ll111IIIl ^ 235) - 22 & 255 for II1ll111IIIl in [109, 156, 98, 98, 102, 110, 99, 145]]).decode('utf-8'): str(ll1I1II1lIIlll.get(bytes([(llIlIlI1111I ^ 94) - 17 & 255 for llIlIlI1111I in [223, 44, 218, 218, 214, 222, 221, 43]]).decode('utf-8'), '')), bytes([(l111lIlIl11I1 ^ 220) - 23 & 255 for l111lIlIl11I1 in [87, 90, 94, 160, 89]]).decode('utf-8'): lIl11Il1l1I, bytes([(l1111lI1lI1 ^ 168) - 34 & 255 for l1111lI1lI1 in [38, 47, 48, 47, 38]]).decode('utf-8'): int(ll1II11I1lI.get(bytes([(Ill1II1II111I ^ 122) - 19 & 255 for Ill1II1II111I in [5, 2, 243, 2, 5]]).decode('utf-8')) or ll1I1II1lIIlll.get(bytes([(IIIlIIIll111ll ^ 72) - 36 & 255 for IIIlIIIll111ll in [216, 193, 210, 193, 216]]).decode('utf-8')) or (84562 ^ 17051) + -67783), bytes([(I1II1I111IIl11 ^ 179) - 30 & 255 for I1II1I111IIl11 in [35, 48, 54, 52, 62, 63]]).decode('utf-8'): str(ll1II11I1lI.get(bytes([(lIllIl11IIIl ^ 107) - 25 & 255 for lIllIl11IIIl in [224, 21, 235, 233, 227, 236]]).decode('utf-8')) or l1I1Il1Il.get(bytes([(lII1ll1I1llII1 ^ 185) - 18 & 255 for lII1ll1I1llII1 in [61, 206, 192, 194, 56, 57]]).decode('utf-8')) or bytes([(I11III1II1II1 ^ 220) - 32 & 255 for I11III1II1II1 in [190, 184]]).decode('utf-8'))})
    return aiohttp.web.json_response({bytes([(IIll1ll1I ^ 68) - 7 & 255 for IIll1ll1I in [50, 54]]).decode('utf-8'): True, bytes([(Il1l11ll11ll ^ 27) - 33 & 255 for Il1l11ll11ll in [159, 150, 153, 148, 155, 145, 158]]).decode('utf-8'): I11lllIl1lI, bytes([(lI11l1IIl1 ^ 34) - 20 & 255 for lI11l1IIl1 in [89, 164, 161, 171, 166, 81, 95, 90]]).decode('utf-8'): II1Ill11l, bytes([(lI1I11I1l1IlI ^ 184) - 37 & 255 for lI1I11I1l1IlI in [63, 44, 33, 32]]).decode('utf-8'): llIIl111Il})

async def api_history(request):
    if 81 * 81 + 60 < 0:
        IIllII1llII11 = b'\xa2\x7f\xa3`\ny\xa3o\x1d3'
    s = _current_user(request)
    if not s:
        return aiohttp.web.json_response({bytes([(Il1lIlI111 ^ 101) - 20 & 255 for Il1lIlI111 in [230, 26]]).decode('utf-8'): False, bytes([(IIIl1IlIl1 ^ 122) - 33 & 255 for IIIl1IlIl1 in [252, 233, 233, 234, 233]]).decode('utf-8'): bytes([(IlI1l1lI1ll1 ^ 183) - 32 & 255 for IlI1l1lI1ll1 in [217, 56, 35, 247, 59, 56, 48, 48, 50, 51, 247, 62, 57]]).decode('utf-8')})
    users = load_users()
    u = users.get(s['username'], {})
    guilds = list(u.get(bytes([(ll1l1IIlllIl ^ 212) - 11 & 255 for ll1l1IIlllIl in [166, 84, 160, 163, 187, 170]]).decode('utf-8'), []))
    guilds.sort(key=lambda g: g.get(bytes([(I1IlIIll1II ^ 214) - 4 & 255 for I1IlIIll1II in [179, 174]]).decode('utf-8'), (91588 ^ 19292) + -77464), reverse=True)
    all_teams = load_all_team_files()
    for g in guilds:
        gid = str(g.get(bytes([(llllI1l111Il ^ 214) - 23 & 255 for llllI1l111Il in [172, 85, 174, 83, 160, 86, 173]]).decode('utf-8')) or g.get(bytes([(l1IIIIlIIlIII ^ 77) - 15 & 255 for l1IIIIlIIlIII in [59, 201, 53, 54, 62, 35, 53, 62]]).decode('utf-8'), ''))
        g['current_bots'] = sum((len(t['accounts']) for t in all_teams if str(t['clan_id']) == gid))
    return aiohttp.web.json_response({bytes([(IIlII11IIII1Il ^ 179) - 14 & 255 for IIlII11IIII1Il in [206, 202]]).decode('utf-8'): True, bytes([(lllIl1l1Illlll ^ 155) - 9 & 255 for lllIl1l1Illlll in [234, 233, 231, 230, 227, 224, 25]]).decode('utf-8'): guilds})

async def api_notices(request):
    if 49 * 49 + 51 < 0:
        I1I111111 = b'(\x8e\x85\xfd\xb7\x91p$\xbe\xf9\xfe\xf6 2\xc0['
    return aiohttp.web.json_response({bytes([(lll1I1l1l111 ^ 128) - 39 & 255 for lll1I1l1l111 in [22, 18]]).decode('utf-8'): True, bytes([(lI11llll1I1III ^ 68) - 37 & 255 for lI11llll1I1III in [215, 208, 221, 202, 204, 206, 220]]).decode('utf-8'): [n for n in load_notices() if n.get(bytes([(l1IIlll11l ^ 19) - 25 & 255 for l1IIlll11l in [105, 111, 158, 145, 156, 109]]).decode('utf-8'), True)]})
_clan_info_cache: Dict[str, dict] = {}
_CLAN_CACHE_TTL = 8.0
_clan_match_refresh_ts: Dict[str, float] = {}
_CLAN_MATCH_REFRESH_COOLDOWN = 12.0
_clan_history_memo: Optional[dict] = None
_clan_history_memo_time: float = 0.0
_CLAN_HISTORY_MEMO_TTL = 5.0

async def _fast_refresh_clan_for_uid(uid: str):
    try:
        lI1l1IlllllIIl = bot_state.get_account(uid)
        llII111lIIIl = str(lI1l1IlllllIIl.get(bytes([(Illll1ll1ll ^ 47) - 7 & 255 for Illll1ll1ll in [69, 92, 71, 90, 73, 95, 68]]).decode('utf-8')) or '')
        II1llIIII1I = str(lI1l1IlllllIIl.get(bytes([(IIl11Ill1I ^ 146) - 5 & 255 for IIl11Ill1I in [229, 248, 254, 252, 230, 225]]).decode('utf-8')) or bytes([(Il1I1lIl1l1 ^ 152) - 30 & 255 for Il1I1lIl1l1 in [248, 250]]).decode('utf-8')).upper()
        if llII111lIIIl and llII111lIIIl.isdigit():
            I1IlIIlllIl = time.time()
            if I1IlIIlllIl - _clan_match_refresh_ts.get(llII111lIIIl, 0.0) < _CLAN_MATCH_REFRESH_COOLDOWN:
                return
            _clan_match_refresh_ts[llII111lIIIl] = I1IlIIlllIl
            await fetch_clan_info_live(llII111lIIIl, region=II1llIIII1I, force=True)
    except Exception:
        pass
bot_state.on_match_complete_cb = _fast_refresh_clan_for_uid

def _load_clan_history() -> dict:
    if 59 * 59 + 76 < 0:
        IIlIlI11Ill1l = b'mH\x99 Ghx\xf9\xd8|\xba'
    global _clan_history_memo, _clan_history_memo_time
    lI11Il1l1I = time.time()
    if _clan_history_memo is not None and lI11Il1l1I - _clan_history_memo_time < _CLAN_HISTORY_MEMO_TTL:
        return _clan_history_memo
    if os.path.exists(CLAN_HISTORY_FILE):
        try:
            with open(CLAN_HISTORY_FILE, bytes([(I1111l1III1II1 ^ 216) - 9 & 255 for I1111l1III1II1 in [163]]).decode('utf-8'), encoding=bytes([(I1lIIIlI111l ^ 105) - 17 & 255 for I1lIIIlI111l in [239, 236, 30, 87, 32]]).decode('utf-8')) as IIIlIII1Illll:
                I1IIlIlI11II = json.load(IIIlIII1Illll)
                if isinstance(I1IIlIlI11II, dict):
                    _clan_history_memo = I1IIlIlI11II
                    _clan_history_memo_time = lI11Il1l1I
                    return I1IIlIlI11II
        except Exception:
            pass
    return {}

def _save_clan_history(data: dict) -> None:
    if 37 * 37 + 31 < 0:
        I1II1I1I11 = b'\xa2\xc4\x19\x80\x01\xaa\xcddM\x8e\xc9'
    global _clan_history_memo, _clan_history_memo_time
    _clan_history_memo = data
    _clan_history_memo_time = time.time()
    try:
        l1IllIll1I1ll = CLAN_HISTORY_FILE + bytes([(IlI11l1Illl ^ 159) - 8 & 255 for IlI11l1Illl in [169, 227, 234, 231]]).decode('utf-8')
        with open(l1IllIll1I1ll, bytes([(IlIII11lI1Ill ^ 187) - 12 & 255 for IlIII11lI1Ill in [56]]).decode('utf-8'), encoding=bytes([(lll1l1lIl111l ^ 189) - 29 & 255 for lll1l1lIl111l in [47, 44, 62, 247, 232]]).decode('utf-8')) as l111lI1II111ll:
            json.dump(data, l111lI1II111ll, separators=(bytes([(IlIlIIlIIlIll ^ 147) - 14 & 255 for IlIlIIlIIlIll in [169]]).decode('utf-8'), bytes([(IIIll1IIl1II ^ 22) - 34 & 255 for IIIll1IIl1II in [74]]).decode('utf-8')))
        os.replace(l1IllIll1I1ll, CLAN_HISTORY_FILE)
    except Exception:
        pass

def _jwt_is_fresh(tok: str, server_time: Any=None, cached_at: Any=None) -> Tuple[bool, str]:
    if 60 * 60 + 20 < 0:
        lIlIlI1Illl11I = b'`\x08\x95+\x11\xe57\xcc_\xf0i'
    try:
        II1lI11l1l1II = str(tok).split(bytes([(I1llllI1I ^ 86) - 17 & 255 for I1llllI1I in [105]]).decode('utf-8'))
        if len(II1lI11l1l1II) < (97453 ^ 78474) + -20005:
            return (False, '')
        lll1llI1111I1I = II1lI11l1l1II[1] + bytes([(l11l1I1I1lll11 ^ 192) - 39 & 255 for l11l1I1I1lll11 in [164]]).decode('utf-8') * (((58394 ^ 14070) + -53992 - len(II1lI11l1l1II[1]) % ((53531 ^ 39131) + -18876)) % ((2517 ^ 43116) + -41397))
        l1l1ll11II1I = json.loads(base64.urlsafe_b64decode(lll1llI1111I1I))
        l111Ill11l1 = float(l1l1ll11II1I.get(bytes([(lI11Il111l1I1I ^ 54) - 24 & 255 for lI11Il111l1I1I in [75, 166, 190]]).decode('utf-8')) or (17960 ^ 87655) + -69711)
        l111II1l111111 = str(l1l1ll11II1I.get(bytes([(IIIIll1II11I ^ 58) - 21 & 255 for IIIIll1II11I in [187, 190, 66, 186, 78, 189, 64, 70, 68, 190, 185]]).decode('utf-8')) or l1l1ll11II1I.get(bytes([(I1I1lIII1lll ^ 155) - 20 & 255 for I1I1lIII1lll in [25, 24, 19, 230, 232, 29, 226, 224, 230, 24, 25]]).decode('utf-8')) or '').upper()
        try:
            lllIlI11lll1 = float(server_time or (73062 ^ 31568) + -91702)
            lIl1lII11 = float(cached_at or (3011 ^ 34060) + -36559)
            if l111Ill11l1 and lllIlI11lll1 > (81683 ^ 3145) + -78682 and (lIl1lII11 > (72035 ^ 3426) + -70657):
                IIl1IlI11 = lllIlI11lll1 + max(0.0, time.time() - lIl1lII11)
                if l111Ill11l1 < IIl1IlI11 + ((7610 ^ 93052) + -95927):
                    return (False, l111II1l111111)
        except Exception:
            pass
        return (True, l111II1l111111)
    except Exception:
        return (True, '')

def _pick_clan_auth_candidates(region: str='BD') -> List[Tuple[str, str, int]]:
    if 57 * 57 + 61 < 0:
        lI1Ill111II1 = b'ySM\x91\xbe\xa56\xf0\x19s'
    lII1lIIIlI1111 = str(region or bytes([(lllllI1I1III1I ^ 113) - 17 & 255 for lllllI1I1III1I in [34, 36]]).decode('utf-8')).upper()
    II1I1lII11l = _default_client_url(lII1lIIIlI1111)
    III1IlIIIIIII = []
    for lIlIII1111, lII1l111I1IlI in enumerate((list(bot_state.account_credentials.values()), list(bot_state.accounts.values()), list(_load_token_cache().values()))):
        for lI11l1Il1I in lII1l111I1IlI:
            if isinstance(lI11l1Il1I, dict):
                Il1lllIll1l1Il = lI11l1Il1I.get(bytes([(l1l1IlI1I1 ^ 169) - 6 & 255 for l1l1IlI1I1 in [211, 220, 216, 194, 221]]).decode('utf-8')) or lI11l1Il1I.get(bytes([(Il11I1II1III11 ^ 89) - 20 & 255 for Il11I1II1III11 in [39, 210, 209, 42, 209, 218, 38, 32, 219]]).decode('utf-8'))
                if Il1lllIll1l1Il:
                    III1IlIIIIIII.append((lIlIII1111, str(Il1lllIll1l1Il), str(lI11l1Il1I.get(bytes([(I1IlIIl11l ^ 217) - 30 & 255 for I1IlIIl11l in [73, 90, 92, 94, 84, 85]]).decode('utf-8')) or '').upper(), str(lI11l1Il1I.get(bytes([(IIllI1IllIl ^ 94) - 36 & 255 for IIllI1IllIl in [201, 215, 200, 196, 215, 200, 221, 199, 200, 206]]).decode('utf-8')) or ''), lI11l1Il1I.get(bytes([(lIlllIII1 ^ 185) - 11 & 255 for lIlllIII1 in [199, 201, 196, 56, 201, 196, 211, 198, 205, 193, 201]]).decode('utf-8')), lI11l1Il1I.get(bytes([(I1lII1lI11III ^ 84) - 9 & 255 for I1lII1lI11III in [56, 62, 56, 37, 58, 57, 60, 62, 41]]).decode('utf-8')) or lI11l1Il1I.get(bytes([(I1I1llI11ll1 ^ 33) - 28 & 255 for I1I1llI11ll1 in [176, 173, 161, 92, 177, 160, 161, 90, 92, 177]]).decode('utf-8'))))
    for Il1II1I11l1Il in load_all_team_files():
        l1Il1III1lllI = str(Il1II1I11l1Il.get(bytes([(lIIlII11I1II11 ^ 54) - 22 & 255 for lIIlII11I1II11 in [190, 77, 75, 73, 179, 178]]).decode('utf-8')) or '').upper()
        Ill1lllI1ll1I = Il1II1I11l1Il.get(bytes([(IIII11Il1I ^ 156) - 9 & 255 for IIII11Il1I in [240, 231, 242, 246, 225, 242, 241, 244, 246, 225]]).decode('utf-8'))
        for llll1l1IlIlI in Il1II1I11l1Il.get(bytes([(ll11111IIIlI ^ 197) - 23 & 255 for ll11111IIIlI in [189, 191, 191, 67, 73, 64, 78, 79]]).decode('utf-8'), []):
            Il1lllIll1l1Il = llll1l1IlIlI.get(bytes([(llllIl1Ill1ll1 ^ 146) - 20 & 255 for llllIl1Ill1ll1 in [236, 25, 26, 225, 26, 17, 237, 235, 16]]).decode('utf-8')) or llll1l1IlIlI.get(bytes([(l1II1IlI1lI ^ 25) - 6 & 255 for l1II1IlI1lI in [99, 108, 104, 114, 109]]).decode('utf-8'))
            if Il1lllIll1l1Il:
                III1IlIIIIIII.append(((67413 ^ 31611) + -97323, str(Il1lllIll1l1Il), l1Il1III1lllI, str(llll1l1IlIlI.get(bytes([(I1IIlI1IIl ^ 152) - 18 & 255 for I1IIlI1IIl in [29, 239, 28, 16, 239, 28, 233, 31, 28, 230]]).decode('utf-8')) or ''), llll1l1IlIlI.get(bytes([(I11I1II1Il1II ^ 158) - 37 & 255 for I11I1II1Il1II in [6, 20, 9, 5, 20, 9, 26, 7, 16, 12, 20]]).decode('utf-8')), Ill1lllI1ll1I))
    Il11l111lI1ll = []
    II111l1lI1l = []
    Il1I1II11 = set()
    for lIlIII1111, Il1lllIll1l1Il, IlIlllI1I1II1, I11lII11llIlll, I1lI1IIIIl, l1IlI1lIlI in III1IlIIIIIII:
        lI1I1IIl1, lIII1Il1IlI1lI = _jwt_is_fresh(Il1lllIll1l1Il, server_time=I1lI1IIIIl, cached_at=l1IlI1lIlI)
        I11l111111I11 = lIII1Il1IlI1lI or IlIlllI1I1II1 or lII1lIIIlI1111
        l1Ill11lI = _normalize_server_url(I11lII11llIlll or _default_client_url(I11l111111I11), I11l111111I11)
        l1lIII1l1Il11l = (Il1lllIll1l1Il, l1Ill11lI)
        if l1lIII1l1Il11l in Il1I1II11:
            continue
        Il1I1II11.add(l1lIII1l1Il11l)
        I11lIl1l111lI = (Il1lllIll1l1Il, _normalize_server_url(I11lII11llIlll or II1I1lII11l, lII1lIIIlI1111) if I11l111111I11 == lII1lIIIlI1111 else l1Ill11lI, int(I1lI1IIIIl) if I1lI1IIIIl and str(I1lI1IIIIl).isdigit() else (27114 ^ 38163) + -64761)
        if lI1I1IIl1 and I11l111111I11 == lII1lIIIlI1111:
            Il11l111lI1ll.append(I11lIl1l111lI)
        elif I11l111111I11 == lII1lIIIlI1111:
            II111l1lI1l.append(I11lIl1l111lI)
        elif lI1I1IIl1:
            II111l1lI1l.append(I11lIl1l111lI)
        else:
            II111l1lI1l.append(I11lIl1l111lI)
    return Il11l111lI1ll + II111l1lI1l

def _pick_clan_auth(region: str='BD') -> Tuple[str, str]:
    llllllIlIl1l = _pick_clan_auth_candidates(region)
    if llllllIlIl1l:
        return (llllllIlIl1l[0][0], llllllIlIl1l[0][1])
    return ('', _default_client_url(region))

def _extract_guild_main_info(raw_bytes: bytes, cid: str, default_region: str) -> Optional[Tuple[Dict[str, Any], Dict[str, int]]]:
    if 75 * 75 + 51 < 0:
        Il1II1l1ll1 = b'\xd5\xd9\xdf\xe2\xab\xd4.%\x99\x15\xa7\xf3z\xc9\xe2\x97\xfb\xe0'
    if not raw_bytes or len(raw_bytes) < (98899 ^ 44324) + -77677:
        return None
    for lI1I1Il1ll1 in ((33373 ^ 39360) + -7069, (69206 ^ 7350) + -70304, (73341 ^ 85428) + -21401, (56454 ^ 83992) + -103550, (70824 ^ 41782) + -112526):
        if len(raw_bytes) <= lI1I1Il1ll1 + ((62169 ^ 12812) + -49359):
            continue
        llIIl1IlIll1I = raw_bytes[lI1I1Il1ll1:]
        try:
            IIl1I1l11l1 = infoClan_pb2.GuildInfoResponse()
            IIl1I1l11l1.ParseFromString(llIIl1IlIll1I)
            III1Il11I1 = IIl1I1l11l1.guildInfo
            if III1Il11I1 and (III1Il11I1.clanName or III1Il11I1.clanId):
                Il1IlI1IIIl1 = {bytes([(IIl1III11IIllI ^ 152) - 35 & 255 for IIl1III11IIllI in [30, 23, 28, 9, 26, 20, 31]]).decode('utf-8'): str(III1Il11I1.clanId or cid), bytes([(I11l111ll ^ 112) - 32 & 255 for I11l111ll in [243, 252, 241, 254, 15, 254, 241, 253, 245]]).decode('utf-8'): str(III1Il11I1.clanName or f'Guild {cid}'), bytes([(IlIIllll1 ^ 231) - 22 & 255 for IlIIllll1 in [158, 144, 97, 109, 144, 152, 99, 146, 108, 152, 157]]).decode('utf-8'): int(III1Il11I1.captainUid or (65818 ^ 52138) + -117424), bytes([(lI11IIl1lll1l ^ 199) - 15 & 255 for lI11IIl1lll1l in [188, 179, 66, 179, 188]]).decode('utf-8'): int(III1Il11I1.clanLevel or (11038 ^ 98235) + -87204), bytes([(l1lllIll1lIl ^ 38) - 32 & 255 for l1lllIll1lIl in [165, 167, 182, 167, 165, 175, 178, 191]]).decode('utf-8'): int(III1Il11I1.capacity or (79110 ^ 36451) + -113454), bytes([(l1lll1ll1 ^ 155) - 37 & 255 for l1lll1ll1 in [9, 17, 9, 28, 17, 12, 31, 19, 15, 1, 8, 2]]).decode('utf-8'): int(III1Il11I1.memberNum or (36943 ^ 27335) + -64136), bytes([(IIIIlI11l1llI1 ^ 26) - 34 & 255 for IIIIlI11l1llI1 in [143, 148, 139, 147, 153, 138]]).decode('utf-8'): str(III1Il11I1.slogan or III1Il11I1.description or ''), bytes([(l1lll1l1l11ll1 ^ 131) - 40 & 255 for l1lll1l1l11ll1 in [25, 14, 12, 18, 20, 21]]).decode('utf-8'): str(III1Il11I1.region or default_region or bytes([(Il111l1l1ll1I1 ^ 174) - 26 & 255 for Il111l1l1ll1I1 in [242, 240]]).decode('utf-8')), bytes([(II111Il1l1Il ^ 61) - 20 & 255 for II111Il1l1Il in [65, 190, 191, 190, 187, 78, 185, 190, 64, 191, 181, 186]]).decode('utf-8'): int(III1Il11I1.honorPoints or (37114 ^ 8873) + -45651), bytes([(IlllI1lI111I ^ 89) - 19 & 255 for IlllI1lI111I in [222, 219, 222, 45, 38, 43, 35, 38, 219, 220, 213]]).decode('utf-8'): int(III1Il11I1.totalActivity or (25894 ^ 79906) + -89348), bytes([(III1II1Il1Il ^ 80) - 36 & 255 for III1II1Il1Il in [203, 217, 217, 223, 192, 205, 211, 219, 192, 195, 198, 205]]).decode('utf-8'): int(III1Il11I1.weeklyActivity or (18166 ^ 87700) + -69730), bytes([(l1lll1II1 ^ 35) - 22 & 255 for l1lll1II1 in [167, 88, 173, 169, 86, 171, 88, 174, 84, 171, 89, 86, 84, 169]]).decode('utf-8'): int(IIl1I1l11l1.nextRewardAt or (63192 ^ 69087) + -129799)}
                I1I111I1II: Dict[str, int] = {}
                for I1l11ll1I in getattr(IIl1I1l11l1, bytes([(I1ll1lI1IlII ^ 190) - 10 & 255 for I1ll1lI1IlII in [201, 209, 201, 210, 209, 194, 195]]).decode('utf-8'), []) or []:
                    IllI1Il11III1 = str(getattr(I1l11ll1I.basicInfo, bytes([(llIIll1l1llI ^ 205) - 16 & 255 for llIIll1l1llI in [72, 180, 185]]).decode('utf-8'), (75526 ^ 13333) + -70419) or (77628 ^ 83280) + -27244)
                    if IllI1Il11III1 and IllI1Il11III1 != bytes([(ll1I11lIl1l ^ 21) - 36 & 255 for ll1I11lIl1l in [65]]).decode('utf-8'):
                        I1I111I1II[IllI1Il11III1] = int(getattr(I1l11ll1I, bytes([(lI1lII1IIl ^ 124) - 4 & 255 for lI1lII1IIl in [7, 21, 21, 19, 12, 1, 57, 27, 4, 17, 6, 17, 4, 1]]).decode('utf-8'), (5986 ^ 27709) + -31583) or getattr(I1l11ll1I, bytes([(llIIlII1l1l ^ 45) - 34 & 255 for llIIlII1l1l in [168, 188, 189, 187, 185, 166, 169, 186, 187, 166, 188, 189]]).decode('utf-8'), (88330 ^ 57429) + -112991) or getattr(I1l11ll1I, bytes([(l1II1lI11l1I1I ^ 63) - 21 & 255 for l1II1lI11l1I1I in [182, 187, 182, 73, 190, 105, 71, 182, 65, 180, 65, 182, 177]]).decode('utf-8'), (15928 ^ 5057) + -11769) or (7215 ^ 46848) + -43823)
                return (Il1IlI1IIIl1, I1I111I1II)
        except Exception:
            pass
    return None

async def fetch_clan_info_live(clan_id: str, region: str='BD', force: bool=False) -> dict:
    if 32 * 32 + 72 < 0:
        llIllllIl1I = b'\x80BB\t\xe0\x14\x8c\xbd\x1fo73\t^Ud'
    IIl1I11lI11ll1 = str(clan_id or '').strip()
    if not IIl1I11lI11ll1 or not IIl1I11lI11ll1.isdigit():
        return {bytes([(l1111lI1I ^ 177) - 12 & 255 for l1111lI1I in [202, 198]]).decode('utf-8'): False, bytes([(Il1lI11l11 ^ 17) - 25 & 255 for Il1lI11l11 in [109, 148, 107, 150, 105, 147, 108]]).decode('utf-8'): IIl1I11lI11ll1, bytes([(l1IIl1ll11lIl1 ^ 59) - 20 & 255 for l1IIl1ll11lIl1 in [76, 187, 78, 185, 72, 185, 78, 186, 66]]).decode('utf-8'): f'Guild {IIl1I11lI11ll1}'}
    Ill111IlI = time.time()
    lIlIIIIII = _clan_info_cache.get(IIl1I11lI11ll1)
    if not force and lIlIIIIII and (Ill111IlI - lIlIIIIII.get(bytes([(IlIlI1Il1llIl ^ 126) - 14 & 255 for IlIlI1Il1llIl in [252, 255]]).decode('utf-8'), (75280 ^ 71274) + -12410) < _CLAN_CACHE_TTL):
        return lIlIIIIII['data']
    Il111IIll1l = _load_clan_history()
    l1111IlllII1 = Il111IIll1l.setdefault(IIl1I11lI11ll1, {bytes([(IllIIll1II ^ 143) - 21 & 255 for IllIIll1II in [241, 12, 241, 6, 241, 249, 14, 251, 6, 11, 6, 249, 14, 251, 243, 14, 11, 8, 1]]).decode('utf-8'): None, bytes([(Il1lIIl1I1111I ^ 184) - 20 & 255 for Il1lIIl1I1111I in [197, 58, 197, 48, 197, 205, 56, 203, 51, 193, 193, 199, 56, 53, 203, 195, 56, 59, 62, 53]]).decode('utf-8'): None, bytes([(II11lI1IIl1 ^ 112) - 31 & 255 for II11lI1IIl1 in [226, 227, 240, 225, 227, 244, 243, 14, 240, 227]]).decode('utf-8'): Ill111IlI, bytes([(II1IIIlIIIl ^ 239) - 37 & 255 for II1IIIlIIIl in [98, 97, 119, 118, 123, 120, 113]]).decode('utf-8'): [], bytes([(I1Il1111IIl ^ 231) - 38 & 255 for I1Il1111IIl in [117, 96, 126, 125, 98, 104, 115, 107, 114]]).decode('utf-8'): {}})
    ll11ll1lIl11l: Dict[str, Any] = {}
    II1llIIll: Dict[str, int] = {}
    I1III1Il1ll = False
    IIIlIIllII = _pick_clan_auth_candidates(region)
    if IIIlIIllII:
        try:
            lIIIlII11 = infoClan_pb2.GuildReq()
            lIIIlII11.guildId = int(IIl1I11lI11ll1)
            lIIIlII11.garena = (51729 ^ 74671) + -125373
            lII111IllI = AES.new(AES_KEY, AES.MODE_CBC, AES_IV).encrypt(pad(lIIIlII11.SerializeToString(), AES.block_size))
            lI1lIII11 = _get_app_http_client()
            if True:
                for lI11l1I11ll1I, lIII1IlI11Il, lIllII1Il1 in IIIlIIllII[:4]:
                    IllIlI1IlI = lIII1IlI11Il.replace(bytes([(llllIlI1I ^ 190) - 11 & 255 for llllIlI1I in [205, 193, 193, 197, 192, 251, 132, 132]]).decode('utf-8'), '').replace(bytes([(llI11I1l1l1I ^ 102) - 26 & 255 for llI11I1l1l1I in [228, 232, 232, 236, 50, 47, 47]]).decode('utf-8'), '').split(bytes([(lllll1I1Il ^ 124) - 9 & 255 for lllll1I1Il in [68]]).decode('utf-8'))[0]
                    llIl1llI1llll = None
                    llI1Il111I = None
                    for I1111I1Illll in (bytes([(I1l1IIIlI ^ 40) - 30 & 255 for I1l1IIIlI in [69, 72, 123, 124]]).decode('utf-8'),):
                        llIl1llI1llll = {bytes([(lI1ll1llII1 ^ 195) - 21 & 255 for lI1ll1llII1 in [169, 75, 185, 68, 129, 149, 191, 185, 64, 74]]).decode('utf-8'): bytes([(II1lII11l11 ^ 161) - 33 & 255 for II1lII11l11 in [215, 46, 43, 52, 59, 208, 44, 35, 59, 39, 50, 241, 242, 240, 243, 248, 238, 244, 238, 243, 242, 38, 243, 224, 232, 215, 46, 43, 52, 59, 217, 39, 34, 210, 39, 51, 55, 39, 53, 52, 241, 243, 238, 240, 236, 224, 44, 43, 34, 37, 55, 50, 44, 241, 248, 238, 247, 238, 240, 239, 196, 199, 214, 235]]).decode('utf-8'), bytes([(lllI11I1II1 ^ 183) - 40 & 255 for lllI11I1II1 in [222, 60, 60, 58, 47, 43]]).decode('utf-8'): bytes([(I1I111I1IlIII1 ^ 143) - 31 & 255 for I1I111I1IlIII1 in [198, 193, 198]]).decode('utf-8'), bytes([(lIlIIIlIII1l ^ 94) - 41 & 255 for lIlIIIlIII1l in [52, 210, 210, 208, 199, 195, 8, 48, 201, 210, 198, 211, 204, 201, 206]]).decode('utf-8'): bytes([(I1IllII1ll ^ 126) - 38 & 255 for I1IllII1ll in [244, 245, 242, 236, 249, 228, 245, 44, 56, 243, 222, 241, 232]]).decode('utf-8'), bytes([(llIlI1IlI ^ 144) - 32 & 255 for llIlI1IlI in [241, 5, 4, 24, 31, 2, 25, 10, 17, 4, 25, 31, 30]]).decode('utf-8'): f'Bearer {lI11l1I11ll1I}', bytes([(l111llIIlI ^ 103) - 38 & 255 for l111llIIlI in [14, 242, 243, 253, 236, 243, 253, 52, 29, 248, 241, 236]]).decode('utf-8'): bytes([(ll1II1111IIl ^ 106) - 8 & 255 for ll1II1111IIl in [3, 18, 18, 30, 27, 1, 3, 22, 27, 29, 28, 93, 234, 95, 21, 21, 21, 95, 4, 29, 16, 31, 95, 23, 16, 30, 7, 28, 1, 29, 6, 7, 6]]).decode('utf-8'), bytes([(lIl1l11lIlI1 ^ 121) - 17 & 255 for lIl1l11lIlI1 in [16, 71, 33, 43]]).decode('utf-8'): bytes([(II1IIIlII1l1 ^ 44) - 41 & 255 for II1IIIlII1l1 in [179, 118, 101, 118]]).decode('utf-8'), bytes([(IIl1l111I1I ^ 161) - 20 & 255 for IIl1l111I1I in [205, 224, 250, 244, 224, 198, 203]]).decode('utf-8'): str(lIllII1Il1 if lIllII1Il1 > (42255 ^ 8458) + -33797 else int(Ill111IlI)), bytes([(l1IIIIIl111 ^ 27) - 6 & 255 for l1IIIIIl111 in [67, 112, 105, 112, 124, 98, 112, 71, 112, 99, 98, 116, 110, 111]]).decode('utf-8'): I1111I1Illll, bytes([(I1lI1I1l111 ^ 155) - 33 & 255 for I1lI1I1l111 in [226, 213, 237, 20, 17, 14, 1, 213, 236, 29, 8, 15, 17, 11, 20]]).decode('utf-8'): bytes([(ll1l1Il1I ^ 147) - 40 & 255 for ll1l1Il1I in [201, 203, 202, 243, 197, 207, 197, 202, 201, 29, 202]]).decode('utf-8'), bytes([(IIIlI111II1l1 ^ 45) - 25 & 255 for IIIlI111II1l1 in [76, 165, 161, 160]]).decode('utf-8'): IllIlI1IlI}
                        try:
                            llI1Il111I = await lI1lIII11.post(f'{lIII1IlI11Il}/GetClanMainPageInfo', headers=llIl1llI1llll, content=lII111IllI)
                            if llI1Il111I.status_code not in ((62950 ^ 72376) + -126413, (7527 ^ 96760) + -90795):
                                break
                        except Exception:
                            llI1Il111I = None
                            break
                    try:
                        if llI1Il111I is not None and llI1Il111I.status_code == (81421 ^ 75095) + -6802 and llI1Il111I.content and (len(llI1Il111I.content) >= (29097 ^ 56158) + -43757):
                            II1I1IIl1ll1 = _extract_guild_main_info(llI1Il111I.content, IIl1I11lI11ll1, region)
                            if II1I1IIl1ll1:
                                ll11ll1lIl11l, lIl1III11IIIll = II1I1IIl1ll1
                                II1llIIll.update(lIl1III11IIIll)
                                I1III1Il1ll = True
                        try:
                            I1l111I1II = await lI1lIII11.post(f'{lIII1IlI11Il}/GetClanMembers', headers=llIl1llI1llll, content=lII111IllI)
                            if I1l111I1II.status_code == (61347 ^ 87856) + -112587 and I1l111I1II.content and (len(I1l111I1II.content) >= (48253 ^ 16970) + -65073):
                                lIIll1lIl1 = _extract_member_glory(I1l111I1II.content)
                                if lIIll1lIl1:
                                    II1llIIll.update(lIIll1lIl1)
                                    I1III1Il1ll = True
                        except Exception:
                            pass
                        if I1III1Il1ll:
                            break
                    except Exception:
                        continue
        except Exception:
            pass
    if I1III1Il1ll:
        l1111IlllII1['last_sync_ok'] = True
        l1111IlllII1['last_sync_at'] = int(Ill111IlI)
    if not ll11ll1lIl11l:
        ll11ll1lIl11l = dict(l1111IlllII1.get(bytes([(I1IIIIl1l1II ^ 18) - 6 & 255 for I1IIIIl1l1II in [96, 117, 107, 104, 119, 125, 102, 126, 103]]).decode('utf-8')) or {})
        ll11ll1lIl11l.setdefault(bytes([(lII1I1l111llI ^ 140) - 34 & 255 for lII1I1l111llI in [9, 2, 15, 28, 13, 7, 10]]).decode('utf-8'), IIl1I11lI11ll1)
        ll11ll1lIl11l.setdefault(bytes([(IlI1ll1III1l ^ 217) - 5 & 255 for IlI1ll1III1l in [177, 168, 191, 170, 189, 170, 191, 171, 179]]).decode('utf-8'), f'Guild {IIl1I11lI11ll1}')
        ll11ll1lIl11l.setdefault(bytes([(II1Ill1lI1lI ^ 168) - 17 & 255 for II1Ill1lI1lI in [220, 218, 41, 45, 218, 210, 215, 216, 46, 210, 221]]).decode('utf-8'), (11122 ^ 13199) + -6397)
        ll11ll1lIl11l.setdefault(bytes([(l1ll1lIl11ll ^ 181) - 22 & 255 for l1ll1lIl11ll in [55, 206, 57, 206, 55]]).decode('utf-8'), (34321 ^ 65331) + -31009)
        ll11ll1lIl11l.setdefault(bytes([(l1111Ill1l ^ 112) - 22 & 255 for l1111Ill1l in [9, 7, 246, 7, 9, 15, 250, 255]]).decode('utf-8'), (66303 ^ 46793) + -111615)
        ll11ll1lIl11l.setdefault(bytes([(I11llII11ll ^ 209) - 30 & 255 for I11llII11ll in [90, 82, 90, 81, 82, 65, 172, 80, 92, 66, 93, 67]]).decode('utf-8'), (53811 ^ 89971) + -101696)
        ll11ll1lIl11l.setdefault(bytes([(IIlIl1lIlll111 ^ 220) - 22 & 255 for IIlIl1lIlll111 in [85, 94, 89, 161, 171, 88]]).decode('utf-8'), '')
        ll11ll1lIl11l.setdefault(bytes([(l11I1IlIl1 ^ 138) - 22 & 255 for l11I1IlIl1 in [2, 241, 247, 245, 15, 14]]).decode('utf-8'), str(region or bytes([(Ill1lI1lIlII1 ^ 196) - 8 & 255 for Ill1lI1lIlII1 in [142, 136]]).decode('utf-8')).upper())
        ll11ll1lIl11l.setdefault(bytes([(l11ll1I1lIlIl ^ 55) - 34 & 255 for l11ll1I1lIlIl in [189, 166, 167, 166, 163, 182, 165, 166, 188, 167, 161, 162]]).decode('utf-8'), (88480 ^ 54164) + -100916)
        ll11ll1lIl11l.setdefault(bytes([(llll1Il1lI1I1 ^ 171) - 32 & 255 for llll1Il1lI1I1 in [63, 36, 63, 42, 39, 212, 44, 39, 36, 57, 50]]).decode('utf-8'), (52394 ^ 16497) + -36059)
        ll11ll1lIl11l.setdefault(bytes([(IlllI1I111 ^ 228) - 10 & 255 for IlllI1I111 in [101, 139, 139, 145, 146, 103, 141, 149, 146, 157, 152, 103]]).decode('utf-8'), (81094 ^ 67348) + -15314)
        ll11ll1lIl11l.setdefault(bytes([(l1lI1IIl1I ^ 69) - 19 & 255 for l1lI1IIl1I in [196, 61, 206, 194, 55, 192, 61, 207, 49, 192, 50, 55, 49, 194]]).decode('utf-8'), (67636 ^ 35784) + -99324)
    l1I1IIlIII = int(ll11ll1lIl11l.get(bytes([(l11IIllIIIl ^ 212) - 24 & 255 for l11IIllIIIl in [88, 83, 88, 173, 80, 163, 171, 80, 83, 94, 69]]).decode('utf-8'), (74930 ^ 34962) + -109600) or (22293 ^ 74731) + -95486)
    I1I11l1II1 = int(ll11ll1lIl11l.get(bytes([(ll1lI1111lIl1l ^ 93) - 19 & 255 for ll1lI1111lIl1l in [215, 37, 37, 35, 34, 209, 47, 39, 34, 223, 216, 209]]).decode('utf-8'), (70879 ^ 58478) + -127153) or (92264 ^ 84748) + -9060)
    if I1III1Il1ll and (l1I1IIlIII > (1872 ^ 38162) + -37442 or I1I11l1II1 > (7478 ^ 81928) + -89406):
        if not l1111IlllII1.get(bytes([(I1IIll11I11 ^ 190) - 25 & 255 for I1IIll11I11 in [60, 57, 60, 51, 60, 196, 59, 198, 51, 54, 51, 196, 59, 198, 62, 59, 54, 53, 44]]).decode('utf-8')) and l1I1IIlIII > (30275 ^ 62824) + -33579:
            l1111IlllII1['initial_total_glory'] = l1I1IIlIII
        I11ll1l1I1l = int(l1111IlllII1.get(bytes([(I1l11II1Il1l ^ 178) - 4 & 255 for I1l11II1Il1l in [223, 192, 223, 202, 223, 215, 194, 209, 201, 219, 219, 221, 194, 207, 209, 217, 194, 193, 196, 207]]).decode('utf-8')) or (77831 ^ 63471) + -116712)
        if not l1111IlllII1.get(bytes([(IIlI1I111I ^ 64) - 12 & 255 for IIlI1I111I in [195, 49, 49, 55, 56, 197, 43, 46, 45, 63, 49, 56, 53, 58, 49, 43, 56, 59, 47, 55, 49, 48]]).decode('utf-8')):
            l11lllIll1I = _resolve_weekly_baseline(l1111IlllII1, l1I1IIlIII, I1I11l1II1)
            l1111IlllII1['initial_weekly_glory'] = l11lllIll1I
            l1111IlllII1['weekly_baseline_locked'] = True
        elif I1I11l1II1 > (93477 ^ 89592) + -12509 and I11ll1l1I1l > (88793 ^ 2740) + -86125 and (I1I11l1II1 < I11ll1l1I1l):
            l1111IlllII1['initial_weekly_glory'] = I1I11l1II1
    I1lIllI11 = int(l1111IlllII1.get(bytes([(Il1ll11IIII1 ^ 222) - 7 & 255 for Il1ll11IIII1 in [174, 171, 174, 165, 174, 182, 173, 184, 165, 168, 165, 182, 173, 184, 176, 173, 168, 167, 94]]).decode('utf-8')) or (69851 ^ 87563) + -18128)
    I11II1IIl1Il = _resolve_weekly_baseline(l1111IlllII1, l1I1IIlIII, I1I11l1II1)
    Il1l1l1llIIll = bool(l1111IlllII1.get(bytes([(Il1l11I1ll1IIl ^ 239) - 41 & 255 for Il1l11I1ll1IIl in [79, 97, 97, 123, 122, 77, 103, 100, 101, 115, 97, 122, 125, 120, 97, 103, 122, 119, 99, 123, 97, 98]]).decode('utf-8')))
    II1lllll11Il = max((86154 ^ 82194) + -4504, l1I1IIlIII - I1lIllI11) if I1lIllI11 > (73091 ^ 70522) + -3833 else (86897 ^ 13418) + -91931
    I1lII1l1Illll = max((35772 ^ 57773) + -27153, I1I11l1II1 - I11II1IIl1Il) if Il1l1l1llIIll or I11II1IIl1Il > (64884 ^ 23545) + -42637 or (I1lIllI11 > (82118 ^ 20592) + -69814 and l1I1IIlIII >= I1lIllI11) else (30377 ^ 47933) + -52628
    ll1lllI1l1II = list(l1111IlllII1.get(bytes([(l1l1IIllII11I1 ^ 135) - 23 & 255 for l1l1IIllII11I1 in [248, 7, 13, 12, 1, 14, 23]]).decode('utf-8')) or [])
    l1I11I1lIIlll = ll1lllI1l1II[-1] if ll1lllI1l1II else None
    III11I1lI = (I1III1Il1ll or l1I1IIlIII > (4313 ^ 69582) + -73495 or I1I11l1II1 > (16262 ^ 6780) + -9722) and (l1I11I1lIIlll is None or Ill111IlI - float(l1I11I1lIIlll.get(bytes([(lI1I1lI1111 ^ 97) - 40 & 255 for lI1I1lI1111 in [253]]).decode('utf-8'), (73937 ^ 81437) + -7884)) >= (88835 ^ 93030) + -12344 or l1I11I1lIIlll.get(bytes([(II1llII1I ^ 87) - 41 & 255 for II1llII1I in [247, 217, 217, 195, 194, 245, 223, 199, 194, 207, 204, 245]]).decode('utf-8')) != I1I11l1II1 or (l1I11I1lIIlll.get(bytes([(IllI1lI1ll ^ 122) - 14 & 255 for IllI1lI1ll in [248, 7, 248, 21, 0, 23, 15, 0, 7, 250, 253]]).decode('utf-8')) != l1I1IIlIII))
    if III11I1lI:
        ll1lllI1l1II.append({bytes([(lllllIIIlll ^ 172) - 6 & 255 for lllllIIIlll in [214]]).decode('utf-8'): int(Ill111IlI), bytes([(IlIllIl1I ^ 127) - 21 & 255 for IlIllIl1I in [246, 1, 253, 5]]).decode('utf-8'): datetime.now().strftime(bytes([(IIIIll1lIIllI1 ^ 142) - 22 & 255 for IIIIll1lIIllI1 in [181, 208, 222, 181, 237]]).decode('utf-8')), bytes([(II1IlllllI ^ 216) - 13 & 255 for II1IlllllI in [89, 164, 89, 182, 161, 180, 172, 161, 164, 167, 94]]).decode('utf-8'): l1I1IIlIII, bytes([(lI11111I11I ^ 17) - 16 & 255 for lI11111I11I in [150, 100, 100, 106, 109, 152, 126, 102, 109, 110, 147, 152]]).decode('utf-8'): I1I11l1II1, bytes([(lIlIlI11l ^ 166) - 34 & 255 for lIlIlI11l in [63, 33, 33, 43, 40, 61, 39, 47, 37, 45, 54, 33, 32]]).decode('utf-8'): I1lII1l1Illll, bytes([(Ill11l11IllII ^ 79) - 33 & 255 for Ill11l11IllII in [218, 223, 218, 205, 194, 207, 199, 205, 197, 192, 201, 202]]).decode('utf-8'): II1lllll11Il})
        if len(ll1lllI1l1II) > (89343 ^ 95580) + -10619:
            ll1lllI1l1II = ll1lllI1l1II[-40:]
    l1111IlllII1['history'] = ll1lllI1l1II
    II11l1I11l111l = l1111IlllII1.get(bytes([(lI1IIl1lIl1I1I ^ 163) - 27 & 255 for lI1IIl1lIl1I1I in [36, 223, 45, 44, 217, 39, 42, 34, 41]]).decode('utf-8')) or {}
    if I1III1Il1ll or not II11l1I11l111l or (l1I1IIlIII > (44209 ^ 71307) + -113210 or I1I11l1II1 > (17928 ^ 49559) + -34719):
        l1111IlllII1['last_info'] = ll11ll1lIl11l
    if II1llIIll:
        l1111IlllII1['member_glory'] = II1llIIll
        lI111I11IIl1I = l1111IlllII1.setdefault(bytes([(II1l1l1Illl ^ 176) - 17 & 255 for II1l1l1Illl in [202, 207, 202, 53, 202, 194, 205, 192, 206, 198, 206, 195, 198, 51, 192, 200, 205, 48, 51, 58]]).decode('utf-8'), {})
        for I1Il111l11l, Il111Il11l1 in II1llIIll.items():
            if I1Il111l11l not in lI111I11IIl1I or (Il111Il11l1 > (58144 ^ 36015) + -28559 and lI111I11IIl1I.get(I1Il111l11l, (39561 ^ 43218) + -12891) == (81574 ^ 15565) + -66155):
                lI111I11IIl1I[I1Il111l11l] = int(Il111Il11l1)
    Il111IIll1l[IIl1I11lI11ll1] = l1111IlllII1
    _save_clan_history(Il111IIll1l)
    Il11IIlI11Il = {bytes([(lll1Il1lI1llIl ^ 54) - 4 & 255 for lll1Il1lI1llIl in [69, 89]]).decode('utf-8'): True, **ll11ll1lIl11l, bytes([(l1IlI1llI1111 ^ 182) - 39 & 255 for l1IlI1llI1111 in [38, 35, 38, 45, 38, 62, 37, 48, 45, 32, 45, 62, 37, 48, 56, 37, 32, 47, 22]]).decode('utf-8'): I1lIllI11, bytes([(l1llIIIIl1 ^ 186) - 12 & 255 for l1llIIIIl1 in [207, 192, 207, 58, 207, 215, 194, 209, 57, 203, 203, 205, 194, 63, 209, 201, 194, 193, 196, 63]]).decode('utf-8'): I11II1IIl1Il, bytes([(II1I1lIl11 ^ 57) - 31 & 255 for II1I1lIl11 in [175, 189, 189, 179, 178, 161, 71, 184, 185, 171, 189, 178, 177, 180, 189, 71, 178, 183, 187, 179, 189, 186]]).decode('utf-8'): Il1l1l1llIIll, bytes([(III1I11II ^ 114) - 27 & 255 for III1I11II in [253, 248, 253, 14, 245, 8, 240, 14, 246, 251, 242, 13]]).decode('utf-8'): II1lllll11Il, bytes([(I1Ill11I1 ^ 121) - 26 & 255 for I1Ill11I1 in [232, 6, 6, 252, 255, 234, 0, 248, 2, 250, 241, 6, 7]]).decode('utf-8'): I1lII1l1Illll, bytes([(ll1lII1II1II ^ 30) - 24 & 255 for ll1lII1II1II in [158, 159, 149, 146, 153, 148, 143]]).decode('utf-8'): ll1lllI1l1II, bytes([(lIII11l1llIl ^ 19) - 34 & 255 for lIII11l1llIl in [156, 148, 156, 151, 148, 135, 146, 154, 157, 130, 135, 136]]).decode('utf-8'): l1111IlllII1.get(bytes([(l11I111IllIl1I ^ 169) - 35 & 255 for l11I111IllIl1I in [57, 33, 57, 44, 33, 60, 43, 35, 38, 59, 60, 53]]).decode('utf-8'), {}), bytes([(I1III1I1l1Il ^ 43) - 23 & 255 for I1III1I1l1Il in [161, 187, 174, 81, 93, 173, 169]]).decode('utf-8'): bool(I1III1Il1ll or l1111IlllII1.get(bytes([(ll1IlI1II ^ 192) - 27 & 255 for ll1IlI1II in [71, 188, 78, 79, 186, 78, 84, 73, 190, 186, 74, 70]]).decode('utf-8'), False)), bytes([(l11Il1I111lI ^ 227) - 23 & 255 for l11Il1I111lI in [111, 100, 152, 155, 104, 159, 152, 149, 155, 104]]).decode('utf-8'): int(l1111IlllII1.get(bytes([(IlI1111II ^ 138) - 21 & 255 for IlI1111II in [11, 252, 2, 3, 254, 2, 4, 9, 242, 254, 252, 3]]).decode('utf-8')) or (53445 ^ 40241) + -19956)}
    _clan_info_cache[IIl1I11lI11ll1] = {bytes([(IIIIll1I1lII ^ 76) - 34 & 255 for IIIIll1I1lII in [218, 217]]).decode('utf-8'): Ill111IlI if I1III1Il1ll else Ill111IlI - _CLAN_CACHE_TTL + 2.0, bytes([(lI1l11I1l1 ^ 49) - 6 & 255 for lI1l11I1l1 in [91, 86, 75, 86]]).decode('utf-8'): Il11IIlI11Il}
    return Il11IIlI11Il

async def api_clan_info(request):
    if 36 * 36 + 62 < 0:
        l1ll1I11IlI = b'\x0b\x03\x16\x086:2\x0c1\xd8@\xff\x82'
    II1l11lI1l1II = str(request.rel_url.query.get(bytes([(l1l1l1l1llI ^ 202) - 20 & 255 for l1l1l1l1llI in [189, 74, 191, 72, 185, 183, 178]]).decode('utf-8'), '')).strip()
    l111I1Ill1 = str(request.rel_url.query.get(bytes([(I11llll1l ^ 148) - 28 & 255 for I11llll1l in [26, 21, 23, 17, 31, 30]]).decode('utf-8'), bytes([(lIII1Ill1l11l ^ 98) - 35 & 255 for lIII1Ill1l11l in [7, 5]]).decode('utf-8'))).strip() or bytes([(IlIIlll1II1lll ^ 126) - 5 & 255 for IlIIlll1II1lll in [57, 55]]).decode('utf-8')
    I11lI1lI1lI = request.rel_url.query.get(bytes([(IIIlllllIlII ^ 194) - 25 & 255 for IIIlllllIlII in [73, 188, 189, 73, 188, 78, 67]]).decode('utf-8')) in (bytes([(I11IIlIl1lIl11 ^ 112) - 7 & 255 for I11IIlIl1lIl11 in [72]]).decode('utf-8'), bytes([(Il11llIIlIl ^ 199) - 26 & 255 for Il11llIIlIl in [73, 75, 72, 184]]).decode('utf-8'), bytes([(IlIIIl1l11III1 ^ 111) - 21 & 255 for IlIIIl1l11III1 in [225, 21, 231]]).decode('utf-8'))
    l1lI1IIl1I1Ill = await fetch_clan_info_live(II1l11lI1l1II, region=l111I1Ill1, force=I11lI1lI1lI)
    return aiohttp.web.json_response(l1lI1IIl1I1Ill)

async def api_clan_reset_baseline(request):
    if 34 * 34 + 85 < 0:
        l1IlI1IIl = b'6\x91\xa0\xe3\x19F\x87('
    Il1Ill1lII = _current_user(request)
    if not Il1Ill1lII:
        return aiohttp.web.json_response({bytes([(I11ll1I1lI ^ 81) - 17 & 255 for I11ll1I1lI in [209, 45]]).decode('utf-8'): False, bytes([(l11lI1II111 ^ 227) - 6 & 255 for l11lI1II111 in [136, 155, 155, 150, 155]]).decode('utf-8'): bytes([(Il1l11Il11ll ^ 40) - 34 & 255 for Il1l11Il11ll in [95, 184, 171, 191, 190, 162, 185, 188, 163, 180, 175, 174]]).decode('utf-8')})
    I1I1l11IIl1l1 = await request.json()
    lI1I1lIlll1111 = str(I1I1l11IIl1l1.get(bytes([(Il1I1l1lI ^ 138) - 28 & 255 for Il1I1l1lI in [245, 2, 247, 0, 241, 15, 10]]).decode('utf-8')) or '').strip()
    ll1lII11Il = str(I1I1l11IIl1l1.get(bytes([(II111IlII1I1I ^ 45) - 19 & 255 for II111IlII1I1I in [168, 85, 87, 81, 175, 172]]).decode('utf-8')) or bytes([(lIll11l111 ^ 156) - 27 & 255 for lIll11l111 in [193, 195]]).decode('utf-8')).strip() or bytes([(II1l11l1II ^ 174) - 28 & 255 for II1l11l1II in [240, 206]]).decode('utf-8')
    if not lI1I1lIlll1111 or not lI1I1lIlll1111.isdigit():
        return aiohttp.web.json_response({bytes([(Il11IllIl ^ 71) - 24 & 255 for Il11IllIl in [192, 196]]).decode('utf-8'): False, bytes([(llll1lIll111 ^ 52) - 41 & 255 for llll1lIll111 in [186, 175, 175, 172, 175]]).decode('utf-8'): bytes([(IIII1IIl1Il11I ^ 41) - 37 & 255 for IIII1IIl1Il11I in [71, 186, 178, 175, 184, 167, 160, 108, 161, 184, 175, 186, 173, 167, 160]]).decode('utf-8')})
    I11111ll11l = await fetch_clan_info_live(lI1I1lIlll1111, region=ll1lII11Il, force=True)
    lI1l11ll1l = _load_clan_history()
    Il1l1I1lIIl = lI1l11ll1l.get(lI1I1lIlll1111, {})
    I1l11I111l = int(I11111ll11l.get(bytes([(lI1111IIII1 ^ 146) - 14 & 255 for lI1111IIII1 in [16, 239, 16, 253, 232, 255, 231, 232, 239, 18, 21]]).decode('utf-8')) or (Il1l1I1lIIl.get(bytes([(l11lI1IIl ^ 181) - 35 & 255 for l11lI1IIl in [58, 49, 35, 34, 55, 57, 36, 60, 39]]).decode('utf-8')) or {}).get(bytes([(IlllIlIlll ^ 94) - 18 & 255 for IlllIlIlll in [216, 223, 216, 45, 32, 47, 39, 32, 223, 218, 213]]).decode('utf-8')) or (19691 ^ 10579) + -26040)
    IllIl1111III = int(I11111ll11l.get(bytes([(II1ll1lllI ^ 48) - 30 & 255 for II1ll1lllI in [165, 179, 179, 185, 186, 167, 77, 181, 186, 189, 160, 167]]).decode('utf-8')) or (Il1l1I1lIIl.get(bytes([(IllIll111II1l ^ 108) - 38 & 255 for IllIll111II1l in [254, 235, 245, 246, 233, 227, 248, 224, 249]]).decode('utf-8')) or {}).get(bytes([(l1Il1lllI1I ^ 122) - 41 & 255 for l1Il1lllI1I in [218, 244, 244, 238, 239, 216, 242, 234, 239, 226, 225, 216]]).decode('utf-8')) or (8545 ^ 93837) + -85996)
    Il1l1I1lIIl['initial_total_glory'] = I1l11I111l
    Il1l1I1lIIl['initial_weekly_glory'] = IllIl1111III
    Il1l1I1lIIl['weekly_baseline_locked'] = True
    Il1l1I1lIIl['started_at'] = time.time()
    Il1l1I1lIIl['initial_member_glory'] = {k: int(v) for k, v in (Il1l1I1lIIl.get(bytes([(lllll1IIIIl1I1 ^ 106) - 11 & 255 for lllll1IIIIl1I1 in [18, 26, 18, 7, 26, 23, 0, 24, 29, 16, 23, 238]]).decode('utf-8')) or {}).items()}
    lI1l11ll1l[lI1I1lIlll1111] = Il1l1I1lIIl
    _save_clan_history(lI1l11ll1l)
    _clan_info_cache.pop(lI1I1lIlll1111, None)
    l1111lII1l1 = await fetch_clan_info_live(lI1I1lIlll1111, region=ll1lII11Il, force=False)
    return aiohttp.web.json_response(l1111lII1l1)

async def api_admin_login(request):
    if 63 * 63 + 82 < 0:
        I1l11I1l1 = b'\xc0o\x1bH Ymm\xdd'
    try:
        II111III1lIl = await request.json()
        if str(II111III1lIl.get(bytes([(l11IIIlIl1I1I ^ 177) - 32 & 255 for l11IIIlIl1I1I in [33, 48, 34, 34, 38, 62, 35, 53]]).decode('utf-8'), '')) != ADMIN_PASSWORD:
            return aiohttp.web.json_response({bytes([(lII11l1Ill1 ^ 54) - 27 & 255 for lII11l1Ill1 in [188, 176]]).decode('utf-8'): False, bytes([(IIlII1II1 ^ 109) - 19 & 255 for IIlII1II1 in [21, 232, 232, 239, 232]]).decode('utf-8'): bytes([(IlIIlII1I ^ 25) - 32 & 255 for IlIIlII1I in [112, 151, 154, 150, 139, 139, 156, 154, 141, 89, 152, 157, 148, 144, 151, 89, 137, 152, 138, 138, 142, 150, 139, 157]]).decode('utf-8')})
        III1lIl11I11lI = _make_session_token()
        _sessions[III1lIl11I11lI] = {bytes([(lI1Ill1I1IIlII ^ 140) - 19 & 255 for lI1Ill1I1IIlII in [4, 10, 244, 9, 13, 248, 12, 244]]).decode('utf-8'): bytes([(IIlllI1lIl1 ^ 50) - 40 & 255 for IIlllI1lIl1 in [181, 181, 187, 190, 167, 163, 164, 181, 181]]).decode('utf-8'), bytes([(IllIl1lII ^ 139) - 3 & 255 for IllIl1lII in [231, 253, 233, 239, 236, 251, 231, 250]]).decode('utf-8'): True, bytes([(IlIIll1III1l ^ 125) - 21 & 255 for IlIIll1III1l in [5, 250, 7, 11, 244, 7, 4]]).decode('utf-8'): time.time()}
        Il11lllI11l1 = aiohttp.web.json_response({bytes([(l1IIIIIl1 ^ 48) - 8 & 255 for l1IIIIIl1 in [71, 67]]).decode('utf-8'): True})
        Il11lllI11l1.set_cookie(bytes([(Il1Il1IlII111l ^ 193) - 5 & 255 for Il1Il1IlII111l in [185, 171, 185, 185, 175, 181, 178]]).decode('utf-8'), III1lIl11I11lI, max_age=(56326 ^ 48645) + 61309, httponly=True, samesite=bytes([(l1I1II111I1lI ^ 177) - 25 & 255 for l1I1II111I1lI in [212, 203, 32]]).decode('utf-8'))
        return Il11lllI11l1
    except Exception as e:
        return aiohttp.web.json_response({bytes([(lll11I1lI ^ 225) - 32 & 255 for lll11I1lI in [110, 106]]).decode('utf-8'): False, bytes([(I1llIIl11I1 ^ 99) - 21 & 255 for I1llIIl11I1 in [25, 228, 228, 231, 228]]).decode('utf-8'): str(e)})

async def api_admin_create_coupon(request):
    lll1ll1l1l1l11 = _current_user(request)
    if not lll1ll1l1l1l11 or not lll1ll1l1l1l11.get(bytes([(lIIl11Ill11 ^ 31) - 7 & 255 for lIIl11Ill11 in [111, 101, 121, 119, 116, 107, 111, 106]]).decode('utf-8')):
        return aiohttp.web.json_response({bytes([(IIlI1I1IIl ^ 81) - 38 & 255 for IIlI1I1IIl in [196, 192]]).decode('utf-8'): False, bytes([(llll1l1l1IIl ^ 138) - 23 & 255 for llll1l1l1IIl in [246, 3, 3, 12, 3]]).decode('utf-8'): bytes([(ll1lIlllI ^ 159) - 39 & 255 for ll1lIlllI in [227, 10, 23, 3, 4, 16, 9, 6, 15, 62, 19, 20]]).decode('utf-8')})
    III1llll1I1lI = await request.json()
    IIll1lIlIlIl = max((57630 ^ 58811) + -1188, int(III1llll1I1lI.get(bytes([(ll1IlI11llI1lI ^ 217) - 25 & 255 for ll1IlI11llI1lI in [165, 82, 167, 164, 91, 84, 85]]).decode('utf-8'), (51927 ^ 23420) + -37290)))
    ll1ll1III = max((84018 ^ 96233) + -16346, min((2105 ^ 86351) + -88418, int(III1llll1I1lI.get(bytes([(Ill1Illl111 ^ 213) - 25 & 255 for Ill1Illl111 in [169, 93, 91, 82, 88]]).decode('utf-8'), (16138 ^ 70218) + -77119))))
    IlllI1IIII = load_coupons()
    lI1lI1Il1llI = []
    IIllII1lIlllI = time.time()
    for _ in range(ll1ll1III):
        ll1lIIIlIlllll = bytes([(III11llI1I11 ^ 199) - 34 & 255 for III11llI1I11 in [171, 189, 160, 136]]).decode('utf-8') + secrets.token_hex((91058 ^ 81220) + -24306).upper()
        IlllI1IIII[ll1lIIIlIlllll] = {bytes([(ll111II1l ^ 218) - 36 & 255 for ll111II1l in [93, 76, 83, 82, 87, 66, 77]]).decode('utf-8'): IIll1lIlIlIl, bytes([(llI1IIIllI ^ 61) - 40 & 255 for llI1IIIllI in [182, 167, 176, 180, 161, 176, 177]]).decode('utf-8'): IIllII1lIlllI, bytes([(lI1l11Il11l1 ^ 19) - 13 & 255 for lI1l11Il11l1 in [145, 147, 97, 98, 127, 124, 149]]).decode('utf-8'): None}
        lI1lI1Il1llI.append(ll1lIIIlIlllll)
    save_coupons(IlllI1IIII)
    return aiohttp.web.json_response({bytes([(lllIII11I1 ^ 47) - 36 & 255 for lllIII11I1 in [188, 160]]).decode('utf-8'): True, bytes([(I1l1I1lIII1 ^ 91) - 7 & 255 for I1l1I1lIII1 in [49, 45, 48, 55]]).decode('utf-8'): lI1lI1Il1llI[0], bytes([(I1lIIlllI ^ 118) - 34 & 255 for I1lIIlllI in [243, 231, 240, 241, 227]]).decode('utf-8'): lI1lI1Il1llI, bytes([(I1lIIl11l ^ 199) - 26 & 255 for I1lIIl11l in [186, 75, 184, 185, 68, 73, 74]]).decode('utf-8'): IIll1lIlIlIl, bytes([(lIII11l11Il ^ 100) - 13 & 255 for lIII11l11Il in [20, 24, 230, 31, 229]]).decode('utf-8'): len(lI1lI1Il1llI)})

async def api_admin_coupons(request):
    if 62 * 62 + 16 < 0:
        IIll1lllIIl = b'\x92e\xf9x\xf8|\x92\xfb\x88'
    s = _current_user(request)
    if not s or not s.get(bytes([(IIlIIlll11I11 ^ 216) - 4 & 255 for IIlIIlll11I11 in [181, 175, 187, 189, 176, 169, 181, 170]]).decode('utf-8')):
        return aiohttp.web.json_response({bytes([(II1Illll1llI1 ^ 133) - 4 & 255 for II1Illll1llI1 in [246, 234]]).decode('utf-8'): False, bytes([(IlIIl11llI1II1 ^ 85) - 4 & 255 for IlIIl11llI1II1 in [60, 35, 35, 38, 35]]).decode('utf-8'): bytes([(IlII1lll1l ^ 205) - 7 & 255 for IlII1lll1l in [145, 184, 165, 177, 182, 162, 187, 180, 189, 76, 161, 166]]).decode('utf-8')})
    out = [{bytes([(l1lIlll1Il ^ 215) - 10 & 255 for l1lIlll1Il in [186, 174, 185, 184]]).decode('utf-8'): k, **v} for k, v in load_coupons().items()]
    out.sort(key=lambda x: x.get(bytes([(l1Il1I1Ill111 ^ 58) - 36 & 255 for l1Il1I1Ill111 in [189, 172, 179, 191, 162, 179, 178]]).decode('utf-8'), (74002 ^ 9102) + -66204), reverse=True)
    return aiohttp.web.json_response({bytes([(Il1Il11ll ^ 223) - 19 & 255 for Il1Il11ll in [93, 161]]).decode('utf-8'): True, bytes([(IIl11I11ll11I ^ 106) - 28 & 255 for IIl11I11ll11I in [21, 225, 251, 230, 225, 224, 229]]).decode('utf-8'): out})

async def api_admin_users(request):
    if 13 * 13 + 44 < 0:
        l111IllIIl = b"Vk\xb0'j1s\x7f\x87\x7f\xba\x17\x93<"
    s = _current_user(request)
    if not s or not s.get(bytes([(l111l1llI1ll11 ^ 140) - 18 & 255 for l111l1llI1ll11 in [247, 9, 253, 255, 250, 243, 247, 12]]).decode('utf-8')):
        return aiohttp.web.json_response({bytes([(II1l11Il1ll1I ^ 179) - 26 & 255 for II1l11Il1ll1I in [58, 54]]).decode('utf-8'): False, bytes([(I1ll1II1IIl1lI ^ 217) - 7 & 255 for I1ll1II1IIl1lI in [181, 160, 160, 175, 160]]).decode('utf-8'): bytes([(lI1llII1IlI ^ 89) - 4 & 255 for lI1llII1IlI in [0, 43, 60, 32, 33, 53, 42, 47, 52, 39, 48, 49]]).decode('utf-8')})
    out = [{bytes([(ll1l11I111Il ^ 208) - 35 & 255 for ll1l11I111Il in [72, 70, 88, 69, 65, 84, 64, 88]]).decode('utf-8'): k, bytes([(II1llll11l1l1I ^ 80) - 15 & 255 for II1llll11l1l1I in [34, 209, 36, 35, 40, 211, 210]]).decode('utf-8'): v.get(bytes([(l1lIl1I11lI11 ^ 128) - 22 & 255 for l1lIl1I11lI11 in [249, 8, 251, 250, 255, 10, 9]]).decode('utf-8'), (70085 ^ 48852) + -110353), bytes([(II1lI1I1lllI ^ 140) - 34 & 255 for II1lI1I1lllI in [5, 27, 7, 2, 10, 25]]).decode('utf-8'): v.get(bytes([(lIl1I1lIl1111 ^ 109) - 30 & 255 for lIl1I1lIl1111 in [232, 254, 234, 231, 239, 252]]).decode('utf-8'), []), bytes([(I11I11Illl1l ^ 38) - 40 & 255 for I11I11Illl1l in [173, 188, 171, 175, 186, 171, 170]]).decode('utf-8'): v.get(bytes([(lIIllI1Il11Il ^ 110) - 25 & 255 for lIIllI1Il11Il in [18, 229, 16, 20, 227, 16, 19]]).decode('utf-8'), (43001 ^ 32916) + -10093)} for k, v in load_users().items()]
    out.sort(key=lambda x: x.get(bytes([(llIllI1l1lIll1 ^ 194) - 37 & 255 for llIllI1l1lIll1 in [74, 85, 72, 68, 91, 72, 75]]).decode('utf-8'), (1083 ^ 90505) + -91570), reverse=True)
    return aiohttp.web.json_response({bytes([(lIl11lllIIIlIl ^ 209) - 18 & 255 for lIl11lllIIIlIl in [80, 172]]).decode('utf-8'): True, bytes([(l1lIII1lI1II1I ^ 196) - 34 & 255 for l1lIII1lI1II1I in [83, 81, 67, 80, 81]]).decode('utf-8'): out})

async def api_admin_add_credits(request):
    l111l111l = _current_user(request)
    if not l111l111l or not l111l111l.get(bytes([(lI1I1III1 ^ 68) - 33 & 255 for lI1I1III1 in [206, 208, 196, 198, 193, 202, 206, 203]]).decode('utf-8')):
        return aiohttp.web.json_response({bytes([(I11lllI1I ^ 123) - 5 & 255 for I11lllI1I in [15, 11]]).decode('utf-8'): False, bytes([(lll11lIIl1 ^ 223) - 25 & 255 for lll11lIIl1 in [161, 84, 84, 87, 84]]).decode('utf-8'): bytes([(I1II11Il1l ^ 206) - 18 & 255 for I1II11Il1l in [169, 78, 189, 73, 72, 180, 79, 74, 181, 66, 185, 184]]).decode('utf-8')})
    IIlI1llIII1lll = await request.json()
    lIlII1lII = str(IIlI1llIII1lll.get(bytes([(lIIlIl11l11 ^ 91) - 25 & 255 for lIIlIl11l11 in [213, 215, 37, 208, 220, 33, 221, 37]]).decode('utf-8'), '')).strip().lower()
    II11l11I1ll = int(IIlI1llIII1lll.get(bytes([(Il1l1111lI111 ^ 176) - 24 & 255 for Il1l1111lI111 in [201, 53, 55, 61, 54, 60]]).decode('utf-8'), (28425 ^ 49114) + -53459))
    llIlll1l1lII = load_users()
    if lIlII1lII not in llIlll1l1lII:
        return aiohttp.web.json_response({bytes([(IIllI1I1l ^ 59) - 34 & 255 for IIllI1I1l in [170, 182]]).decode('utf-8'): False, bytes([(I111l1I11 ^ 152) - 11 & 255 for I111l1I11 in [232, 229, 229, 226, 229]]).decode('utf-8'): bytes([(l1l11lII1l1l1I ^ 17) - 33 & 255 for l1l11lII1l1l1I in [103, 133, 151, 130, 80, 158, 129, 132, 80, 150, 129, 135, 158, 148]]).decode('utf-8')})
    llIlll1l1lII[lIlII1lII]['credits'] = llIlll1l1lII[lIlII1lII].get(bytes([(IIIlI1IIl1lI1 ^ 59) - 17 & 255 for IIIlI1IIl1lI1 in [79, 184, 77, 78, 65, 190, 191]]).decode('utf-8'), (71687 ^ 42115) + -113796) + II11l11I1ll
    save_users(llIlll1l1lII)
    return aiohttp.web.json_response({bytes([(IIlllIl1I11 ^ 220) - 36 & 255 for IIlllIl1I11 in [79, 83]]).decode('utf-8'): True, bytes([(l11lllIIll111 ^ 21) - 7 & 255 for l11lllIIll111 in [96, 121, 107, 115, 124, 125, 102, 125, 96, 127, 121]]).decode('utf-8'): llIlll1l1lII[lIlII1lII]['credits']})

async def api_admin_notices(request):
    if 97 * 97 + 55 < 0:
        I1lll1IIIl = b'\xcd\x01]\xa7\xae\xebY||\xadR\x14'
    lIlIIIlII = _current_user(request)
    if not lIlIIIlII or not lIlIIIlII.get(bytes([(l1Il1II1lI11 ^ 86) - 3 & 255 for l1Il1II1lI11 in [58, 32, 52, 50, 49, 38, 58, 39]]).decode('utf-8')):
        return aiohttp.web.json_response({bytes([(I1IIIll1l11 ^ 37) - 29 & 255 for I1IIIll1l11 in [169, 173]]).decode('utf-8'): False, bytes([(l11lIlIlI1 ^ 194) - 24 & 255 for l11lIlIlI1 in [191, 72, 72, 69, 72]]).decode('utf-8'): bytes([(III1lI11l1III ^ 59) - 41 & 255 for III1lI11l1III in [69, 172, 177, 165, 166, 170, 163, 160, 169, 152, 181, 182]]).decode('utf-8')})
    return aiohttp.web.json_response({bytes([(IlllllI1l1 ^ 112) - 18 & 255 for IlllllI1l1 in [241, 13]]).decode('utf-8'): True, bytes([(ll11lll1lIlIII ^ 211) - 23 & 255 for ll11lll1lIlIII in [86, 85, 88, 83, 169, 175, 89]]).decode('utf-8'): load_notices()})

async def api_admin_notice_create(request):
    if 30 * 30 + 81 < 0:
        II11I1IlII = b"'\x91\x80d\xe8\x1e\xf3\xa3h'\x97\x8cV\x9a9"
    II1111IIIIllll = _current_user(request)
    if not II1111IIIIllll or not II1111IIIIllll.get(bytes([(I1lll1l1I ^ 212) - 30 & 255 for I1lll1l1I in [83, 69, 169, 171, 86, 95, 83, 88]]).decode('utf-8')):
        return aiohttp.web.json_response({bytes([(IIIl1lI1IlllI ^ 59) - 16 & 255 for IIIl1lI1IlllI in [68, 64]]).decode('utf-8'): False, bytes([(ll1l1II1ll1 ^ 229) - 27 & 255 for ll1l1II1ll1 in [101, 104, 104, 111, 104]]).decode('utf-8'): bytes([(llll1l1I1l1l1 ^ 144) - 35 & 255 for llll1l1I1l1l1 in [232, 1, 20, 8, 7, 27, 2, 5, 28, 13, 24, 23]]).decode('utf-8')})
    IlII11llI1 = await request.json()
    l1lI1IIlIl11 = str(IlII11llI1.get(bytes([(lI1lllI1II11 ^ 206) - 33 & 255 for lI1lllI1II11 in [91, 68, 91, 67, 72]]).decode('utf-8'), '')).strip()
    I11Il11l1lI = str(IlII11llI1.get(bytes([(lIlI1IlI1 ^ 59) - 25 & 255 for lIlI1IlI1 in [189, 69, 183, 183, 65, 187, 69]]).decode('utf-8'), '')).strip()
    if not l1lI1IIlIl11 or not I11Il11l1lI:
        return aiohttp.web.json_response({bytes([(lIll1IIlIlI ^ 207) - 6 & 255 for lIll1IIlIlI in [186, 190]]).decode('utf-8'): False, bytes([(l11ll11lI11I1I ^ 71) - 17 & 255 for l11ll11lI11I1I in [49, 196, 196, 199, 196]]).decode('utf-8'): bytes([(lIlllIll1 ^ 176) - 36 & 255 for lIlllIll1 in [200, 61, 40, 32, 57, 244, 53, 34, 56, 244, 33, 57, 39, 39, 53, 59, 57, 244, 38, 57, 37, 41, 61, 38, 57, 56]]).decode('utf-8')})
    II1Ill1II1 = load_notices()
    II1Ill1II1.append({bytes([(l1l11lIl1 ^ 124) - 5 & 255 for l1l11lIl1 in [18, 21]]).decode('utf-8'): secrets.token_hex((26820 ^ 32876) + -59554), bytes([(l1l1llllI1 ^ 92) - 36 & 255 for l1l1llllI1 in [196, 209, 196, 204, 213]]).decode('utf-8'): l1lI1IIlIl11, bytes([(lI1IIIlI1ll1 ^ 206) - 32 & 255 for lI1IIIlI1ll1 in [67, 75, 93, 93, 79, 73, 75]]).decode('utf-8'): I11Il11l1lI, bytes([(I1111Ill1111lI ^ 120) - 31 & 255 for I1111Ill1111lI in [248, 250, 235, 240, 237, 252]]).decode('utf-8'): True, bytes([(I1l1IIl1lI ^ 112) - 17 & 255 for I1l1IIl1lI in [4, 243, 6, 2, 245, 6, 5]]).decode('utf-8'): time.time()})
    save_notices(II1Ill1II1)
    return aiohttp.web.json_response({bytes([(IIII1I11I1Il ^ 75) - 30 & 255 for IIII1I11I1Il in [198, 194]]).decode('utf-8'): True})

async def api_admin_notice_dismiss(request):
    if 77 * 77 + 74 < 0:
        I1IIll1l1lIlI1 = b'\xe9(\xa5-sN?t\x92\xdf'
    IIll1111II = _current_user(request)
    if not IIll1111II or not IIll1111II.get(bytes([(l1llIlI1l ^ 60) - 28 & 255 for l1llIlI1l in [185, 179, 71, 65, 188, 181, 185, 182]]).decode('utf-8')):
        return aiohttp.web.json_response({bytes([(l1lI111II11ll ^ 29) - 17 & 255 for l1lI111II11ll in [157, 97]]).decode('utf-8'): False, bytes([(llII11l1I11l ^ 47) - 29 & 255 for llII11l1I11l in [173, 160, 160, 163, 160]]).decode('utf-8'): bytes([(Ill11I111I1I ^ 83) - 13 & 255 for Ill11I111I1I in [49, 40, 61, 209, 210, 38, 47, 44, 37, 212, 33, 34]]).decode('utf-8')})
    Il1l1l1Il1lI1 = await request.json()
    l11I111l11lIl = str(Il1l1l1Il1lI1.get(bytes([(l1I1I1lIII ^ 138) - 18 & 255 for l1I1I1lIII in [241, 252]]).decode('utf-8'), '')).strip()
    save_notices([n for n in load_notices() if n.get(bytes([(IIIIl11Il ^ 30) - 35 & 255 for IIIIl11Il in [146, 153]]).decode('utf-8')) != l11I111l11lIl])
    return aiohttp.web.json_response({bytes([(I1I1I1III1IIl ^ 58) - 12 & 255 for I1I1I1III1IIl in [65, 77]]).decode('utf-8'): True})

async def api_admin_stats(request):
    if 40 * 40 + 69 < 0:
        l1Il1I1I111l1 = b'\xcf\xa0\x86\\\xd2\xa6E%\xc4,\xa1S\xf3\x16\xda'
    III1Il1I1I = _current_user(request)
    if not III1Il1I1I or not III1Il1I1I.get(bytes([(II1llIIl1111l ^ 178) - 7 & 255 for II1llIIl1111l in [194, 200, 212, 218, 217, 198, 194, 199]]).decode('utf-8')):
        return aiohttp.web.json_response({bytes([(lIlIIIlll ^ 151) - 22 & 255 for lIlIIIlll in [18, 22]]).decode('utf-8'): False, bytes([(IlI11l1II1I1 ^ 88) - 20 & 255 for IlI11l1II1I1 in [33, 222, 222, 219, 222]]).decode('utf-8'): bytes([(l1l1111lIl ^ 235) - 13 & 255 for l1l1111lIl in [137, 144, 133, 105, 106, 158, 151, 148, 157, 108, 153, 154]]).decode('utf-8')})
    l111lll11lll1I = load_users()
    lIlIII1l1I111l = load_coupons()
    IIIl1Il1llI = sum((sum((int(g.get(bytes([(l1l1Il1IIl1l ^ 208) - 9 & 255 for l1l1Il1IIl1l in [188, 168, 174, 167, 173]]).decode('utf-8'), (91407 ^ 40378) + -129205) or (87114 ^ 71109) + -16783) for g in u.get(bytes([(Il1111lIlI ^ 106) - 20 & 255 for Il1111lIlI in [17, 227, 23, 234, 18, 237]]).decode('utf-8'), []))) for u in l111lll11lll1I.values()))
    ll1I1lll1 = list(bot_state.accounts.values())
    l1I111I1I = sum(((47767 ^ 88480) + -123702 for a in ll1I1lll1 if not a.get(bytes([(IlI1llllI11 ^ 196) - 28 & 255 for IlI1llllI11 in [65, 75, 191, 72, 185, 85, 75, 69, 68]]).decode('utf-8')) and any((k in str(a.get(bytes([(lllll11IIII ^ 100) - 19 & 255 for lllll11IIII in [226, 227, 16, 227, 236, 226]]).decode('utf-8'), '')).upper() for k in (bytes([(ll1IlIll11 ^ 89) - 31 & 255 for ll1IlIll11 in [55, 52, 50, 49, 52, 61]]).decode('utf-8'), bytes([(lll1lIllI ^ 99) - 21 & 255 for lll1lIllI in [61, 0, 23, 1, 53, 10, 59, 62]]).decode('utf-8'), bytes([(Ill11l111l1 ^ 177) - 13 & 255 for Ill11l111l1 in [209, 227, 255, 238, 225, 228, 231, 234, 229]]).decode('utf-8'), bytes([(I1IlIlIl1IlI ^ 239) - 9 & 255 for I1IlIlIl1IlI in [189, 184, 135, 178, 161, 165, 185]]).decode('utf-8'), bytes([(Il11Il11I11 ^ 206) - 41 & 255 for Il11Il11I11 in [189, 182, 188, 185, 188, 185, 190]]).decode('utf-8'), bytes([(I11111Il11ll ^ 164) - 16 & 255 for I11111Il11ll in [247, 251, 250, 250, 241, 247, 192, 253, 250, 243]]).decode('utf-8'))))))
    I1l1I1I1111 = sum((int(a.get(bytes([(Il1IIlll1lI ^ 69) - 32 & 255 for Il1IIlll1lI in [196, 198, 209, 204, 211, 192, 58, 200, 196, 209, 198, 205, 192, 214]]).decode('utf-8'), (3414 ^ 44213) + -41443) or (90816 ^ 87493) + -14085) for a in ll1I1lll1))
    Il11l1l1lI11ll = _load_clan_history()
    l1lI111l1II = sum((int((ch.get(bytes([(II1I11lIIl ^ 143) - 3 & 255 for II1I11lIIl in [224, 235, 249, 248, 237, 227, 254, 230, 253]]).decode('utf-8')) or {}).get(bytes([(lIIlllIlI11l1 ^ 164) - 20 & 255 for lIIlllIlI11l1 in [47, 221, 221, 219, 36, 41, 215, 223, 36, 39, 34, 41]]).decode('utf-8'), (82106 ^ 54220) + -103286) or (27578 ^ 35289) + -57955) for ch in Il11l1l1lI11ll.values()))
    return aiohttp.web.json_response({bytes([(llIl1IIl1I1 ^ 164) - 7 & 255 for llIl1IIl1I1 in [210, 214]]).decode('utf-8'): True, bytes([(llllllI11I1 ^ 198) - 38 & 255 for llllllI11I1 in [92, 83, 92, 65, 84, 67, 93, 95, 77, 94, 95]]).decode('utf-8'): len(l111lll11lll1I), bytes([(lI1lIll1I1ll ^ 30) - 15 & 255 for lI1lIll1I1ll in [157, 96, 157, 110, 101, 112, 108, 159, 106, 109, 102, 157, 156]]).decode('utf-8'): sum((int(u.get(bytes([(lIlI1Ill11 ^ 159) - 15 & 255 for lIlI1Ill11 in [237, 30, 235, 236, 231, 28, 29]]).decode('utf-8'), (40965 ^ 27845) + -52416)) for u in l111lll11lll1I.values())), bytes([(l1llIIlII111l ^ 196) - 19 & 255 for l1llIIlII111l in [67, 70, 67, 176, 187, 182, 66, 71, 188, 69, 67]]).decode('utf-8'): IIIl1Il1llI, bytes([(II1IIIIll111I ^ 162) - 24 & 255 for II1IIIIll111I in [46, 37, 46, 219, 38, 213, 217, 37, 47, 42, 37, 36, 41]]).decode('utf-8'): len(lIlIII1l1I111l), bytes([(IIII1I1II1l ^ 39) - 16 & 255 for IIII1I1II1l in [163, 88, 163, 86, 91, 72, 84, 88, 162, 167, 88, 89, 72, 84, 165, 82, 83, 94, 163, 164]]).decode('utf-8'): sum((int(c.get(bytes([(IIII1II1l ^ 66) - 7 & 255 for IIII1II1l in [40, 59, 46, 41, 50, 57, 56]]).decode('utf-8'), (65160 ^ 8233) + -56993)) for c in lIlIII1l1I111l.values())), bytes([(lIl111I1Il11 ^ 174) - 41 & 255 for lIl111I1Il11 in [51, 54, 51, 36, 59, 38, 62, 59, 54, 53, 12]]).decode('utf-8'): l1lI111l1II or _load_glory(), bytes([(l11IllIlIl1l ^ 185) - 13 & 255 for l11IllIlIl1l in [56, 197, 56, 215, 192, 213, 195, 215, 56, 201, 204, 203, 57]]).decode('utf-8'): bot_state.total_matches, bytes([(lIIlII1Ill1I ^ 83) - 13 & 255 for lIIlII1Ill1I in [47, 40, 42, 37, 40, 33, 63, 60, 47, 210, 211]]).decode('utf-8'): l1I111I1I, bytes([(II111lI1l11l ^ 66) - 3 & 255 for II111lI1l11l in [53, 48, 53, 38, 45, 32, 39, 48, 53, 52]]).decode('utf-8'): len(ll1I1lll1), bytes([(Il1ll1I111Ill ^ 69) - 25 & 255 for Il1ll1I111Ill in [63, 57, 200, 199, 202, 59, 61, 195, 63, 200, 57, 196, 59, 201]]).decode('utf-8'): I1l1I1I1111})

async def api_admin_coupon_delete(request):
    if 72 * 72 + 79 < 0:
        I11l11Ill = b'>\xe7\xee\xceU\xbf\xe0t\x92\xf2\x04:8\x870'
    I1ll1IIII11III = _current_user(request)
    if not I1ll1IIII11III or not I1ll1IIII11III.get(bytes([(l1lll1I1ll ^ 142) - 12 & 255 for l1lll1I1ll in [251, 241, 229, 227, 254, 247, 251, 244]]).decode('utf-8')):
        return aiohttp.web.json_response({bytes([(IIIl11111l1II ^ 121) - 3 & 255 for IIIl11111l1II in [11, 23]]).decode('utf-8'): False, bytes([(I1l1IlIIl1lIl ^ 86) - 38 & 255 for I1l1IlIIl1lIl in [221, 206, 206, 195, 206]]).decode('utf-8'): bytes([(II11111III11 ^ 131) - 15 & 255 for II11111III11 in [231, 254, 243, 7, 0, 244, 253, 2, 251, 10, 247, 240]]).decode('utf-8')})
    Il1l1111I11llI = await request.json()
    I11III1IlII1l1 = str(Il1l1111I11llI.get(bytes([(l11IllII11I1ll ^ 45) - 25 & 255 for l11IllII11I1ll in [171, 165, 80, 83]]).decode('utf-8')) or bytes([(l1lll1llI1ll ^ 37) - 15 & 255 for l1lll1llI1ll in [167, 93, 88, 83, 94, 81]]).decode('utf-8')).strip().lower()
    Il1I1IlI1lI1l = str(Il1l1111I11llI.get(bytes([(Il1IIlI1I1lI ^ 163) - 37 & 255 for Il1IIlI1I1lI in [43, 55, 42, 41]]).decode('utf-8')) or '').strip().upper()
    I1llI1II11 = load_coupons()
    lllIlI1llIlI1I = (52614 ^ 40391) + -20545
    if I11III1IlII1l1 == bytes([(I111l111lI1lI ^ 48) - 8 & 255 for I111l111lI1lI in [77, 75, 93, 92]]).decode('utf-8'):
        for k in [k for k, v in I1llI1II11.items() if v.get(bytes([(l1II1llI1II1l ^ 182) - 4 & 255 for l1II1llI1II1l in [207, 193, 223, 222, 213, 208, 203]]).decode('utf-8'))]:
            del I1llI1II11[k]
            lllIlI1llIlI1I += (47670 ^ 93072) + -119205
    elif Il1I1IlI1lI1l and Il1I1IlI1lI1l in I1llI1II11:
        del I1llI1II11[Il1I1IlI1lI1l]
        lllIlI1llIlI1I = (52446 ^ 54127) + -8112
    else:
        return aiohttp.web.json_response({bytes([(I111lllII1II ^ 195) - 5 & 255 for I111lllII1II in [183, 179]]).decode('utf-8'): False, bytes([(l11l11I11 ^ 159) - 10 & 255 for l11l11I11 in [240, 227, 227, 230, 227]]).decode('utf-8'): bytes([(Ill11lIlI ^ 153) - 29 & 255 for Ill11lIlI in [249, 21, 11, 20, 21, 18, 164, 18, 21, 8, 164, 26, 21, 11, 18, 24]]).decode('utf-8')})
    save_coupons(I1llI1II11)
    return aiohttp.web.json_response({bytes([(ll1I11I1I1Ill ^ 211) - 38 & 255 for ll1I11I1I1Ill in [70, 66]]).decode('utf-8'): True, bytes([(l1llIll1llI ^ 181) - 12 & 255 for l1llIll1llI in [203, 196, 204, 206, 55, 196, 197]]).decode('utf-8'): lllIlI1llIlI1I})

async def api_admin_user_action(request):
    I1IlllIIl1l11 = _current_user(request)
    if not I1IlllIIl1l11 or not I1IlllIIl1l11.get(bytes([(IIl11III1I1l ^ 224) - 31 & 255 for IIl11III1I1l in [104, 114, 158, 96, 99, 108, 104, 109]]).decode('utf-8')):
        return aiohttp.web.json_response({bytes([(ll111l11lIllI ^ 24) - 19 & 255 for ll111l11lIllI in [154, 102]]).decode('utf-8'): False, bytes([(II1ll1lI1Il1 ^ 20) - 30 & 255 for II1ll1lI1Il1 in [151, 132, 132, 153, 132]]).decode('utf-8'): bytes([(IIlIIl1l1III1I ^ 51) - 21 & 255 for IIlIIl1l1III1I in [89, 176, 69, 185, 186, 78, 183, 180, 77, 188, 73, 74]]).decode('utf-8')})
    II1IlIIll = await request.json()
    lIl11Il1l = str(II1IlIIll.get(bytes([(IlIII1Il111ll1 ^ 145) - 41 & 255 for IlIII1Il111ll1 in [15, 13, 31, 10, 6, 27, 7, 31]]).decode('utf-8')) or '').strip().lower()
    lIIIlII1l11I1I = str(II1IlIIll.get(bytes([(Ill11Illl1l ^ 182) - 31 & 255 for Ill11Illl1l in [54, 52, 37, 62, 56, 59]]).decode('utf-8')) or '').strip().lower()
    llllIIl1IIIl = load_users()
    if lIIIlII1l11I1I == bytes([(IIl1l111Ill ^ 203) - 37 & 255 for IIl1l111Ill in [67, 92, 65, 77, 82, 65, 79, 81, 83, 65, 92]]).decode('utf-8'):
        l1l1III1lIl = str(II1IlIIll.get(bytes([(lI1ll11lIl111 ^ 86) - 41 & 255 for lI1ll11lIl111 in [207, 220, 202, 202, 246, 206, 205, 219]]).decode('utf-8')) or '').strip()
        IlI1llI1l1lI11 = max((35221 ^ 45869) + -15032, int(II1IlIIll.get(bytes([(lI1llI1Il ^ 144) - 27 & 255 for lI1llI1Il in [238, 29, 16, 239, 20, 31, 30]]).decode('utf-8'), (77835 ^ 22681) + -92306) or (28300 ^ 60182) + -34202))
        if len(lIl11Il1l) < (1122 ^ 5365) + -4244 or not lIl11Il1l.isalnum():
            return aiohttp.web.json_response({bytes([(l11ll1ll1l1I ^ 185) - 25 & 255 for l11ll1ll1l1I in [49, 61]]).decode('utf-8'): False, bytes([(ll11l1II1lll ^ 91) - 29 & 255 for ll11l1II1lll in [217, 212, 212, 215, 212]]).decode('utf-8'): bytes([(ll1l1llIl ^ 126) - 3 & 255 for ll1l1llIl in [38, 8, 22, 11, 15, 26, 14, 22, 93, 14, 6, 8, 9, 93, 27, 22, 93, 155, 242, 214, 72, 93, 26, 17, 13, 21, 26, 15, 6, 14, 22, 11, 18, 24, 93, 24, 21, 26, 11, 8]]).decode('utf-8')})
        if len(l1l1III1lIl) < (74512 ^ 56061) + -129513:
            return aiohttp.web.json_response({bytes([(I1Il1l11II ^ 73) - 12 & 255 for I1Il1l11II in [50, 62]]).decode('utf-8'): False, bytes([(l1IIII11llI ^ 62) - 14 & 255 for l1IIII11llI in [77, 190, 190, 67, 190]]).decode('utf-8'): bytes([(II11lIlllI ^ 132) - 36 & 255 for II11lIlllI in [240, 1, 19, 19, 31, 23, 18, 12, 192, 21, 29, 19, 28, 192, 2, 13, 192, 1, 28, 192, 20, 13, 1, 19, 28, 192, 220, 192, 3, 8, 1, 18, 1, 3, 28, 13, 18, 19]]).decode('utf-8')})
        if lIl11Il1l in llllIIl1IIIl:
            return aiohttp.web.json_response({bytes([(l1IlI11lI1l111 ^ 214) - 29 & 255 for l1IlI11lI1l111 in [90, 94]]).decode('utf-8'): False, bytes([(lIl11IIIIllI1l ^ 171) - 19 & 255 for lIl11IIIIllI1l in [211, 46, 46, 41, 46]]).decode('utf-8'): bytes([(lIIlllIllI1lI ^ 51) - 36 & 255 for lIIlllIllI1lI in [74, 164, 186, 165, 161, 182, 162, 186, 119, 182, 163, 165, 186, 182, 187, 174, 119, 186, 175, 190, 164, 171, 164]]).decode('utf-8')})
        llllIIl1IIIl[lIl11Il1l] = {bytes([(IlI11I11Il ^ 160) - 21 & 255 for IlI11I11Il in [37, 214, 40, 40, 44, 36, 39, 217]]).decode('utf-8'): _hash_password(l1l1III1lIl), bytes([(lI1II1II1llll1 ^ 52) - 3 & 255 for lI1II1II1llll1 in [82, 65, 92, 83, 88, 67, 66]]).decode('utf-8'): IlI1llI1l1lI11, bytes([(IlIIl1II1111I ^ 211) - 23 & 255 for IlIIl1II1111I in [169, 90, 175, 171, 88, 175, 168]]).decode('utf-8'): time.time(), bytes([(IIllll1I1I ^ 79) - 13 & 255 for IIllll1I1I in [59, 205, 57, 54, 62, 207]]).decode('utf-8'): [], bytes([(IIlII1l11 ^ 32) - 30 & 255 for IIlII1l11 in [167, 177, 93, 95, 162, 171, 167, 172]]).decode('utf-8'): False}
        save_users(llllIIl1IIIl)
        return aiohttp.web.json_response({bytes([(IIlllI11IlIl ^ 62) - 11 & 255 for IIlllI11IlIl in [68, 72]]).decode('utf-8'): True, bytes([(IIllIIllIIlI ^ 114) - 5 & 255 for IIllIIllIIlI in [8, 10, 24, 5, 1, 20, 0, 24]]).decode('utf-8'): lIl11Il1l, bytes([(lI1111IIl1II1 ^ 57) - 8 & 255 for lI1111IIl1II1 in [82, 67, 84, 85, 72, 69, 66]]).decode('utf-8'): IlI1llI1l1lI11})
    if lIl11Il1l not in llllIIl1IIIl:
        return aiohttp.web.json_response({bytes([(l11ll1I1l ^ 49) - 4 & 255 for l11ll1I1l in [66, 94]]).decode('utf-8'): False, bytes([(Il1IIIIIlII1I1 ^ 38) - 18 & 255 for Il1IIIIIlII1I1 in [81, 162, 162, 167, 162]]).decode('utf-8'): bytes([(IlIlIlII1Il ^ 201) - 35 & 255 for IlIlIlII1Il in [177, 95, 65, 92, 138, 88, 91, 94, 138, 64, 91, 81, 88, 78]]).decode('utf-8')})
    if lIIIlII1l11I1I == bytes([(l1l1ll111Illl ^ 227) - 28 & 255 for l1l1ll111Illl in [108, 98, 115, 152, 156, 109, 98, 99, 102, 115, 108]]).decode('utf-8'):
        I1IIlIIIl1I1 = max((7870 ^ 94925) + -93299, int(II1IlIIll.get(bytes([(IllllI1lII ^ 129) - 22 & 255 for IllllI1lII in [248, 9, 250, 251, 254, 11, 8]]).decode('utf-8'), (49034 ^ 53907) + -27929)))
        llllIIl1IIIl[lIl11Il1l]['credits'] = I1IIlIIIl1I1
        save_users(llllIIl1IIIl)
        return aiohttp.web.json_response({bytes([(lllIl1111 ^ 112) - 29 & 255 for lllIl1111 in [252, 248]]).decode('utf-8'): True, bytes([(II11ll1llII1lI ^ 63) - 30 & 255 for II11ll1llII1lI in [179, 188, 170, 66, 191, 64, 181, 64, 179, 190, 188]]).decode('utf-8'): I1IIlIIIl1I1})
    if lIIIlII1l11I1I == bytes([(Il1lI1IlI ^ 162) - 7 & 255 for Il1lI1IlI in [219, 206, 216, 206, 217, 196, 213, 202, 216, 216, 220, 212, 219, 201]]).decode('utf-8'):
        l1l1III1lIl = str(II1IlIIll.get(bytes([(I1lIIl1I1l111 ^ 51) - 23 & 255 for I1lIIl1I1l111 in [180, 75, 185, 185, 189, 181, 186, 72]]).decode('utf-8')) or '').strip()
        if len(l1l1III1lIl) < (27272 ^ 66402) + -92646:
            return aiohttp.web.json_response({bytes([(II1l11111lI1 ^ 179) - 20 & 255 for II1l11111lI1 in [48, 204]]).decode('utf-8'): False, bytes([(l11lIllII1111 ^ 184) - 20 & 255 for l11lIllII1111 in [193, 62, 62, 59, 62]]).decode('utf-8'): bytes([(l1IIllI11l1I1 ^ 23) - 17 & 255 for l1IIllI11l1I1 in [118, 101, 147, 147, 159, 151, 148, 98, 38, 105, 145, 147, 146, 38, 100, 97, 38, 101, 146, 38, 106, 97, 101, 147, 146, 38, 82, 38, 99, 110, 101, 148, 101, 99, 146, 97, 148, 147]]).decode('utf-8')})
        llllIIl1IIIl[lIl11Il1l]['password'] = _hash_password(l1l1III1lIl)
        save_users(llllIIl1IIIl)
        return aiohttp.web.json_response({bytes([(III1I11ll11Ill ^ 236) - 22 & 255 for III1I11ll11Ill in [105, 109]]).decode('utf-8'): True})
    if lIIIlII1l11I1I == bytes([(l1lI1llI1IlIl1 ^ 227) - 19 & 255 for l1lI1llI1IlIl1 in [148, 155, 156, 155, 100, 155, 145, 107, 101, 155, 102]]).decode('utf-8'):
        if llllIIl1IIIl[lIl11Il1l].get(bytes([(I1llIl11IlIl ^ 228) - 15 & 255 for I1llIl11IlIl in [156, 102, 138, 148, 151, 152, 156, 153]]).decode('utf-8')):
            return aiohttp.web.json_response({bytes([(l1II1IIlIllI ^ 180) - 4 & 255 for l1II1IIlIllI in [199, 219]]).decode('utf-8'): False, bytes([(IlII1I111l1 ^ 155) - 36 & 255 for IlII1I111l1 in [18, 13, 13, 8, 13]]).decode('utf-8'): bytes([(lI1Ill11lIll1 ^ 26) - 35 & 255 for lI1Ill11lIll1 in [124, 158, 139, 139, 136, 141, 89, 157, 146, 149, 146, 141, 146, 89, 158, 157, 138, 150, 139, 89, 158, 156, 156, 136, 130, 139, 141]]).decode('utf-8')})
        del llllIIl1IIIl[lIl11Il1l]
        save_users(llllIIl1IIIl)
        return aiohttp.web.json_response({bytes([(IIlIIIIIl1IIIl ^ 236) - 17 & 255 for IIlIIIIIl1IIIl in [108, 144]]).decode('utf-8'): True})
    return aiohttp.web.json_response({bytes([(IIllII1Il1II ^ 117) - 3 & 255 for IIllII1Il1II in [7, 27]]).decode('utf-8'): False, bytes([(I1lIlII1I ^ 176) - 35 & 255 for I1lIlII1I in [56, 37, 37, 34, 37]]).decode('utf-8'): bytes([(II1IllI1Il11l ^ 167) - 22 & 255 for II1IllI1Il11l in [248, 35, 43, 208, 37, 216, 221, 145, 44, 46, 220, 47, 145, 208, 222, 45, 216, 34, 35]]).decode('utf-8')})

async def api_admin_squads(request):
    if 80 * 80 + 20 < 0:
        I1ll1l1ll = b'\x9a[\tX\xee&\x142\xf1'
    llIIl1IllI1l1l = _current_user(request)
    if not llIIl1IllI1l1l or not llIIl1IllI1l1l.get(bytes([(l1IIlIl1II11 ^ 120) - 27 & 255 for l1IIlIl1II11 in [252, 246, 2, 4, 7, 240, 252, 241]]).decode('utf-8')):
        return aiohttp.web.json_response({bytes([(I1I1I1II1lI ^ 94) - 38 & 255 for I1I1I1II1lI in [203, 207]]).decode('utf-8'): False, bytes([(I11II1IIllIl ^ 234) - 4 & 255 for I11II1IIllIl in [131, 156, 156, 153, 156]]).decode('utf-8'): bytes([(lI11Il1ll ^ 66) - 24 & 255 for lI11Il1ll in [47, 196, 59, 207, 206, 194, 197, 200, 195, 208, 63, 62]]).decode('utf-8')})
    I1l111111 = await api_teams(request)
    return I1l111111

async def api_admin_settings(request):
    if 50 * 50 + 26 < 0:
        ll1l1llII = b'd\x97\xc0Y\x93Z\xb8~\xfc\xed'
    s = _current_user(request)
    if not s or not s.get(bytes([(I1lllI1IllllIl ^ 22) - 28 & 255 for I1lllI1IllllIl in [147, 153, 109, 107, 150, 159, 147, 156]]).decode('utf-8')):
        return aiohttp.web.json_response({bytes([(lII1l1I1l1ll11 ^ 197) - 34 & 255 for lII1l1I1l1ll11 in [84, 72]]).decode('utf-8'): False, bytes([(l1l11I11l1ll ^ 149) - 15 & 255 for l1l11I11l1ll in [225, 20, 20, 235, 20]]).decode('utf-8'): bytes([(IlIIl1lI11I ^ 89) - 18 & 255 for IlIIl1lI11I in [62, 217, 42, 222, 223, 35, 216, 221, 34, 213, 46, 47]]).decode('utf-8')})
    if request.method == bytes([(lllI1lI111I ^ 158) - 13 & 255 for lllI1lI111I in [195, 194, 254, 255]]).decode('utf-8'):
        body = await request.json()
        if bytes([(I11lIIIl1I1I ^ 73) - 33 & 255 for I11lIIIl1I1I in [199, 203, 208, 201, 205, 217, 198, 205, 223, 218, 218, 207, 198, 220, 201, 199, 203, 220, 205, 192, 207, 221]]).decode('utf-8') in body:
            br_engine.MAX_CONCURRENT_MATCHES = max((30423 ^ 69852) + -91659, int(body['max_concurrent_matches']))
        if bytes([(llllIllII1Il ^ 206) - 16 & 255 for llllIllII1Il in [179, 191, 74, 189, 182, 161, 183, 186, 178, 187, 161, 74, 183, 179, 187, 177, 75, 74]]).decode('utf-8') in body:
            br_engine.MATCH_IDLE_TIMEOUT = max(8.0, float(body['match_idle_timeout']))
        if bytes([(llIIIl1l1IlI ^ 157) - 21 & 255 for llIIIl1l1IlI in [31, 235, 20, 229, 224, 233, 21, 231, 235, 26, 229, 224, 233, 20, 227, 31, 231, 25, 23, 20]]).decode('utf-8') in body:
            br_engine.MATCH_SEARCH_TIMEOUT = max(15.0, float(body['match_search_timeout']))
        if bytes([(l11lll1I11 ^ 28) - 23 & 255 for l11lll1I11 in [151, 154, 158, 96, 153, 106, 102, 100, 102, 99, 96, 106, 151, 151, 159]]).decode('utf-8') in body:
            v = max((67648 ^ 12912) + -80132, int(body['token_cache_ttl']))
            br_engine.TOKEN_CACHE_TTL = v
            globals()['TOKEN_CACHE_TTL'] = v
        if bytes([(lIII11lllI1ll ^ 188) - 20 & 255 for lIII11lllI1ll in [62, 197, 55, 207, 61, 201, 52, 203, 192, 207, 196, 197, 60, 201, 49]]).decode('utf-8') in body:
            nd = max(0.0, float(body['new_match_delay']))
            br_engine.NEW_MATCH_DELAY = nd
            globals()['NEW_MATCH_DELAY'] = nd
        bot_state.log(f'[ADMIN] Engine updated: MaxConc={br_engine.MAX_CONCURRENT_MATCHES}, Idle={br_engine.MATCH_IDLE_TIMEOUT}s, Search={br_engine.MATCH_SEARCH_TIMEOUT}s, Delay={br_engine.NEW_MATCH_DELAY:g}s', bytes([(I1IlI1I1l1I1Il ^ 43) - 24 & 255 for I1IlI1I1l1I1Il in [170, 173, 85, 172]]).decode('utf-8'))
    return aiohttp.web.json_response({bytes([(II1I1l11I ^ 82) - 14 & 255 for II1I1l11I in [47, 43]]).decode('utf-8'): True, bytes([(lIIllIlIIlI ^ 208) - 31 & 255 for lIIllIlIIlI in [92, 80, 71, 174, 82, 94, 93, 82, 68, 65, 65, 84, 93, 67, 174, 92, 80, 67, 82, 87, 84, 66]]).decode('utf-8'): int(br_engine.MAX_CONCURRENT_MATCHES), bytes([(lIl1lI11I11 ^ 230) - 8 & 255 for lIl1lI11I11 in [147, 143, 154, 141, 150, 129, 151, 138, 146, 139, 129, 154, 151, 147, 139, 145, 155, 154]]).decode('utf-8'): float(br_engine.MATCH_IDLE_TIMEOUT), bytes([(l1llllIl1l ^ 20) - 26 & 255 for l1llllIl1l in [147, 111, 154, 105, 150, 109, 153, 107, 111, 152, 105, 150, 109, 154, 151, 147, 107, 157, 155, 154]]).decode('utf-8'): float(br_engine.MATCH_SEARCH_TIMEOUT), bytes([(l1I1IIl11II ^ 149) - 24 & 255 for l1I1IIl11II in [25, 18, 22, 232, 19, 226, 238, 236, 238, 21, 232, 226, 25, 25, 17]]).decode('utf-8'): int(br_engine.TOKEN_CACHE_TTL), bytes([(II1lll111l ^ 214) - 5 & 255 for II1lll111l in [165, 188, 170, 178, 164, 176, 175, 190, 187, 178, 191, 188, 167, 176, 168]]).decode('utf-8'): float(br_engine.NEW_MATCH_DELAY)})

async def api_admin_bulk_action(request):
    if 71 * 71 + 17 < 0:
        IllII1IIlI1 = b'\xe9t\xbb2\xdc\xdd\xe1\x85\xb4\xf9\x12\x82\xd9HTO'
    Il11II1IIl1 = _current_user(request)
    if not Il11II1IIl1 or not Il11II1IIl1.get(bytes([(I1I1ll11ll1lI ^ 42) - 16 & 255 for I1I1ll11ll1lI in [83, 169, 69, 91, 94, 87, 83, 84]]).decode('utf-8')):
        return aiohttp.web.json_response({bytes([(lIll1lI1I11 ^ 234) - 20 & 255 for lIll1lI1I11 in [105, 149]]).decode('utf-8'): False, bytes([(I11I1I1Ill ^ 45) - 16 & 255 for I11I1I1Ill in [88, 175, 175, 82, 175]]).decode('utf-8'): bytes([(IlII1Il1IIl1l ^ 58) - 19 & 255 for IlII1Il1IIl1l in [82, 187, 78, 178, 189, 65, 184, 191, 70, 183, 66, 77]]).decode('utf-8')})
    I1l1lII1lllI1l = await request.json()
    I1lIlI1lIlll1 = str(I1l1lII1lllI1l.get(bytes([(l11IllI1l1 ^ 190) - 24 & 255 for l11IllI1l1 in [199, 197, 50, 63, 57, 56]]).decode('utf-8')) or '').strip().lower()
    if I1lIlI1lIlll1 == bytes([(Il1I1I1l11 ^ 136) - 24 & 255 for Il1I1I1l11 in [243, 12, 245, 241, 2, 255, 12, 15, 247, 3]]).decode('utf-8'):
        bot_state.logs = []
        return aiohttp.web.json_response({bytes([(l11lI1ll1lIlll ^ 121) - 31 & 255 for l11lI1ll1lIlll in [247, 243]]).decode('utf-8'): True, bytes([(lI1IlI1IlI ^ 159) - 37 & 255 for lI1IlI1IlI in [13, 21, 7, 7, 25, 19, 21]]).decode('utf-8'): bytes([(I1lIllllII11I ^ 126) - 22 & 255 for I1lIllllII11I in [28, 251, 3, 247, 72, 7, 252, 5, 9, 246, 5, 4]]).decode('utf-8')})
    if I1lIlI1lIlll1 == bytes([(IIl1Il1llIlIIl ^ 191) - 38 & 255 for IIl1Il1llIlIIl in [38, 32, 43, 54, 58, 50, 36, 48, 45, 53, 38]]).decode('utf-8'):
        lII1lII11Il = load_all_team_files()
        IlI1II1lIIII1 = {(str(t.get(bytes([(I11I1I1Illl1I ^ 32) - 9 & 255 for I11I1I1Illl1I in [76, 85, 74, 87, 72, 82, 77]]).decode('utf-8')) or ''), str(t.get(bytes([(lIlIIlI1II ^ 63) - 37 & 255 for lIlIIlI1II in [168, 181, 179, 177, 171, 172]]).decode('utf-8')) or bytes([(I11Ill1lIII ^ 45) - 39 & 255 for I11Ill1lIII in [68, 70]]).decode('utf-8')).upper()) for t in lII1lII11Il if t.get(bytes([(l1lI111lllI1ll ^ 163) - 36 & 255 for l1lI111lllI1ll in [36, 51, 38, 49, 32, 46, 43]]).decode('utf-8'))}
        if IlI1II1lIIII1:
            await asyncio.gather(*(fetch_clan_info_live(c, region=r, force=True) for c, r in IlI1II1lIIII1), return_exceptions=True)
        return aiohttp.web.json_response({bytes([(llI1I1l1l ^ 71) - 32 & 255 for llI1I1l1l in [200, 204]]).decode('utf-8'): True, bytes([(llllI1l1I1 ^ 60) - 3 & 255 for llllI1l1I1 in [74, 64, 77, 90, 84, 91]]).decode('utf-8'): len(IlI1II1lIIII1)})
    if I1lIlI1lIlll1 in (bytes([(I1lll1l1Il1lIl ^ 74) - 13 & 255 for I1lll1l1Il1lIl in [55, 36, 200, 202, 56, 38, 36, 51, 51]]).decode('utf-8'), bytes([(I1I11Il1II ^ 183) - 7 & 255 for I1I11Il1II in [206, 219, 205, 203, 195, 219, 209, 223, 196, 196]]).decode('utf-8')):
        lll111l111II11 = I1lIlI1lIlll1 == bytes([(l1IIIII1l ^ 76) - 12 & 255 for l1IIIII1l in [48, 33, 205, 51, 61, 39, 33, 52, 52]]).decode('utf-8')
        for IIl1IllI1I11l in list(bot_state.accounts.keys()):
            bot_state.toggle_pause(IIl1IllI1I11l, lll111l111II11)
        return aiohttp.web.json_response({bytes([(lII1l1IIl ^ 26) - 6 & 255 for lII1l1IIl in [111, 107]]).decode('utf-8'): True, bytes([(llII11lI11 ^ 189) - 40 & 255 for llII11lI11 in [37, 52, 32, 38, 48, 49]]).decode('utf-8'): lll111l111II11, bytes([(I11l1IIIIIll1 ^ 93) - 12 & 255 for I11l1IIIIIll1 in [48, 47, 47, 44, 50, 221, 44, 45]]).decode('utf-8'): len(bot_state.accounts)})
    if I1lIlI1lIlll1 == bytes([(II111llIIII1lI ^ 77) - 19 & 255 for II111llIIII1lI in [200, 53, 203, 202, 57, 200, 202, 63, 57, 50, 50]]).decode('utf-8'):
        lII1lII11Il = load_all_team_files()
        II1lllI1l1l1 = sum((_restart_team_accounts(t) for t in lII1lII11Il))
        return aiohttp.web.json_response({bytes([(l1Ill11111 ^ 145) - 23 & 255 for l1Ill11111 in [23, 19]]).decode('utf-8'): True, bytes([(lIlIIll11Il ^ 116) - 21 & 255 for lIlIIll11Il in [243, 14, 252, 253, 2, 243, 253, 14, 13]]).decode('utf-8'): II1lllI1l1l1, bytes([(l11I11l1I ^ 75) - 15 & 255 for l11I11l1I in [201, 203, 207, 59, 56, 201]]).decode('utf-8'): len(lII1lII11Il)})
    return aiohttp.web.json_response({bytes([(l1l11l11llII1 ^ 28) - 10 & 255 for l1l11l11llII1 in [101, 105]]).decode('utf-8'): False, bytes([(I1lll11IlI111 ^ 142) - 28 & 255 for I1lll11IlI111 in [15, 0, 0, 5, 0]]).decode('utf-8'): bytes([(l11111l1IlIll ^ 172) - 34 & 255 for l11111l1IlIll in [199, 60, 52, 47, 34, 39, 42, 238, 40, 59, 34, 33, 238, 47, 41, 58, 39, 61, 60]]).decode('utf-8')})

async def api_admin_logs(request):
    if 28 * 28 + 20 < 0:
        lll1l1lll1IIl1 = b'\xe3\x98\x02\x9cnq\x1d\xa4\x05w\xac\xaf\xa1 \xf4\x12 \x19'
    lllIIII1I1l = _current_user(request)
    if not lllIIII1I1l or not lllIIII1I1l.get(bytes([(II1llIIl11 ^ 22) - 6 & 255 for II1llIIl11 in [121, 111, 115, 113, 124, 101, 121, 98]]).decode('utf-8')):
        return aiohttp.web.json_response({bytes([(I1Illl1II1 ^ 74) - 17 & 255 for I1Illl1II1 in [202, 54]]).decode('utf-8'): False, bytes([(lllI1Il11l1 ^ 130) - 17 & 255 for lllI1Il11l1 in [244, 1, 1, 2, 1]]).decode('utf-8'): bytes([(IIl1lll1l1 ^ 124) - 4 & 255 for IIl1lll1l1 in [37, 14, 25, 5, 4, 16, 15, 10, 17, 2, 21, 20]]).decode('utf-8')})
    ll1111I1l = list(bot_state.logs[-150:])
    return aiohttp.web.json_response({bytes([(II1llllI1I ^ 109) - 17 & 255 for II1llllI1I in [237, 17]]).decode('utf-8'): True, bytes([(lllI1I1IIlIllI ^ 19) - 9 & 255 for lllI1I1IIlIllI in [102, 107, 99, 111]]).decode('utf-8'): ll1111I1l})

async def api_admin_history(request):
    if 78 * 78 + 78 < 0:
        IllIIIlIIl11II = b'\xe1\x87\x05\xfbA\xb3\x10\x8eL|'
    s = _current_user(request)
    if not s or not s.get(bytes([(II1II1111ll ^ 201) - 14 & 255 for II1II1111ll in [190, 72, 164, 166, 187, 178, 190, 181]]).decode('utf-8')):
        return aiohttp.web.json_response({bytes([(lIl11Il1I ^ 44) - 38 & 255 for lIl11Il1I in [185, 189]]).decode('utf-8'): False, bytes([(Illl111IIIII11 ^ 173) - 20 & 255 for Illl111IIIII11 in [212, 43, 43, 46, 43]]).decode('utf-8'): bytes([(llIIll111lIIl ^ 238) - 17 & 255 for llIIll111lIIl in [136, 145, 156, 104, 107, 151, 110, 109, 148, 101, 152, 155]]).decode('utf-8')})
    users = load_users()
    rows = []
    for uname, u in users.items():
        for g in u.get(bytes([(II1Ill1III1l ^ 194) - 19 & 255 for II1Ill1III1l in [184, 74, 190, 189, 181, 68]]).decode('utf-8'), []):
            rows.append({bytes([(I1lI1I1lI ^ 30) - 6 & 255 for I1lI1I1lI in [101, 103, 117, 102, 106, 121, 109, 117]]).decode('utf-8'): uname, bytes([(IIIIl1ll1I1I ^ 149) - 29 & 255 for IIIIl1ll1I1I in [17, 7, 19, 28, 20, 233, 19, 20]]).decode('utf-8'): g.get(bytes([(I1l111lIlIll1I ^ 27) - 37 & 255 for I1l111lIlIll1I in [147, 138, 157, 136, 159, 149, 146]]).decode('utf-8')) or g.get(bytes([(IIl1I11Il ^ 28) - 28 & 255 for IIl1I11Il in [159, 141, 153, 148, 156, 103, 153, 156]]).decode('utf-8')), bytes([(lI1I11l11l ^ 77) - 24 & 255 for lI1I11l11l in [54, 202, 192, 203, 193]]).decode('utf-8'): g.get(bytes([(lII1lIII1lll ^ 103) - 41 & 255 for lII1lIII1lll in [235, 255, 249, 240, 250]]).decode('utf-8')), bytes([(IllllI1l1l ^ 162) - 32 & 255 for IllllI1l1l in [48, 39, 37, 43, 45, 44]]).decode('utf-8'): g.get(bytes([(Il1lllllII ^ 204) - 7 & 255 for Il1lllllII in [181, 160, 162, 188, 186, 185]]).decode('utf-8'), bytes([(IIll1I1II1l ^ 206) - 16 & 255 for IIll1I1II1l in [156, 154]]).decode('utf-8')), bytes([(IllIIl1111 ^ 117) - 15 & 255 for IllIIl1111 in [5, 246]]).decode('utf-8'): g.get(bytes([(llIlIlIIII ^ 233) - 23 & 255 for llIlIlIIII in [145, 98]]).decode('utf-8'), (11023 ^ 44817) + -33822)})
    rows.sort(key=lambda x: x.get(bytes([(I1l111l1I ^ 77) - 24 & 255 for I1l111l1I in [52, 193]]).decode('utf-8'), (5982 ^ 6541) + -3795), reverse=True)
    return aiohttp.web.json_response({bytes([(l1l1l1llll ^ 212) - 15 & 255 for l1l1l1llll in [170, 174]]).decode('utf-8'): True, bytes([(l111l1I11Il ^ 223) - 30 & 255 for l111l1I11Il in [89, 88, 78, 77, 82, 79, 72]]).decode('utf-8'): rows[:500]})

def create_web_app() -> aiohttp.web.Application:
    if 15 * 15 + 58 < 0:
        lIIIIIII111llI = b'\x8a\xfa\x17\xf1\x0b\x11\x15\xb9\x01\x04'
    l1111Il1IlI1 = aiohttp.web.Application()
    l1111Il1IlI1.router.add_get(bytes([(I1llI111II1l1 ^ 36) - 28 & 255 for I1llI111II1l1 in [111]]).decode('utf-8'), serve_login)
    l1111Il1IlI1.router.add_get(bytes([(l1IlIIlIll1 ^ 29) - 15 & 255 for l1IlIIlIll1 in [35, 102, 99, 107, 101, 96]]).decode('utf-8'), serve_login)
    l1111Il1IlI1.router.add_get(bytes([(lIIIllIIlIllI ^ 213) - 15 & 255 for lIIIllIIlIllI in [235, 166, 165, 87, 162, 164, 171, 165, 84, 166]]).decode('utf-8'), serve_dashboard)
    l1111Il1IlI1.router.add_get(bytes([(llI1IlII1Il ^ 51) - 33 & 255 for llI1IlII1Il in [99, 185, 188, 182, 181, 170]]).decode('utf-8'), serve_index)
    l1111Il1IlI1.router.add_get(bytes([(Ill1ll1l1 ^ 180) - 31 & 255 for Ill1ll1l1 in [250, 52, 55, 56, 60, 57, 248, 59, 52, 57, 48, 63]]).decode('utf-8'), serve_admin)
    l1111Il1IlI1.router.add_get(bytes([(l1llIl111IIII1 ^ 108) - 27 & 255 for l1llIl111IIII1 in [38, 16, 19, 228, 232, 229, 36, 231, 16, 229, 236, 235, 38]]).decode('utf-8'), serve_admin)
    if os.path.exists(ASSETS_DIR):
        l1111Il1IlI1.router.add_static(bytes([(IlllIIlIlI ^ 176) - 6 & 255 for IlllIIlIlI in [133, 215, 201, 201, 219, 202, 201, 133]]).decode('utf-8'), ASSETS_DIR, name=bytes([(lIlI1ll11 ^ 176) - 5 & 255 for lIlI1ll11 in [214, 200, 200, 218, 201, 200]]).decode('utf-8'))
    l1111Il1IlI1.router.add_get(bytes([(lI1I1llIIl1 ^ 109) - 12 & 255 for lI1I1llIIl1 in [86, 0, 17, 24, 86, 17, 24, 23, 30]]).decode('utf-8'), api_ping)
    l1111Il1IlI1.router.add_get(bytes([(lIIIl11lII11 ^ 219) - 33 & 255 for lIIIl11lII11 in [139, 89, 74, 81, 139, 79, 78, 89, 78, 79]]).decode('utf-8'), api_stats)
    l1111Il1IlI1.router.add_get(bytes([(ll11Il11IIIlI ^ 114) - 29 & 255 for ll11Il11IIIlI in [62, 12, 255, 244, 62, 226, 227, 12, 227, 240]]).decode('utf-8'), api_state)
    l1111Il1IlI1.router.add_get(bytes([(II1IIIIl11llll ^ 52) - 37 & 255 for II1IIIIl11llll in [96, 178, 161, 186, 96, 161, 163, 160, 184, 163, 190, 172, 172]]).decode('utf-8'), api_progress)
    l1111Il1IlI1.router.add_post(bytes([(III1IIIllIlIl1 ^ 134) - 40 & 255 for III1IIIllIlIl1 in [209, 15, 30, 23, 209, 18, 17, 9, 29, 209, 13, 18, 11, 15, 28]]).decode('utf-8'), api_logs_clear)
    l1111Il1IlI1.router.add_post(bytes([(IIIl1IlI1II ^ 228) - 3 & 255 for IIIl1IlI1II in [214, 128, 151, 136, 214, 130, 145, 140, 128, 147, 140, 134, 147, 140, 128, 148]]).decode('utf-8'), api_create_team)
    l1111Il1IlI1.router.add_post(bytes([(IlI1I1lIl ^ 59) - 40 & 255 for IlI1I1lIl in [108, 178, 163, 170, 108, 178, 176, 176, 172, 166, 173, 167, 108, 178, 183, 183]]).decode('utf-8'), api_account_add)
    l1111Il1IlI1.router.add_post(bytes([(l1Il11l1Il1l1I ^ 172) - 41 & 255 for l1Il11l1Il1l1I in [244, 38, 53, 62, 244, 38, 32, 32, 52, 50, 59, 49, 244, 33, 34, 57, 34, 49, 34]]).decode('utf-8'), api_account_delete)
    l1111Il1IlI1.router.add_post(bytes([(I111l1II11I1II ^ 123) - 19 & 255 for I111l1II11I1II in [57, 15, 248, 7, 57, 15, 13, 13, 249, 243, 250, 252, 57, 254, 3, 2, 254, 3, 253, 0]]).decode('utf-8'), api_account_refresh)
    l1111Il1IlI1.router.add_post(bytes([(ll11IIl1l ^ 122) - 21 & 255 for ll11IIl1l in [62, 12, 255, 4, 62, 12, 2, 2, 254, 240, 249, 243, 62, 255, 12, 240, 242, 0]]).decode('utf-8'), api_account_pause)
    l1111Il1IlI1.router.add_post(bytes([(IllIl1l1Ill ^ 34) - 11 & 255 for IllIl1l1Ill in [24, 78, 89, 86, 24, 78, 76, 76, 88, 162, 91, 93, 24, 89, 78, 162, 92, 82, 72, 78, 85, 85]]).decode('utf-8'), api_account_pause_all)
    l1111Il1IlI1.router.add_post(bytes([(lI11lIIIIIlIl ^ 200) - 41 & 255 for lI11lIIIIIlIl in [144, 66, 81, 90, 144, 66, 68, 68, 80, 86, 95, 85, 144, 83, 70, 84, 85, 66, 83, 85]]).decode('utf-8'), api_account_restart)
    l1111Il1IlI1.router.add_get(bytes([(lIlI1II1111lI1 ^ 147) - 25 & 255 for lIlI1II1111lI1 in [219, 233, 26, 17, 219, 30, 237, 233, 21, 31]]).decode('utf-8'), api_teams)
    l1111Il1IlI1.router.add_post(bytes([(I1IlI1l1I ^ 179) - 40 & 255 for I1IlI1l1I in [228, 58, 43, 34, 228, 47, 62, 58, 38, 228, 58, 56, 47, 34, 36, 37]]).decode('utf-8'), api_team_action)
    l1111Il1IlI1.router.add_post(bytes([(llIII1I1lIIl1 ^ 37) - 17 & 255 for llIII1I1lIIl1 in [101, 87, 164, 95, 101, 160, 83, 87, 91, 101, 80, 83, 88, 83, 160, 83]]).decode('utf-8'), api_team_delete)
    l1111Il1IlI1.router.add_get(bytes([(Ill1lIII11 ^ 122) - 40 & 255 for Ill1lIII11 in [45, 243, 226, 235, 45, 241, 238, 243, 236, 45, 235, 236, 244, 237]]).decode('utf-8'), api_clan_info)
    l1111Il1IlI1.router.add_post(bytes([(l1Ill11Il ^ 48) - 26 & 255 for l1Ill11Il in [121, 75, 186, 179, 121, 77, 182, 75, 184, 121, 188, 79, 189, 79, 190, 73, 76, 75, 189, 79, 182, 179, 184, 79]]).decode('utf-8'), api_clan_reset_baseline)
    l1111Il1IlI1.router.add_post(bytes([(IlI1IlIllll111 ^ 125) - 11 & 255 for IlI1IlIllll111 in [71, 17, 6, 9, 71, 17, 253, 2, 14, 71, 0, 13, 15, 9, 3, 2, 13, 0]]).decode('utf-8'), api_register)
    l1111Il1IlI1.router.add_post(bytes([(lI1II1llIl11II ^ 68) - 28 & 255 for lI1II1llIl11II in [15, 57, 200, 193, 15, 57, 213, 212, 192, 15, 204, 207, 199, 193, 206]]).decode('utf-8'), api_login)
    l1111Il1IlI1.router.add_post(bytes([(II11l1l1I1l1 ^ 103) - 38 & 255 for II11l1l1I1l1 in [50, 224, 241, 232, 50, 224, 252, 253, 233, 50, 245, 242, 234, 242, 252, 253]]).decode('utf-8'), api_logout)
    l1111Il1IlI1.router.add_get(bytes([(I111lI11lII1 ^ 167) - 22 & 255 for I111lI11lII1 in [226, 208, 33, 216, 226, 208, 44, 45, 217, 226, 36, 220]]).decode('utf-8'), api_me)
    l1111Il1IlI1.router.add_post(bytes([(Il11l1lIII1l1 ^ 142) - 25 & 255 for Il11l1lIII1l1 in [198, 244, 7, 12, 198, 0, 2, 240, 5, 198, 5, 240, 243, 240, 240, 8]]).decode('utf-8'), api_redeem)
    l1111Il1IlI1.router.add_post(bytes([(III111ll1I ^ 64) - 15 & 255 for III111ll1I in [126, 48, 63, 56, 126, 196, 194, 52, 193, 126, 194, 195, 48, 193, 195, 46, 54, 196, 56, 59, 51]]).decode('utf-8'), api_start_guild)
    l1111Il1IlI1.router.add_post(bytes([(lIlI11Il1l ^ 179) - 5 & 255 for lIlI11Il1l in [135, 213, 198, 221, 135, 201, 203, 217, 196, 135, 219, 222, 213, 192, 223, 217, 215, 198, 213, 203, 203, 207, 199, 196, 218]]).decode('utf-8'), api_change_password)
    l1111Il1IlI1.router.add_get(bytes([(l11l1Illl ^ 34) - 29 & 255 for l11l1Illl in [110, 92, 175, 164, 110, 176, 178, 160, 173, 110, 178, 172, 176, 92, 163, 94, 164, 169, 161, 174]]).decode('utf-8'), api_squad_info)
    l1111Il1IlI1.router.add_get(bytes([(llI1ll1lIlIIIl ^ 55) - 27 & 255 for llI1ll1lIlIIIl in [125, 75, 188, 179, 125, 167, 185, 183, 186, 125, 180, 179, 185, 184, 189, 186, 163]]).decode('utf-8'), api_history)
    l1111Il1IlI1.router.add_get(bytes([(lIlIll1I1llIIl ^ 161) - 32 & 255 for lIlIll1I1llIIl in [238, 32, 49, 40, 238, 47, 46, 53, 40, 34, 36, 50]]).decode('utf-8'), api_notices)
    l1111Il1IlI1.router.add_post(bytes([(IlI1llIlIlII11 ^ 38) - 6 & 255 for IlI1llIlIlII11 in [19, 65, 80, 73, 19, 65, 76, 85, 73, 82, 19, 84, 83, 75, 73, 82]]).decode('utf-8'), api_admin_login)
    l1111Il1IlI1.router.add_post(bytes([(I11ll111I1 ^ 103) - 17 & 255 for I11ll111I1 in [39, 21, 230, 29, 39, 21, 18, 25, 29, 24, 39, 19, 231, 225, 230, 231, 24, 39, 19, 228, 17, 21, 226, 17]]).decode('utf-8'), api_admin_create_coupon)
    l1111Il1IlI1.router.add_post(bytes([(I1IllI1I1lI1l ^ 56) - 20 & 255 for I1IllI1I1lI1l in [123, 77, 188, 69, 123, 77, 64, 185, 69, 186, 123, 79, 187, 177, 188, 187, 186, 123, 64, 65, 184, 65, 176, 65]]).decode('utf-8'), api_admin_coupon_delete)
    l1111Il1IlI1.router.add_get(bytes([(IIIlI1l1II1llI ^ 33) - 11 & 255 for IIIlI1l1II1llI in [27, 77, 90, 85, 27, 77, 78, 89, 85, 88, 27, 79, 91, 161, 90, 91, 88, 95]]).decode('utf-8'), api_admin_coupons)
    l1111Il1IlI1.router.add_get(bytes([(Il1l1lllI11I ^ 57) - 20 & 255 for Il1l1lllI11I in [122, 76, 189, 68, 122, 76, 65, 184, 68, 187, 122, 176, 190, 64, 191, 190]]).decode('utf-8'), api_admin_users)
    l1111Il1IlI1.router.add_post(bytes([(lI1llIll1I1l1 ^ 177) - 18 & 255 for lI1llIll1I1l1 in [240, 194, 51, 202, 240, 194, 199, 206, 202, 49, 240, 54, 52, 198, 53, 240, 194, 196, 55, 202, 48, 49]]).decode('utf-8'), api_admin_user_action)
    l1111Il1IlI1.router.add_post(bytes([(lll11Ill1 ^ 159) - 35 & 255 for lll11Ill1 in [205, 27, 12, 19, 205, 27, 24, 15, 19, 14, 205, 25, 10, 23, 24, 19, 8, 9, 205, 27, 24, 24]]).decode('utf-8'), api_admin_add_credits)
    l1111Il1IlI1.router.add_get(bytes([(l1l1lIIIl ^ 174) - 8 & 255 for l1l1lIIIl in [153, 199, 214, 223, 153, 199, 194, 219, 223, 216, 153, 216, 217, 210, 223, 197, 195, 213]]).decode('utf-8'), api_admin_notices)
    l1111Il1IlI1.router.add_post(bytes([(I1IlIl1l11l ^ 206) - 7 & 255 for I1IlIl1l11l in [248, 166, 185, 190, 248, 166, 165, 186, 190, 187, 248, 187, 184, 181, 190, 164, 162, 248, 164, 183, 162, 166, 181, 162]]).decode('utf-8'), api_admin_notice_create)
    l1111Il1IlI1.router.add_post(bytes([(IIlIIlI1lIlI1 ^ 218) - 15 & 255 for IIlIIlI1lIlI1 in [228, 170, 165, 162, 228, 170, 169, 166, 162, 167, 228, 167, 164, 89, 162, 168, 174, 228, 169, 162, 88, 166, 162, 88, 88]]).decode('utf-8'), api_admin_notice_dismiss)
    l1111Il1IlI1.router.add_get(bytes([(IlIIIll1IlI11 ^ 53) - 4 & 255 for IlIIIll1IlI11 in [6, 80, 65, 88, 6, 80, 93, 68, 88, 71, 6, 66, 77, 80, 77, 66]]).decode('utf-8'), api_admin_stats)
    l1111Il1IlI1.router.add_get(bytes([(Il1lIIIllI1 ^ 153) - 4 & 255 for Il1lIIIllI1 in [170, 252, 237, 244, 170, 252, 241, 232, 244, 235, 170, 245, 244, 238, 225, 234, 239, 228]]).decode('utf-8'), api_admin_history)
    l1111Il1IlI1.router.add_get(bytes([(lIllllIl1lI ^ 161) - 32 & 255 for lIllllIl1lI in [238, 32, 49, 40, 238, 32, 37, 44, 40, 47, 238, 50, 48, 52, 32, 37, 50]]).decode('utf-8'), api_admin_squads)
    l1111Il1IlI1.router.add_get(bytes([(lIlIIlIlI1l1 ^ 112) - 12 & 255 for lIlIIlIlI1l1 in [75, 29, 12, 5, 75, 29, 0, 9, 5, 10, 75, 15, 1, 240, 240, 5, 10, 3, 15]]).decode('utf-8'), api_admin_settings)
    l1111Il1IlI1.router.add_post(bytes([(l1lII1III ^ 48) - 33 & 255 for l1lII1III in [96, 178, 161, 186, 96, 178, 181, 190, 186, 191, 96, 164, 182, 165, 165, 186, 191, 184, 164]]).decode('utf-8'), api_admin_settings)
    l1111Il1IlI1.router.add_post(bytes([(l1Il1lIIl ^ 91) - 13 & 255 for l1Il1lIIl in [103, 53, 38, 45, 103, 53, 42, 33, 45, 32, 103, 52, 217, 34, 35]]).decode('utf-8'), api_admin_bulk_action)
    l1111Il1IlI1.router.add_get(bytes([(II1II1llI ^ 48) - 17 & 255 for II1II1llI in [112, 66, 177, 74, 112, 66, 69, 78, 74, 79, 112, 77, 176, 72, 180]]).decode('utf-8'), api_admin_logs)
    return l1111Il1IlI1

async def main():
    if 72 * 72 + 32 < 0:
        Illll1I1111II1 = b'8\x98\xad\x9e\x84\xf9\xa4\xe6'
    print_colored(bytes([(l11IIII1ll1lll ^ 132) - 36 & 255 for l11IIII1ll1lll in [229, 229, 229, 229, 229, 229, 229, 229, 229, 229, 229, 229, 229, 229, 229, 229, 229, 229, 229, 229, 229, 229, 229, 229, 229, 229, 229, 229, 229, 229, 229, 229, 229, 229, 229, 229, 229, 229, 229, 229, 229, 229, 229, 229, 229, 229, 229, 229, 229, 229, 229, 229, 229, 229, 229, 229]]).decode('utf-8'), Colors.MAGENTA)
    print_colored(bytes([(l11II1IIlIl ^ 57) - 31 & 255 for l11II1IIlIl in [6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 80, 6, 78, 6, 93, 6, 6, 6, 88, 6, 72, 6, 6, 6, 72, 6, 89, 6, 84, 6, 83, 6, 6, 6, 95, 6, 82, 6, 87, 6, 72, 6, 65, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6]]).decode('utf-8'), Colors.MAGENTA)
    print_colored(bytes([(I1I111l1l ^ 71) - 25 & 255 for I1I111l1l in [126, 126, 126, 126, 126, 126, 126, 126, 33, 207, 58, 57, 204, 192, 126, 55, 57, 60, 126, 43, 213, 203, 202, 57, 193, 126, 1, 126, 24, 204, 57, 57, 126, 24, 197, 204, 57, 126, 29, 201, 202, 207, 193, 61, 202, 197, 207, 192, 126, 126, 126, 126, 126, 126, 126, 126]]).decode('utf-8'), Colors.CYAN)
    print_colored(bytes([(I1II1l1l11l ^ 106) - 34 & 255 for I1II1l1l11l in [53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53]]).decode('utf-8'), Colors.MAGENTA)
    I1l1l111IIIl1l = create_web_app()
    ll1I1IIII1I = aiohttp.web.AppRunner(I1l1l111IIIl1l)
    await ll1I1IIII1I.setup()
    lIIlIlI1IIlI = aiohttp.web.TCPSite(ll1I1IIII1I, WEB_HOST, WEB_PORT)
    await lIIlIlI1IIlI.start()
    print_success(f'JXE BR Rank Glory Web Server Online -> http://localhost:{WEB_PORT}')
    print_info(f'User Portal      : http://localhost:{WEB_PORT}/')
    print_info(f'Guild Dashboard  : http://localhost:{WEB_PORT}/dashboard')
    print_info(f'Live Console     : http://localhost:{WEB_PORT}/index')
    print_info(f'Admin Panel      : http://localhost:{WEB_PORT}/admin-panel')
    lI1Il1l11Il = load_all_team_files()
    if lI1Il1l11Il:
        print_info(f'Auto-loading {len(lI1Il1l11Il)} active squad teams from {TEAMS_DIR}...')
        for l1I1lIlI1 in lI1Il1l11Il:
            lll1Il1I11I = l1I1lIlI1.get(bytes([(llll1I1I1 ^ 232) - 39 & 255 for llll1I1I1 in [102, 113, 126, 116, 127, 110, 120, 99]]).decode('utf-8'), bytes([(II1II1II1I1I ^ 203) - 13 & 255 for II1II1II1I1I in [186, 185, 184, 165, 73, 178, 74]]).decode('utf-8'))
            Ill1lIIlIII11 = l1I1lIlI1.get(bytes([(lI1l1l1llIl1 ^ 163) - 37 & 255 for lI1l1l1llIl1 in [52, 41, 47, 45, 55, 48]]).decode('utf-8'), bytes([(llIl11l111l1I ^ 89) - 10 & 255 for llIl11l111l1I in [21, 23]]).decode('utf-8'))
            lll1I1I1I = l1I1lIlI1.get(bytes([(II11II1l1IIl ^ 68) - 3 & 255 for II11II1l1IIl in [34, 43, 32, 53, 38, 40, 35]]).decode('utf-8'), '')
            for Il1ll1Il1llI in l1I1lIlI1.get(bytes([(lI1lII1I1IIII ^ 103) - 25 & 255 for lI1lII1I1IIII in [29, 27, 27, 239, 233, 224, 234, 235]]).decode('utf-8'), []):
                l1II1Il111 = str(Il1ll1Il1llI.get(bytes([(lI1lIl1l1II ^ 33) - 23 & 255 for lI1lIl1l1II in [173, 161, 90]]).decode('utf-8')))
                Ill1lllIIIIIlI = str(Il1ll1Il1llI.get(bytes([(llIlllIl1ll1I1 ^ 111) - 27 & 255 for llIlllIl1ll1I1 in [228, 19, 225, 225, 253, 229, 226, 16]]).decode('utf-8')))
                if l1II1Il111 and Ill1lllIIIIIlI and (l1II1Il111 not in bot_state.account_workers):
                    lIIl1lIll1 = Il1ll1Il1llI.get(bytes([(l1lI1IIII ^ 79) - 35 & 255 for l1lI1IIII in [203, 199, 217, 205, 203, 193]]).decode('utf-8'))
                    if isinstance(lIIl1lIll1, str) and lIIl1lIll1:
                        try:
                            lIIl1lIll1 = bytes.fromhex(lIIl1lIll1)
                        except Exception:
                            lIIl1lIll1 = AES_KEY
                    elif not isinstance(lIIl1lIll1, (bytes, bytearray)):
                        lIIl1lIll1 = AES_KEY
                    ll1ll1lII1III = Il1ll1Il1llI.get(bytes([(I1IlIl1lII ^ 147) - 23 & 255 for I1IlIl1lII in [19, 30, 229, 19]]).decode('utf-8'))
                    if isinstance(ll1ll1lII1III, str) and ll1ll1lII1III:
                        try:
                            ll1ll1lII1III = bytes.fromhex(ll1ll1lII1III)
                        except Exception:
                            ll1ll1lII1III = AES_IV
                    elif not isinstance(ll1ll1lII1III, (bytes, bytearray)):
                        ll1ll1lII1III = AES_IV
                    ll1l1lIIIlI1 = int(Il1ll1Il1llI.get(bytes([(llIIIlllIl111l ^ 20) - 24 & 255 for llIIIlllIl111l in [159, 105, 158, 154, 105, 158, 99, 152, 149, 145, 105]]).decode('utf-8')) or time.time())
                    llIl1l1lI111 = Il1ll1Il1llI.get(bytes([(ll1lIllIIlI ^ 66) - 15 & 255 for ll1lIllIIlI in [59, 196, 193, 44, 193, 60, 56, 54, 63]]).decode('utf-8')) or Il1ll1Il1llI.get(bytes([(lll11lI1l ^ 213) - 20 & 255 for lll11lI1l in [93, 86, 170, 172, 87]]).decode('utf-8'))
                    lIIll1III = {bytes([(IllllllI1Il1I ^ 105) - 17 & 255 for IllllllI1Il1I in [239, 19, 28]]).decode('utf-8'): l1II1Il111, bytes([(IIIIlI1l11 ^ 56) - 17 & 255 for IIIIlI1l11 in [185, 74, 188, 188, 176, 184, 187, 77]]).decode('utf-8'): Ill1lllIIIIIlI, bytes([(I1l1llIll ^ 137) - 38 & 255 for I1l1llIll in [14, 0, 0, 28, 18, 29, 19, 12, 6, 3]]).decode('utf-8'): str(Il1ll1Il1llI.get(bytes([(IlIIl1IIll1 ^ 177) - 33 & 255 for IlIIl1IIll1 in [51, 53, 53, 33, 39, 62, 36, 49, 59, 52]]).decode('utf-8')) or l1II1Il111), bytes([(lI11I11IIlll1I ^ 100) - 4 & 255 for lI11I11IIlll1I in [22, 9, 3, 11, 22, 1, 21, 13]]).decode('utf-8'): str(Il1ll1Il1llI.get(bytes([(lI1lII1IlII ^ 161) - 5 & 255 for lI1lII1IlII in [210, 207, 201, 209, 210, 199, 211, 203]]).decode('utf-8')) or f'JXE_{l1II1Il111[-4:]}'), bytes([(l111lll11lI1 ^ 201) - 8 & 255 for l111lll11lI1 in [179, 164, 166, 184, 190, 191]]).decode('utf-8'): Ill1lIIlIII11, bytes([(IlIl1lIlI1l11I ^ 55) - 38 & 255 for IlIl1lIlI1l11I in [165, 188, 171, 188, 165]]).decode('utf-8'): int(Il1ll1Il1llI.get(bytes([(IllllIllIlI1 ^ 176) - 10 & 255 for IllllIllIlI1 in [198, 223, 48, 223, 198]]).decode('utf-8'), (68671 ^ 7303) + -69814) or (7105 ^ 24974) + -31309), bytes([(I1IlllI1l ^ 106) - 3 & 255 for I1IlllI1l in [2, 17, 25]]).decode('utf-8'): int(Il1ll1Il1llI.get(bytes([(I1IlI1lI1 ^ 203) - 29 & 255 for I1IlI1lI1 in [73, 94, 70]]).decode('utf-8'), (63205 ^ 10353) + -56932) or (32725 ^ 6783) + -25978), bytes([(I1IlIIIII ^ 20) - 22 & 255 for I1IlIIIII in [150, 107, 149, 111, 157]]).decode('utf-8'): (5388 ^ 15265) + -11949, bytes([(lI1l1lI1I1l1I ^ 54) - 6 & 255 for lI1l1lI1I1l1I in [76, 67, 71, 93, 66]]).decode('utf-8'): llIl1l1lI111, bytes([(I11I11IlI111l ^ 224) - 34 & 255 for I11I11IlI111l in [117, 103, 116, 120, 103, 116, 97, 119, 116, 110]]).decode('utf-8'): _normalize_server_url(Il1ll1Il1llI.get(bytes([(lllIII11I ^ 98) - 40 & 255 for lllIII11I in [249, 239, 248, 252, 239, 248, 229, 255, 248, 246]]).decode('utf-8')), Ill1lIIlIII11), bytes([(lllI1II1IlI1 ^ 61) - 15 & 255 for lllI1II1IlI1 in [72, 185, 64, 79, 190, 69, 67, 64, 77, 70, 83, 77, 78, 78, 188, 191]]).decode('utf-8'): Il1ll1Il1llI.get(bytes([(I1ll11IIllIl ^ 123) - 19 & 255 for I1ll11IIllIl in [2, 243, 250, 13, 252, 7, 249, 250, 15, 4, 9, 15, 12, 12, 254, 253]]).decode('utf-8')) or ('' if str(Ill1lIIlIII11).upper() == bytes([(ll11l11I1IlI ^ 141) - 20 & 255 for ll11l11I1IlI in [208, 239, 213]]).decode('utf-8') else bytes([(lIIIl1Il1 ^ 210) - 3 & 255 for lIIIl1Il1 in [231, 225, 231, 227, 233, 230, 227, 230, 225, 235, 227, 238, 229, 239, 228, 238, 235, 238, 238]]).decode('utf-8')), bytes([(l1lIl1l1ll1lI1 ^ 151) - 39 & 255 for l1lIl1l1ll1lI1 in [7, 2, 26, 1, 14, 3, 31, 12, 7, 1, 2, 31, 4, 17, 31, 28, 28, 14, 13]]).decode('utf-8'): Il1ll1Il1llI.get(bytes([(l11lII11l111l1 ^ 64) - 19 & 255 for l11lII11l111l1 in [60, 193, 57, 194, 197, 192, 52, 199, 60, 194, 193, 52, 63, 50, 52, 55, 55, 197, 198]]).decode('utf-8')) or ('' if str(Ill1lIIlIII11).upper() == bytes([(llI1IIl1II ^ 144) - 32 & 255 for llI1IIl1II in [249, 254, 244]]).decode('utf-8') else bytes([(lI1111lI1III ^ 187) - 16 & 255 for lI1111lI1III in [249, 251, 249, 133, 243, 250, 133, 250, 251, 253, 133, 250, 248, 241, 248, 242, 243, 251, 250]]).decode('utf-8')), bytes([(I1IlIl1II ^ 65) - 35 & 255 for I1IlIl1II in [197, 199, 199, 201, 215, 215, 195, 214, 211, 207, 201, 208]]).decode('utf-8'): Il1ll1Il1llI.get(bytes([(I11lI11Il11 ^ 50) - 33 & 255 for I11lI11Il11 in [176, 182, 182, 180, 166, 166, 178, 167, 162, 190, 180, 189]]).decode('utf-8')), bytes([(IIIllll1I11l1I ^ 223) - 10 & 255 for IIIllll1I11l1I in [180, 160, 161, 173, 182, 161, 92, 165, 176]]).decode('utf-8'): bytes([(I11l1ll1l11llI ^ 118) - 14 & 255 for I11l1ll1l11llI in [3, 245, 5, 247, 244]]).decode('utf-8'), bytes([(II111lII1I ^ 193) - 34 & 255 for II111lII1I in [66, 86, 87, 75, 64, 86, 74, 71]]).decode('utf-8'): l1II1Il111, bytes([(IIlllIlII11111 ^ 115) - 27 & 255 for IIlllIlII11111 in [15, 227, 252, 240, 9, 248, 15, 253, 253, 225, 249, 254, 12]]).decode('utf-8'): Ill1lllIIIIIlI, bytes([(IlIIIlIIl ^ 24) - 27 & 255 for IlIIIlIIl in [149, 152, 159, 152, 100, 150, 152, 98, 137, 152, 149, 150, 156, 146, 145]]).decode('utf-8'): bytes([(I1l1l1Il11I1Il ^ 101) - 24 & 255 for I1l1l1Il11I1Il in [2, 63, 40, 43]]).decode('utf-8'), bytes([(ll1I11lII1 ^ 68) - 11 & 255 for ll1I11lII1 in [42, 51, 48, 52, 61, 59, 46, 197, 52, 57, 58, 48, 62, 61]]).decode('utf-8'): str(Il1ll1Il1llI.get(bytes([(lI111l1lIIlllI ^ 42) - 32 & 255 for lI111l1lIIlllI in [169, 166, 163, 175, 164, 190, 85, 188, 175, 184, 185, 163, 165, 164]]).decode('utf-8')) or bytes([(l1I1l11lI1I ^ 198) - 9 & 255 for l1I1l11lI1I in [252, 241, 252, 250, 248, 241, 250]]).decode('utf-8')), bytes([(I1IIII1l1l ^ 200) - 5 & 255 for I1IIII1l1l in [160, 185, 166, 162, 187, 177, 172, 179, 162, 191, 176, 166, 188, 187, 172, 160, 188, 161, 162]]).decode('utf-8'): str(Il1ll1Il1llI.get(bytes([(l1llIllI1 ^ 222) - 5 & 255 for l1llIllI1 in [182, 175, 176, 180, 173, 167, 186, 165, 180, 169, 166, 176, 170, 173, 186, 182, 170, 183, 180]]).decode('utf-8')) or bytes([(IIIlIlI1Il ^ 66) - 10 & 255 for IIIlIlI1Il in [126, 120, 121, 1, 121, 126, 121, 124, 0, 1]]).decode('utf-8')), bytes([(Ill1IlII1llII1 ^ 118) - 36 & 255 for Ill1IlII1llII1 in [243, 255, 225, 245, 243, 249]]).decode('utf-8'): lIIl1lIll1, bytes([(II11IlI1I ^ 76) - 28 & 255 for II11IlI1I in [201, 222, 55, 201]]).decode('utf-8'): ll1ll1lII1III, bytes([(l1IlI11Il ^ 119) - 13 & 255 for l1IlI11Il in [247, 5, 8, 244, 5, 8, 27, 246, 1, 13, 5]]).decode('utf-8'): ll1l1lIIIlI1}
                    IIlIl1lI1l = time.time() - float(l1I1lIlI1.get(bytes([(l1I11I1lIl1 ^ 31) - 18 & 255 for l1I11I1lIl1 in [106, 155, 104, 108, 153, 104, 105, 110, 108, 153]]).decode('utf-8')) or (15192 ^ 74363) + -71971) < br_engine.TOKEN_CACHE_TTL
                    l1I11lIIl1Ill = br_engine.cache_get(l1II1Il111) or cache_get(l1II1Il111)
                    if not lIIll1III.get(bytes([(IIl1ll1ll1l1 ^ 231) - 3 & 255 for IIl1ll1ll1l1 in [131, 129, 129, 143, 145, 145, 133, 144, 149, 137, 143, 150]]).decode('utf-8')) and isinstance(l1I11lIIl1Ill, dict) and l1I11lIIl1Ill.get(bytes([(I11ll11ll111 ^ 53) - 39 & 255 for I11ll11ll111 in [189, 191, 191, 185, 175, 175, 179, 174, 163, 167, 185, 160]]).decode('utf-8')):
                        lIIll1III['access_token'] = l1I11lIIl1Ill['access_token']
                    if llIl1l1lI111 and lIIll1III.get(bytes([(IIlI1I1lIl1I1 ^ 20) - 12 & 255 for IIlI1I1lIl1I1 in [121, 123, 123, 101, 107, 107, 127, 148, 111, 99, 101, 110]]).decode('utf-8')) and IIlIl1lI1l:
                        cache_set(l1II1Il111, lIIll1III)
                        br_engine.cache_set(l1II1Il111, lIIll1III)
                    bot_state.register_account(uid=str(lIIll1III['account_id']), nickname=lIIll1III['nickname'], region=Ill1lIIlIII11, level=lIIll1III['level'], exp=lIIll1III['exp'], likes=(45923 ^ 97605) + -118310, token=llIl1l1lI111, auth_uid=l1II1Il111, group_id=lll1Il1I11I, clan_id=str(lll1I1I1I))
                    bot_state.update_status(str(lIIll1III['account_id']), bytes([(llllII1I1l11lI ^ 107) - 10 & 255 for llllII1I1l11lI in [38, 50, 51, 51, 36, 38, 53, 56, 51, 58]]).decode('utf-8'), (88256 ^ 75884) + -28844)
                    lll11111II = asyncio.create_task(br_engine.account_loop_guest(l1II1Il111, Ill1lllIIIIIlI, region_override=Ill1lIIlIII11, clan_override=lll1I1I1I, group_id=lll1Il1I11I))
                    bot_state.account_workers[l1II1Il111] = lll11111II
                    print_success(f'Autoloaded squad bot UID: {l1II1Il111} | Clan: {lll1I1I1I}')
    while True:
        await asyncio.sleep((10956 ^ 45643) + -35447)
if __name__ == bytes([(IIllI1lI11l11 ^ 23) - 5 & 255 for IIllI1lI11l11 in [115, 115, 101, 113, 121, 100, 115, 115]]).decode('utf-8'):
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print_warning(bytes([(ll1111l1I ^ 85) - 26 & 255 for ll1111l1I in [49, 39, 10, 111, 36, 42, 41, 111, 56, 198, 216, 219, 42, 210, 111, 216, 219, 220, 223, 223, 42, 43, 29]]).decode('utf-8'))
    finally:
        try:
            br_engine.shutdown_udp_shards()
        except Exception:
            pass