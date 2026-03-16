#!/usr/bin/env python3
"""
ClawOrchestra - OpenClaw 原生多智能体编排器

这个模块可以直接在 OpenClaw 会话中使用，
真正调用 sessions_spawn 执行子任务。
"""

import sys
import os

# 添加项目路径
sys.path.insert(0, '/workspace/projects/claw-orchestra')

from core import AgentTuple, Orchestrator, OpenClawAdapter
from router import ContextRouter, ModelRouter, ToolRouter


def create_real_adapter(spawn_fn=None):
    """
    创建真实的 OpenClaw 适配器
    
    Args:
        spawn_fn: sessions_spawn 函数（从主会话传入）
    
    Example:
        >>> # 在 OpenClaw 主会话中
        >>> from claw_orchestra.real import create_real_adapter
        >>> adapter = create_real_adapter(sessions_spawn)
        >>> phi = AgentTuple.researcher("搜索 LangChain")
        >>> result = adapter.spawn(phi)
    """
    adapter = OpenClawAdapter(verbose=True)
    if spawn_fn:
        adapter.set_spawn_fn(spawn_fn)
    return adapter


def create_real_orchestrator(spawn_fn=None, llm_fn=None):
    """
    创建真实的编排器
    
    Args:
        spawn_fn: sessions_spawn 函数
        llm_fn: LLM 决策函数（可选，用于编排器决策）
    
    Example:
        >>> orchestrator = create_real_orchestrator(sessions_spawn)
        >>> result = orchestrator.run("帮我调研 LangChain 框架")
    """
    orchestrator = Orchestrator(
        main_model="sonnet",
        sub_models=["glm", "kimi", "gemini"],
        max_attempts=5,
        verbose=True,
    )
    
    if spawn_fn:
        adapter = OpenClawAdapter(verbose=True)
        adapter.set_spawn_fn(spawn_fn)
        orchestrator.set_adapter(adapter)
    
    if llm_fn:
        orchestrator.set_llm_fn(llm_fn)
    
    return orchestrator


# 便捷函数：快速执行单个任务
def quick_task(
    instruction: str,
    context: list = None,
    model: str = "glm",
    spawn_fn = None,
):
    """
    快速执行单个任务
    
    Example:
        >>> result = quick_task("搜索 LangChain 是什么", spawn_fn=sessions_spawn)
        >>> print(result)
    """
    phi = AgentTuple.researcher(instruction, context=context, model=model)
    adapter = create_real_adapter(spawn_fn)
    result = adapter.spawn(phi)
    return result.output if result.success else f"Error: {result.error}"


# 导出
__all__ = [
    "AgentTuple",
    "Orchestrator", 
    "OpenClawAdapter",
    "ContextRouter",
    "ModelRouter",
    "ToolRouter",
    "create_real_adapter",
    "create_real_orchestrator",
    "quick_task",
]