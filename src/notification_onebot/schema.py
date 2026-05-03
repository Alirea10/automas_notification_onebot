from typing import Literal

from mas.plugin_config import PluginField
from pydantic import BaseModel, ConfigDict


class OneBotTarget(BaseModel):
    model_config = ConfigDict(extra="allow")

    name: str = PluginField(default="默认目标", description="名称")
    enabled: bool = PluginField(default=True, description="启用")
    target_type: Literal["private", "group"] = PluginField(
        default="private",
        description="目标类型",
    )
    target_id: int = PluginField(default=0, description="QQ 号或群号")
    message_format: Literal["text", "json"] = PluginField(
        default="text",
        description="消息格式",
    )


class Config(BaseModel):
    model_config = ConfigDict(extra="allow")

    enabled: bool = PluginField(default=True, description="启用 OneBot 通知")
    api_url: str = PluginField(
        default="http://127.0.0.1:5700",
        description="OneBot HTTP API 地址",
    )
    access_token: str = PluginField(
        default="",
        description="Access Token（可留空）",
        format="password",
    )
    targets: list[OneBotTarget] = PluginField(
        default_factory=list,
        description="通知目标列表",
        ui_type="table",
        item_type="object",
    )
