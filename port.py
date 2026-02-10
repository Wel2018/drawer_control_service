import serial
from model import drawer_state
from fastapi import HTTPException

# ======================
# 串口配置
# ======================

# ---------------- version 1 ----------------------------
# 上层柜子打开 40 10 2F 62 00 02 04 00 00 0F A0 F8 DA 
# 上层柜子关闭 40 10 2F 62 00 02 04 FF FF F0 60 B9 5E
# 下层柜子打开 40 10 2F 60 00 02 04 00 00 07 D0 7F 27 
# 下层柜子关闭 40 10 2F 60 00 02 04 FF FF F8 30 3F 7B
# OPEN_1_str = "40 10 2F 62 00 02 04 00 00 0F A0 F8 DA"
# CLOSE_1_str = "40 10 2F 62 00 02 04 FF FF F0 60 B9 5E"
# OPEN_2_str = "40 10 2F 60 00 02 04 00 00 07 D0 7F 27"
# CLOSE_2_str = "40 10 2F 60 00 02 04 FF FF F8 30 3F 7B"
# ---------------- version 1 ----------------------------

# ---------------- version 2 ----------------------------
# 上层电机打开
OPEN_1_str = "40 10 2F 62 00 02 04 00 00 08 34 FB 45"

# 上层电机关闭
CLOSE_1_str = "40 10 2F 62 00 02 04 FF FF F7 CC BB 13"

# 上层电机原点校准
# 40 10 31 8A 00 02 04 00 00 00 00 73 1C

# 下层电机打开
OPEN_2_str = "40 10 2F 60 00 02 04 00 00 08 34 7A 9C"

# 下层电机关闭
CLOSE_2_str = "40 10 2F 60 00 02 04 FF FF F7 CC 3A CA"

# 下层电机原点校准
# 40 10 31 88 00 02 04 00 00 00 00 F2 C5
# ---------------- version 2 ----------------------------

OPEN_1 = [int(el, 16) for el in OPEN_1_str.split()]
CLOSE_1 = [int(el, 16) for el in CLOSE_1_str.split()]
OPEN_2 = [int(el, 16) for el in OPEN_2_str.split()]
CLOSE_2 = [int(el, 16) for el in CLOSE_2_str.split()]

# ======================
# 串口配置
# ======================
SERIAL_PORT = "COM1"        # Linux 示例: "/dev/ttyS0"
BAUDRATE = 115200
FRAME_HEAD = 0x55
FRAME_TAIL = 0xAA


# ======================
# 串口发送函数
# ======================
def send_serial_command_old(drawer_id: int, action: str) -> None:
    address = 0x01 if drawer_id == 1 else 0x02
    command = 0x01 if action == "open" else 0x00

    frame = bytes([
        FRAME_HEAD,
        address,
        command,
        FRAME_TAIL,
    ])

    try:
        with serial.Serial(
            port=SERIAL_PORT,
            baudrate=BAUDRATE,
            timeout=1,
        ) as ser:
            for num in frame:
                # 02X 表示补零到2位、大写16进制；02x 是小写
                print(f"{num:02X}", end=' ')  # 输出：01 0A FF 12 AB CD 
            print("\n")

            print(f"串口参数 port={SERIAL_PORT} baudrate={BAUDRATE}")
            ret = ser.write(frame)
            print(f"串口发送结果 ret={ret}")
    except serial.SerialException as e:
        raise HTTPException(  # noqa: B904
            status_code=500,
            detail=f"串口通信失败: {e}",
        )


def send_serial_command(drawer_id: int, action: str) -> None:  # noqa: C901
    # 状态检查
    if drawer_id not in [1, 2]:
        raise ValueError(f"drawer_id error {drawer_id}")
    if action not in ["open", "close"]:
        raise ValueError(f"action error {action}")
    # 支持手工干预抽屉的开闭状态
    # if drawer_state[drawer_id] == (action == "open"):
    #     print(f"drawer {drawer_id} is already {action}")
    #     return

    if drawer_id == 1:
        if action == "open":
            frame = bytes(OPEN_1)
        elif action == "close":
            frame = bytes(CLOSE_1)
    elif drawer_id == 2:
        if action == "open":
            frame = bytes(OPEN_2)
        elif action == "close":
            frame = bytes(CLOSE_2)

    try:
        with serial.Serial(
            port=SERIAL_PORT,
            baudrate=BAUDRATE,
            timeout=1,
        ) as ser:
            for num in frame:
                # 02X 表示补零到2位、大写16进制；02x 是小写
                print(f"{num:02X}", end=' ')  # 输出：01 0A FF 12 AB CD 
            print("\n")

            print(f"串口参数 port={SERIAL_PORT} baudrate={BAUDRATE}")
            ret = ser.write(frame)
            print(f"串口发送结果 ret={ret}")
    except serial.SerialException as e:
        raise HTTPException(  # noqa: B904
            status_code=500,
            detail=f"串口通信失败: {e}",
        )
