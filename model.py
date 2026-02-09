from enum import IntEnum
import uvicorn
import serial
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Literal


# ======================
# 抽屉状态（软件侧）
# ======================
drawer_state = {
    1: False,
    2: False,
}

class DrawerID(IntEnum):
    drawer1 = 1
    drawer2 = 2

# ======================
# 数据模型（文档可见）
# ======================
class DrawerCommand(BaseModel):
    drawer_id: Literal[1, 2] = Field(
        ...,
        description="抽屉编号：1 表示 1 号抽屉，2 表示 2 号抽屉",
        example=1,
    )
    action: Literal["open", "close"] = Field(
        ...,
        description="控制动作：open 打开抽屉，close 关闭抽屉",
        example="open",
    )


class DrawerResponse(BaseModel):
    success: bool = Field(..., description="指令是否执行成功")
    drawer_id: int = Field(..., description="抽屉编号")
    status: Literal["opened", "closed"] = Field(
        ..., description="当前抽屉状态"
    )
