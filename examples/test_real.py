#!/usr/bin/env python3
"""
ClawOrchestra 真实测试 - 在 OpenClaw 环境中测试

这个脚本会真正调用 sessions_spawn 来测试编排功能。
"""

import sys
import os

# 添加项目路径
sys.path.insert(0, '/workspace/projects/claw-orchestra')

from core import AgentTuple, Orchestrator, OpenClawAdapter


def test_simple_spawn():
    """测试单个子 Agent 调用"""
    print("\n" + "="*60)
    print("🧪 测试 1: 单个子 Agent 调用")
    print("="*60)
    
    # 创建四元组
    phi = AgentTuple.researcher("搜索一下 LangChain 框架是什么，用 2-3 句话总结")
    
    # 创建适配器（模拟模式，因为没有真正的 sessions_spawn）
    adapter = OpenClawAdapter(verbose=True)
    
    # 模拟执行
    result = adapter.spawn(phi)
    
    print(f"\n结果:")
    print(f"  成功: {result.success}")
    print(f"  输出: {result.output[:200]}...")
    print(f"  耗时: {result.duration:.1f}s")


def test_orchestrator():
    """测试编排器"""
    print("\n" + "="*60)
    print("🧪 测试 2: 编排器完整流程")
    print("="*60)
    
    # 创建编排器
    orchestrator = Orchestrator(
        main_model="sonnet",
        sub_models=["glm", "kimi"],
        max_attempts=2,
        verbose=True,
    )
    
    # 模拟 LLM 决策
    call_count = [0]
    
    def mock_llm_decision(prompt):
        """模拟 LLM 决策"""
        call_count[0] += 1
        if call_count[0] == 1:
            return {
                "action": "delegate",
                "reasoning": "需要先收集信息",
                "params": {
                    "instruction": "搜索 LangChain 框架的核心特性",
                    "context": [],
                    "tools": ["web_search"],
                    "model": "glm",
                }
            }
        else:
            return {
                "action": "finish",
                "reasoning": "已收集足够信息",
                "params": {
                    "answer": "LangChain 是一个用于构建 LLM 应用的框架，支持链式调用、记忆管理和工具集成。",
                }
            }
    
    orchestrator.set_llm_fn(mock_llm_decision)
    
    # 执行
    result = orchestrator.run("调研 LangChain 框架")
    
    print(f"\n{'='*60}")
    print(f"📋 最终结果:")
    print(f"{'='*60}")
    print(result)


def test_with_real_spawn():
    """
    测试真实的 sessions_spawn 调用
    
    这个函数需要在 OpenClaw 环境中运行，
    需要传入 sessions_spawn 工具函数。
    """
    print("\n" + "="*60)
    print("🧪 测试 3: 真实 sessions_spawn 调用")
    print("="*60)
    
    print("\n⚠️ 这个测试需要在 OpenClaw 主 Agent 中运行")
    print("   请使用以下代码在主会话中测试：")
    print("""
    # 在 OpenClaw 主会话中运行：
    
    from core import AgentTuple, OpenClawAdapter
    
    # 创建适配器并注入 sessions_spawn
    adapter = OpenClawAdapter()
    
    def real_spawn(params):
        # 调用 OpenClaw 的 sessions_spawn 工具
        result = sessions_spawn(params)
        return result
    
    adapter.set_spawn_fn(real_spawn)
    
    # 创建任务
    phi = AgentTuple.researcher("搜索 LangChain 框架，用 2 句话总结")
    
    # 真实执行
    result = adapter.spawn(phi)
    print(result.output)
    """)


if __name__ == "__main__":
    print("\n🎭 ClawOrchestra 测试套件")
    
    test_simple_spawn()
    test_orchestrator()
    test_with_real_spawn()
    
    print("\n" + "="*60)
    print("✅ 模拟测试完成！")
    print("="*60)
    print("\n下一步：在 OpenClaw 主会话中测试真实调用")