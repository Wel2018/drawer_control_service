"""抽屉服务"""
from enum import IntEnum
import uvicorn
import serial
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Literal
from port import SERIAL_PORT, BAUDRATE, FRAME_HEAD, FRAME_TAIL, send_serial_command
from model import drawer_state, DrawerCommand, DrawerResponse, DrawerID


app = FastAPI(
    title="Drawer Control Service", 
    version="1.0.1", 
    description="支持人为干预的抽屉控制服务",
)


# ======================
# 接口定义
# ======================
@app.post(
    "/drawer/control",
    response_model=DrawerResponse,
    summary="控制抽屉开关",
    description="通过串口发送协议帧控制指定抽屉的打开或关闭",
)
def control_drawer(cmd: DrawerCommand):
    send_serial_command(cmd.drawer_id, cmd.action)
    drawer_state[cmd.drawer_id] = (cmd.action == "open")
    return {
        "success": True,
        "drawer_id": cmd.drawer_id,
        "status": "opened" if drawer_state[cmd.drawer_id] else "closed",
    }


@app.get(
    "/drawer/status/{drawer_id}",
    response_model=DrawerResponse,
    summary="查询抽屉状态",
    description="返回指定抽屉的当前软件侧状态",
)
def get_drawer_status(drawer_id: DrawerID):
    return {
        "success": True,
        "drawer_id": drawer_id,
        "status": "opened" if drawer_state[drawer_id] else "closed",
    }


# ======================
# 启动
# ======================
if __name__ == "__main__":
    uvicorn.run(
        app,
        host="0.0.0.0",  # noqa: S104
        port=2448,
        log_level="error",
        access_log=False,
    )
