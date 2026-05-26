<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&height=180&section=header&text=💬%20IT%20知识问答机器人&fontSize=50&fontColor=ffffff&fontAlignY=35" width="100%"/>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/Neo4j-008CC1?style=for-the-badge&logo=neo4j&logoColor=white" alt="Neo4j"/>
  <img src="https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white" alt="HTML5"/>
  <img src="https://img.shields.io/badge/知识图谱-673AB7?style=for-the-badge" alt="知识图谱"/>
</p>

<p align="center">
  <strong>基于知识图谱的 IT 领域智能问答系统</strong>
</p>

---

## 📖 项目简介

本项目构建了一个基于知识图谱（Knowledge Graph）的 IT 领域智能问答机器人。系统通过 Neo4j 图数据库存储 IT 领域知识，利用自然语言处理技术理解用户问题，基于 Cypher 查询语言检索知识图谱并生成准确答案。

## ✨ 功能特性

- 💬 自然语言问题理解与意图识别
- 🕸️ 基于 Neo4j 的知识图谱构建与存储
- 🔍 基于特征词的意图识别
- 📝 基于 Cypher 的问题解析与知识检索
- 🤖 自动答案生成
- 🌐 Web 前端交互界面
- 📊 多轮迭代优化

## 📁 项目结构

```
IT-QA-Chatbot/
├── AI.txt                              # AI 相关数据
├── AI_data/                            # AI 数据资源
├── htmls/                              # Web 前端页面
├── 任务_数据收集/                        # 数据收集与预处理
├── 任务_提取特征词/                      # 特征词提取
├── 任务_搭建知识图谱/                    # 知识图谱构建
├── 任务_搭建问答系统—基于特征词的意图识别/  # 意图识别模块
├── 任务_搭建问答系统—基于cypher的问题解析/  # 问题解析模块
├── 任务_搭建问答系统—基于neo4j的知识检索和答案生成/  # 知识检索与答案生成
├── 任务_总装并实现自动问答/              # 系统集成
├── 任务_迭代优化1—搭建知识图谱/          # 知识图谱优化
├── 任务_迭代优化1—搭建问答系统/          # 问答系统优化
├── 任务_迭代优化2—IT知识问答机器人/      # 二次迭代优化
├── 项目拓展_迭代优化3_数据收集/          # 数据扩展收集
└── 项目拓展_迭代优化3—IT知识问答机器人/  # 三次迭代优化
```

## 🏗️ 系统架构

```
┌─────────────┐     ┌──────────────┐     ┌──────────────┐
│  用户提问    │────▶│  意图识别     │────▶│  问题解析     │
└─────────────┘     └──────────────┘     └──────────────┘
                                                │
                    ┌──────────────┐     ┌──────────────┐
                    │  答案生成     │◀────│  知识检索     │
                    └──────────────┘     └──────────────┘
                           │                   ▲
                           ▼                   │
                    ┌──────────────┐     ┌──────────────┐
                    │  返回答案     │     │  Neo4j 知识库 │
                    └──────────────┘     └──────────────┘
```

## 🚀 快速开始

### 环境要求

- Python >= 3.7
- Neo4j >= 4.0
- 现代浏览器

### 安装依赖

```bash
pip install neo4j jieba flask
```

### 配置 Neo4j

1. 安装并启动 Neo4j 数据库
2. 配置连接信息（修改配置文件中的 URI、用户名、密码）

### 构建知识图谱

```bash
# 按照 任务_搭建知识图谱/ 中的步骤构建知识图谱
python build_knowledge_graph.py
```

### 启动问答系统

```bash
# 运行 任务_总装并实现自动问答/ 中的主程序
python main.py
```

### 访问 Web 界面

打开浏览器访问 `http://localhost:5000`

## 🔄 迭代优化历程

| 阶段 | 内容 |
|------|------|
| V1 | 基础知识图谱搭建 + 简单问答 |
| V2 | 优化知识图谱结构 + 改进问答准确率 |
| V3 | 扩展数据规模 + 完善问答机器人 |

## 📝 核心模块说明

| 模块 | 功能 |
|------|------|
| 数据收集 | 收集整理 IT 领域知识数据 |
| 特征词提取 | 从问题中提取关键特征词 |
| 意图识别 | 基于特征词识别用户提问意图 |
| 问题解析 | 将自然语言转换为 Cypher 查询 |
| 知识检索 | 在 Neo4j 中执行查询获取知识 |
| 答案生成 | 根据检索结果生成自然语言答案 |

---

<p align="center">
  <i>⭐ 基于知识图谱的智能问答，欢迎学习交流！</i>
</p>
