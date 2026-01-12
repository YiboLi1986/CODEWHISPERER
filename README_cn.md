# CodeWhisperer

**从 GitHub 代码仓库到结构化语义索引的自动化研究流水线**

---

## 0. 一句话目标

 **将任意 GitHub 代码仓库自动转化为「以研究问题为索引、以代码结构为落点」的结构化语义资产** ，

为后续的 **Graph 搜索 / 子图匹配 / 规则发现 / LLM 推理系统** 提供 **可复盘、可计算、可扩展** 的中间表示。

---

## 1. 项目在解决什么问题（宏观视角）

面对一个陌生且复杂的代码仓库，传统方式通常是：

* 人工阅读 README
* 在文件中搜索关键词
* 或直接将代码片段交给 LLM

这些方式存在明显问题：

* 仓库规模大，上下文不可控
* 缺乏结构，无法系统性检索与推理
* LLM 输出不可复盘，难以作为长期资产

本项目的目标 **不是** “让 LLM 看懂代码”，

而是：

> **先把代码仓库转化为结构化、可索引的语义与结构资产，再让 LLM 在受控结构中工作。**

---

## 2. 系统总体思想（Structure-first）

本项目遵循一个明确的设计原则：

> **Structure First, LLM Second**

* 代码结构（文件 / 函数 / 调用 / 代码流）由**确定性程序**生成
* LLM 只在**受约束的结构空间**中做理解、总结与映射
* 所有关键中间结果都以 **JSON / DOT** 等形式落盘，**可复盘、可调试**

---

## 3. 端到端流程（核心 Pipeline）

<pre class="overflow-visible! px-0!" data-start="1000" data-end="1222"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(--spacing(9)+var(--header-height))] @w-xl/main:top-9"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>GitHub</span><span></span><span>Repo</span><span>
   ↓
</span><span>Repo</span><span></span><span>Structure</span><span></span><span>JSON</span><span>（目录结构）
   ↓
</span><span>Flat</span><span></span><span>File</span><span></span><span>Path</span><span></span><span>List</span><span>（扁平文件路径）
   ↓
</span><span>README</span><span> 摘要（</span><span>LLM</span><span>，语义锚点）
   ↓
技术研究问题生成（</span><span>LLM</span><span>，</span><span>JSON</span><span>）
   ↓
问题 → 文件路径 映射（</span><span>JSON</span><span>）
   ↓
问题 → 文件 → </span><span>Code</span><span></span><span>Node</span><span> 映射（结构化）
   ↓
（后续：</span><span>Graph</span><span></span><span>/</span><span> 检索 </span><span>/</span><span> 子图搜索 </span><span>/</span><span> 推理）
</span></span></code></div></div></pre>

最终产物 **不是一段自然语言回答** ，

而是 **可复用的结构化语义资产** 。

---

## 4. 关键设计阶段与动机

### 阶段 1：Repo 结构 → LLM 可理解的输入

* 将嵌套目录结构扁平化为文件路径列表
* 明确约束 LLM：**只能在真实存在的文件中做选择**

意义在于：

* 防止 hallucination
* 降低认知负担
* 将自由生成限制为受控选择

👉 这是一个 **系统级输入约束层** 。

---

### 阶段 2：README → 项目语义抽象（Semantic Anchor）

README 摘要在系统中承担：

* 项目目标的高层语义压缩
* 架构与技术关键词抽象
* 后续问题生成的**唯一全局视角**

设计原则：

* README = 全局语义
* 文件列表 = 局部事实

---

### 阶段 3：技术问题生成（认知中枢）

技术问题生成的目标是：

> **把代码仓库从“代码集合”升级为“研究对象”**

问题具备：

* **分层性** ：架构 / 子系统 / 算法 / 实现
* **可执行性** ：绑定真实文件路径
* **结构化** ：强制 JSON 输出

---

### 阶段 4：问题 → 文件 → Code Node（结构落地）

完成三层对齐：

1. 语义层（Question）
2. 文件层（Repo Path）
3. 结构层（Code / Graph Node）

采用路径后缀匹配策略：

<pre class="overflow-visible! px-0!" data-start="1894" data-end="1945"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(--spacing(9)+var(--header-height))] @w-xl/main:top-9"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>file_parts</span><span> == node_parts[-len(file_parts):]
</span></span></code></div></div></pre>

该设计：

* 不依赖绝对路径
* 抗 repo root 变化
* 保证定位精度

为后续 **Graph 构建 / 子图搜索 / 路径推理 / 规则抽象** 打下基础。

---

## 5. JSON 是系统的“硬契约”

* LLM 输出：JSON **字符串**
* 系统边界：`json.loads()` → JSON **对象**
* 从此进入确定性系统

混淆 string / object 会导致后续 mapping / graph / index 在类型层面崩溃。

---

## 6. 项目定位（非常重要）

这不是一个 LLM 工具，也不是一个代码分析脚本。

这是一个：

> **从代码 → 语义 → 结构 → 推理 的自动化研究引擎**

LLM 是受控组件，

 **结构与数据流才是系统核心** 。

---

## 7. 当前状态与未来方向

### 当前状态

* 核心 pipeline 已完整跑通
* 多个真实仓库已验证
* 中间结构稳定、可复盘

### 可扩展方向

* Graph / 子图匹配
* 路径级相似度计算
* 规则抽象与迁移
* 向量检索 / 图数据库集成

---

## 8. 总结一句话

**这是一个将 GitHub 代码仓库自动转化为「以研究问题为索引、以代码结构为落点」的结构化语义索引系统，为复杂代码理解与推理提供长期可演进的工程基础。**

---

---

# Appendix A：Architecture & Implementation（工程实现细节）

> 本附录用于说明 CodeWhisperer 的工程结构、模块职责与输出产物，
>
> 面向希望深入理解或扩展系统的读者。

---

## A.1 总体工程结构

<pre class="overflow-visible! px-0!" data-start="2727" data-end="3014"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(--spacing(9)+var(--header-height))] @w-xl/main:top-9"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>backend/
├── </span><span>data</span><span>/
│   └── git_repo/              </span><span># 实验用真实仓库</span><span>
├── src/
│   ├── services/
│   │   ├── data_io/
│   │   ├── file_processor/
│   │   ├── git_repo_processor/
│   │   ├── llm/
│   │   ├── prompt/
│   │   └── retrieval/
│   └── output/                </span><span># 所有结构化产物</span><span>
└── tests/
</span></span></code></div></div></pre>

---

## A.2 核心模块说明

### A.2.1 data_io

<pre class="overflow-visible! px-0!" data-start="3055" data-end="3109"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(--spacing(9)+var(--header-height))] @w-xl/main:top-9"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>data_io/
├── file_reader.py
└── file_writer.py
</span></span></code></div></div></pre>

* 统一文件读写接口
* 明确 JSON / 文本边界
* 所有中间产物均通过此层落盘

---

### A.2.2 file_processor（结构化引擎核心）

<pre class="overflow-visible! px-0!" data-start="3202" data-end="3431"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(--spacing(9)+var(--header-height))] @w-xl/main:top-9"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>file_processor/
├── extractor/
│   ├── code_func_finder</span><span>.py</span><span>
│   └── code_edge_extractor</span><span>.py</span><span>
├── parser/
│   └── dot_file_parser</span><span>.py</span><span>
├── </span><span>flow</span><span>/
│   └── code_flow_analyzer</span><span>.py</span><span>
├── readme/
│   └── markdown_processor</span><span>.py</span><span>
└── utils/
</span></span></code></div></div></pre>

职责：

* 函数节点抽取
* 调用 / 依赖边抽取
* dot 图解析
* raw → processed code flow 构建

---

### A.2.3 git_repo_processor

<pre class="overflow-visible! px-0!" data-start="3545" data-end="3593"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(--spacing(9)+var(--header-height))] @w-xl/main:top-9"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>git_repo_processor/
└── git_repo_cloner/
</span></span></code></div></div></pre>

* 仓库克隆
* 可扩展 branch / commit / cache

---

### A.2.4 llm

<pre class="overflow-visible! px-0!" data-start="3657" data-end="3716"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(--spacing(9)+var(--header-height))] @w-xl/main:top-9"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>llm/
├── chatgpt_client.py
└── llm_coder_handler.py
</span></span></code></div></div></pre>

* LLM 调用统一封装
* 支持长输入分段
* Prompt 与模型解耦

---

### A.2.5 prompt

<pre class="overflow-visible! px-0!" data-start="3786" data-end="3837"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(--spacing(9)+var(--header-height))] @w-xl/main:top-9"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>prompt/
├── system_prompt/
└── user_prompt/
</span></span></code></div></div></pre>

* System Prompt：角色与输出约束
* User Prompt：动态注入结构信息
* 支持 Prompt A/B 实验

---

### A.2.6 retrieval

<pre class="overflow-visible! px-0!" data-start="3938" data-end="4083"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(--spacing(9)+var(--header-height))] @w-xl/main:top-9"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>retrieval/
├── readme_summarizer.py
├── technical_question_mapper.py
├── query_with_related_code_builder.py
└── repo_analysis_pipeline.py
</span></span></code></div></div></pre>

* README 语义锚点
* 问题 → 文件映射
* 构建带结构上下文的查询

---

## A.3 输出产物说明（核心资产）

<pre class="overflow-visible! px-0!" data-start="4158" data-end="4341"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(--spacing(9)+var(--header-height))] @w-xl/main:top-9"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>output/
├── codeflow_raw/              </span><span># 原始调用 / 依赖图</span><span>
├── codeflow_processed/        </span><span># 结构化代码流</span><span>
├── function_extraction/       </span><span># 节点 / 边 JSON</span><span>
└── code_graph_data/           </span><span># 图结构数据</span><span>
</span></span></code></div></div></pre>

所有输出均为：

* 可复盘
* 可索引
* 可复用

---

## A.4 测试设计原则

<pre class="overflow-visible! px-0!" data-start="4397" data-end="4472"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(--spacing(9)+var(--header-height))] @w-xl/main:top-9"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>tests/
├── extractor / flow / </span><span>parser</span><span>
├── llm
├── retrieval
└── </span><span>temp</span><span>
</span></span></code></div></div></pre>

* 每一阶段独立测试
* 不重复验证上游逻辑
* 明确 pipeline 分工

---

## A.5 工程哲学

* **generate_and_save_* 命名明确副作用* *
* **JSON 是系统硬契约**
* **Pipeline > 单函数**
* **结构优先于模型**
