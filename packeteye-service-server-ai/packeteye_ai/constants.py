CLASSIFICATION_RESULT: dict[int, str] = {
    -1: "UNDEFINED",
    0: "NORMAL",
    1: "Analysis",
    2: "BACKDOOR",
    3: "DOS",
    4: "EXPLOITS",
    5: "FUZZERS",
    6: "GENERIC",
    7: "RECONNAISSANCE",
    8: "SHELLCODE",
    9: "WORMS"
}
CLASSIFICATION_RESULT_REV: dict[str, int] = {
    "UNDEFINED": -1,
    "NORMAL": 0,
    "Analysis": 1,
    "BACKDOOR": 2,
    "DOS": 3,
    "EXPLOITS": 4,
    "FUZZERS": 5,
    "GENERIC": 6,
    "RECONNAISSANCE": 7,
    "SHELLCODE": 8,
    "WORMS": 9
}


X_KEYS_0: list[str] = ["dur", "proto", "service", "state", "Spkts", "Dpkts", "sbytes", "dbytes"]
X_KEYS_1: list[str] = ["sttl", "dttl", "Sload", "Dload", "sloss", "dloss", "Sintpkt", "Dintpkt", "Sjit", "Djit",
    "swin", "stcpb", "dtcpb", "dwin", "tcprtt", "synack", "ackdat", "smeansz", "dmeansz", "trans_depth",
    "res_bdy_len", "ct_srv_src", "ct_state_ttl", "ct_dst_ltm", "ct_src_dport_ltm",
    "ct_dst_sport_ltm", "ct_dst_src_ltm", "is_ftp_login", "ct_ftp_cmd", "ct_flw_http_mthd",
    "ct_src_ ltm", "ct_srv_dst", "is_sm_ips_ports"]
X_COLS: list[str] = [
    'dur', 'proto', 'service', 'state', 'spkts', 'dpkts', 'sbytes', 'dbytes', 'rate',
    'sttl', 'dttl', 'sload', 'dload', 'sloss', 'dloss', 'sinpkt', 'dinpkt', 'sjit', 'djit',
    'swin', 'stcpb', 'dtcpb', 'dwin', 'tcprtt', 'synack', 'ackdat', 'smean', 'dmean', 'trans_depth',
    'response_body_len', 'ct_srv_src', 'ct_state_ttl', 'ct_dst_ltm', 'ct_src_dport_ltm',
    'ct_dst_sport_ltm', 'ct_dst_src_ltm', 'is_ftp_login', 'ct_ftp_cmd', 'ct_flw_http_mthd',
    'ct_src_ltm', 'ct_srv_dst', 'is_sm_ips_ports'
]