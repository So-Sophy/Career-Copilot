# Career-Copilot — Development Log

**Version:** v0.1  
**Status:** Initial MVP — Development & Validation  
**Tech Stack:** Python · Streamlit · DeepSeek API · OpenAI SDK

---

## 1. Project Overview

### 产品背景

求职者在分析职位描述（JD）和准备简历时，常常面临几个问题：

- **岗位要求不够清晰**：难以快速识别 JD 中的核心技能、优先要求及隐含的能力重点。
- **难以判断自身匹配程度**：部分经历与岗位相关，但不确定是否真正满足招聘要求。
- **缺乏岗位定向表达能力**：同一段工作经历面对不同 JD，需要突出不同能力，但求职者往往不知道如何调整。
- **跨岗位经验迁移困难**：转行求职者可能具备可迁移能力，却无法用目标岗位熟悉的语言表达。
- **简历缺乏针对性**：相同或相似职位在不同企业中具有不同侧重点，使用同一份简历可能无法充分展示相关经验。

### 产品目标

Career-Copilot 旨在构建一个基于 LLM 的 AI 求职辅助工具，帮助用户理解岗位要求、评估自身能力，并基于真实经历生成更贴近目标岗位的简历表达。

产品的核心价值不只是告诉用户“匹配程度有多高”，而是进一步回答：

**已有的哪些经历能够支持目标岗位的要求？应该如何选择、组织和表达这些经历，才能让招聘方更容易识别候选人的相关能力？**

### 产品功能规划

| 模块 | 功能 | 目标 |
|---|---|---|
| JD Skill Analysis | 岗位技能分析 | 提取核心技能、要求等级及原文证据 |
| Resume–JD Matching | 简历岗位匹配 | 判断候选人是否满足具体岗位要求 |
| Skill Gap Analysis | 技能差距分析 | 区分真实能力差距与简历证据不足 |
| JD-Tailored Resume Optimization | 岗位定向简历优化 | 根据不同 JD 调整已有经历的表达重点 |
| Transferable Skills Reframing | 可迁移能力识别与重构 | 帮助转行求职者将过往经历转化为目标岗位认可的能力表达 |
| Job Recommendation | 岗位推荐 | 根据用户能力、经历和职业目标推荐相关岗位 |

其中，**JD-Tailored Resume Optimization 是长期重点功能**，Transferable Skills Reframing 作为其核心子功能。

产品遵循事实一致性原则：所有经历改写必须基于用户提供的真实信息，不虚构职责、技能、项目成果或量化数据。

---

## 2. MVP Scope

### 当前版本目标

v0.1 优先完成 JD 技能分析，而不是同时开发所有求职功能。

选择 JD 分析作为切入点，是因为后续的技能匹配、差距分析和简历定向优化，都需要先将招聘要求转化为可靠的结构化数据。

### 核心用户流程

1. 用户输入一份 JD。
2. DeepSeek 提取岗位名称和技能要求。
3. 系统将分析结果转换为 JSON。
4. Python 验证数据结构和 Evidence 原文。
5. Streamlit 展示技能名称、类别、要求等级及证据。
6. 对未通过验证的数据进行单独标记。

### 当前范围之外

- 简历解析与岗位匹配
- AI 简历改写
- 跨岗位可迁移能力识别
- Embedding 与向量检索
- 用户账户与额度管理
- 支付与订阅系统

这些功能属于后续迭代，不作为 v0.1 的交付要求。

---

## 3. Phase 1 — Environment Setup & LLM Integration

### 开发目标

搭建可运行的 Python AI 应用，实现从用户输入到模型响应的完整调用流程。

### 技术选型

| 技术 | 用途 | 选择原因 |
|---|---|---|
| Python | 核心业务逻辑 | AI 应用开发生态成熟 |
| Streamlit | Web 交互界面 | 快速构建 MVP，减少前端开发成本 |
| DeepSeek API | 语言模型服务 | 支持自然语言分析与信息提取 |
| OpenAI SDK | API 客户端 | 使用 DeepSeek 的 OpenAI 兼容接口 |
| python-dotenv | 环境变量管理 | 将 API Key 与源代码分离 |

### 实现内容

- 创建 `.venv` 虚拟环境。
- 安装项目依赖。
- 配置 DeepSeek API Key。
- 通过 OpenAI SDK 创建客户端并发送模型请求。
- 使用 Streamlit 创建 JD 输入框和分析按钮。
- 实现基础结果展示。

### 技术决策

**选择 Streamlit 而非独立前后端架构**

当前主要目标是验证 AI 分析功能。独立开发前端和后端会增加工程成本，但对初期验证的价值有限。

因此优先采用 Streamlit 快速构建可交互原型。

**使用 DeepSeek API 而非自行训练模型**

项目当前主要解决自然语言技能提取问题，预训练 LLM 已具备相应的语言理解能力。

自行训练模型需要额外数据、训练资源和评估工作，在 MVP 阶段没有明确必要性。

### 阶段成果

完成基本的 AI API 调用流程，并构建初步 Web 界面。

---

## 4. Phase 2 — JD Skill Extraction & Structured Output

### 开发目标

将非结构化 JD 转换为可供后续程序处理的结构化技能数据。

### 功能设计

使用 System Prompt 定义以下分析规则：

1. 仅在 JD 明确提及岗位名称时提取 Job Title。
2. 提取 JD 中明确要求或优先考虑的技能。
3. 将技能分类为 technical、product、soft、domain、other。
4. 将要求等级分类为 required、preferred、unspecified。
5. 合并重复技能，统一技能命名。
6. 为每项技能提供 JD 原文 Evidence。
7. 避免提取明确声明为不需要的技能。

### 数据结构

```json
{
  "job_title": "AI Product Manager",
  "skills": [
    {
      "name": "Python",
      "category": "technical",
      "requirement": "required",
      "evidence": "Experience with Python"
    }
  ]
}
```

### 技术方案

采用 LLM 完成语义提取和初步技能标准化。

通过 API 的 JSON 输出模式要求返回合法 JSON，再使用 Python 解析和检查字段结构。

### 技术权衡

**为什么暂时不使用 Embedding？**

Embedding 适用于语义检索、相似内容召回等任务，但当前 MVP 的核心任务是分析单份 JD 中的技能要求。

在缺乏大规模检索需求的情况下，引入 Embedding、向量数据库和相似度排序会增加不必要的复杂度。

因此优先使用：

**LLM 技能提取 → JSON 解析 → 规则验证**

后续如果增加多岗位检索和相似岗位推荐，再评估 Embedding 是否能提升效率和召回质量。

### 当前限制

- 技能名称标准化主要依赖 Prompt。
- 模型可能遗漏隐含或复杂的技能要求。
- 不同表述可能导致技能分类不一致。
- 模型对否定句、条件要求的理解尚未经过系统测试。

---

## 5. Phase 3 — Reliability & Evidence Verification

### 开发目标

提升 LLM 输出的可处理性、可追溯性和基本可靠性，避免异常数据直接进入结果展示。

### 5.1 JSON 解析与数据验证

使用：

- `json.loads()`：将模型返回的 JSON 字符串解析为 Python 对象。
- `isinstance()`：检查字段和数据结构的类型。
- 枚举规则：验证技能类别及要求等级是否合法。
- `finish_reason`：识别模型输出是否因长度限制而中断。

### 5.2 Evidence Verification

每项技能需要提供一段 JD 原文作为支持依据。

Python 使用字符串匹配检查引用是否存在：

```python
if evidence not in jd:
    rejected_skills.append({
        "data": skill,
        "reason": "Evidence not found in original JD"
    })
    continue
```

验证结果分为：

- **Verified Quote**：Evidence 在原始 JD 中存在。
- **Needs Review**：引用不存在或字段未通过验证。

### 验证能力边界

原文存在性验证不等于语义正确性验证。

例如：

> Python experience is not required.

即使 Evidence 确实存在，模型仍可能错误地将 Python 标记为 `required`。

因此后续还需要验证：

- Evidence 是否真正支持技能结论。
- 否定要求是否被误识别。
- required 和 preferred 是否被正确区分。
- 技能是否被错误合并或重复提取。

### 5.3 API 异常处理

当前代码针对以下错误提供基本处理：

- API Key 无效。
- API 账户余额不足。
- 请求频率受限。
- 网络连接失败。
- API 服务端异常。
- JSON 解析或数据校验失败。

已实现基本 API 异常分类和用户友好错误提示，并通过 Python logging 将错误信息同时输出到终端和本地日志文件 logs/app.log。

### 5.4 发现的问题与修复

开发过程中发现 API 请求逻辑存在重复调用：

- 首次调用后再次进入重试循环。
- 重试结果没有用于后续 JSON 解析。
- 可能导致不必要的 Token 消耗。

新版代码已移除重复调用逻辑，使用单次 API 响应完成解析和验证。

该修改仍需通过最新版本的端到端测试进行确认。

### 技术权衡

**为什么暂时不增加自动重试？**

目前尚无充分数据表明输出截断或临时失败频繁发生。

增加重试可能带来额外延迟、费用及调试复杂度。

当前优先保证错误能够被正确识别和提示，再根据实际失败率决定是否增加自动重试。

**为什么不立即加入第二次 LLM 语义验证？**

第二次模型判断可能改善部分错误，但也会增加成本，而且不能保证结果一定正确。

在没有人工标注测试集之前，很难客观评估这种方案是否值得。

因此先建立评估基线，再决定是否增加语义复核。

---

## 6. Current Project Status

### 已编写的功能

- JD 文本输入和 Streamlit 界面。
- DeepSeek API 调用。
- 结构化技能提取。
- 技能类别及要求等级识别。
- JSON 解析和字段类型检查。
- Evidence 原文存在性验证。
- 未通过验证结果的单独展示。
- 基本 API 异常处理和日志。

### 尚未完成的验证

- 最新版本 `app.py` 的端到端验收。
- 技能提取的准确性和召回率。
- required、preferred、unspecified 的分类效果。
- 否定句和复杂条件的处理能力。
- 不同 JD 类型下的输出稳定性。

因此，当前版本定位为 **Initial MVP**，不能宣称已经达到生产级可靠性。

---

## 7. Next Steps

### Phase 4 — Skill Extraction Evaluation

**目标：建立第一份人工标注测试集，评估 JD 技能提取效果。**

计划：

- [ ] 准备 10 份不同类型的 JD。
- [ ] 人工标注岗位名称、技能、要求等级和原文 Evidence。
- [ ] 对比模型输出与人工标注。
- [ ] 计算技能提取 Precision、Recall 和 F1。
- [ ] 统计遗漏技能、虚构技能、分类错误和证据错误。
- [ ] 基于 Bad Cases 改进 Prompt 和验证规则。

### Phase 5 — Resume–JD Matching

**目标：判断候选人的真实经历是否支持岗位要求。**

计划：

- [ ] 解析简历中的技能和经历。
- [ ] 将简历证据与 JD 要求逐项对应。
- [ ] 设计 fully_matched、partially_matched、not_matched 和 insufficient_evidence 状态。
- [ ] 区分能力不足与简历证据不足。
- [ ] 输出可解释的匹配依据和技能差距。

### Phase 6 — JD-Tailored Resume Optimization

**目标：帮助用户基于真实经历生成更贴近目标 JD 的简历表达。**

重点功能：

**1. 可迁移能力识别**

识别过往经历中与目标岗位相关的能力，尤其支持跨行业和跨岗位转型。

**2. JD 定向改写**

根据不同 JD 的侧重点，调整已有经历的表述、排序和关键词。

**3. 招聘视角表达优化**

突出与目标岗位直接相关的行动、贡献和成果，避免泛泛而谈。

**4. 事实一致性验证**

确保改写没有引入原始经历不支持的职责、技能或数据。

预期输出不仅包括改写后的文本，还应包含：

- 原始经历。
- 推荐改写。
- 对应 JD 要求。
- 改写依据。
- 需要用户确认的事实。

### Phase 7 — Job Recommendation

**目标：根据候选人能力和职业目标推荐相关岗位。**

初期使用标准化技能匹配和规则过滤建立推荐 MVP。

当岗位数据规模扩大后，再评估：

- Embedding 语义检索。
- 向量数据库。
- Top-K 候选召回。
- LLM 重排序。
- 检索准确性和召回率。

---

## 8. Development Principles

1. **User Value First**：优先解决真实求职问题，而不是为了使用 AI 技术而增加功能。
2. **Evidence-Based Outputs**：关键分析和简历改写应有明确证据来源。
3. **Truthfulness**：不虚构候选人的工作经历、技能和项目成果。
4. **Evaluation-Driven Iteration**：通过人工标注、指标和错误案例推动优化。
5. **Cost–Quality Trade-offs**：综合考虑效果、速度、Token 成本和系统复杂度。
6. **Incremental Development**：先验证 MVP，再逐步增加匹配、改写和推荐能力。