# -*- coding: utf-8 -*-
"""Utility helpers to manage the directory structure for the survival manual."""
from __future__ import annotations

import os
import shutil
from dataclasses import dataclass
from typing import Dict

BASE_DIR = os.path.abspath("H:/xsyu生存手册")


@dataclass(frozen=True)
class Module:
    name: str
    template: str


MODULES = [
    Module(
        name="1 项目概述与声明",
        template=(
            "# 1 项目概述与声明\n\n"
            "说明站点创立背景、核心目标与治理方式。可包含以下小节：\n"
            "- 建站初衷与愿景\n"
            "- 平台目标与核心价值\n"
            "- 更新日志与维护节奏\n"
            "- 贡献者名单与致谢机制\n"
        ),
    ),
    Module(
        name="2 成长规划与心态",
        template=(
            "# 2 成长规划与心态\n\n"
            "帮助同学打好大学阶段的思维与规划基础。建议内容：\n"
            "- 大学心态建立与时间管理\n"
            "- 信息素养与自主学习能力\n"
            "- 目标设定、行动路径与反思案例\n"
        ),
    ),
    Module(
        name="3 学习与课程指南",
        template=(
            "# 3 学习与课程指南\n\n"
            "围绕培养方案、课程选择与备考经验建立结构化指引：\n"
            "- 培养计划与课程地图\n"
            "- 必修/选修/通识课程攻略\n"
            "- 学习资料与复习资源整理\n"
        ),
    ),
    Module(
        name="4 升学与发展路径",
        template=(
            "# 4 升学与发展路径\n\n"
            "聚焦长远发展与职业规划，覆盖多元选择：\n"
            "- 保研、直博与推免准备\n"
            "- 考研策略与复习安排\n"
            "- 出国申请与交流项目\n"
            "- 实习、就业、选调等职业发展\n"
        ),
    ),
    Module(
        name="5 资源与实践分享",
        template=(
            "# 5 资源与实践分享\n\n"
            "沉淀实践经验与资料库，帮助同学快速获取信息：\n"
            "- 学长学姐访谈与经验稿\n"
            "- 竞赛、科研、社团与项目案例\n"
            "- 资料仓库与常用工具索引\n"
            "- 投稿要求与审核流程\n"
        ),
    ),
]


def reset_workspace() -> None:
    """Clean workspace, keeping only root README."""
    for entry in os.listdir(BASE_DIR):
        full_path = os.path.join(BASE_DIR, entry)
        if os.path.isdir(full_path):
            shutil.rmtree(full_path)
        elif entry != "README.md":
            os.remove(full_path)


def create_module_structure() -> Dict[str, str]:
    """Create module directories and write template README.md files."""
    result: Dict[str, str] = {}
    for module in MODULES:
        directory = os.path.join(BASE_DIR, module.name)
        os.makedirs(directory, exist_ok=True)
        readme_path = os.path.join(directory, "README.md")
        with open(readme_path, "w", encoding="utf-8") as fh:
            fh.write(module.template + "\n")
        result[directory] = readme_path
    return result


def main() -> None:
    reset_workspace()
    create_module_structure()


if __name__ == "__main__":
    main()

