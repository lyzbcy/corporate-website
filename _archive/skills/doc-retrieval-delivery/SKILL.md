---
name: doc-retrieval-delivery
description: 把企微PC端“扫码选文档→分析注入问答”类跨端需求迁移动到同类工程。保留QV公共聊天组件契约、企微JSAPI字段语义、授权三态、轮询状态机、ww-open-data渲染、缓存隔离键等真实踩坑契约，以及契约对齐、灰度hotfix、AI辅助开发学习三套流程模板。
metadata:
  version: "1.0.0"
---

# 企微文档检索类需求交付迁移包

本包沉淀一个完整走完“需求评审→契约对齐→开发→CR整改→提测→灰度→hotfix→上线”的跨端需求的方法与契约：PC 弹二维码，手机企微 H5 调 JSAPI 选文档，PC 轮询回显附件卡片，发送时前端只传 `docJobId` 不传文档正文，分析结果注入流式问答。真实人名、内网地址、凭据、TAPD 单号、真实文档样本不随包发布；QV 目录名、组件名、DTO 字段、企微官方 API 语义保留。示例为独立重写的教学表述，不是公司源码。

## 这本技能书解决什么

跨端（PC + 移动 H5 + 后端 + 第三方平台）文档类需求最容易死在三处：

1. **契约没人拍板**——多方歧义点各自“赌”对方行为，联调才爆（本项目授权链接方案经历五次反转）。
2. **字段语义想当然**——JSAPI 返回 `fileList[].fileId` 不是 `docid`、JSAPI 根本不返回文件名、路径前缀文档省略但实测必带，全靠对官方契约。
3. **灰度后收尾失控**——反馈没有档案、遗留问题没有触发条件、多需求 PR 撞车硬合。

对应的解法在四份参考里：

| 场景 | 必读 |
| --- | --- |
| 在新工程接同样的选文档/授权/轮询链路 | [链路契约与踩坑](references/link-and-contracts.md) |
| 开工前对齐多方契约、管理待确认项 | [契约对齐方法](references/contract-alignment.md) |
| 提测、灰度、hotfix、遗留问题收口 | [灰度与hotfix交付](references/gray-and-hotfix.md) |
| 用 AI 全量实现 + 人工对照学习的方式开发 | [AI辅助开发工作流](references/ai-assisted-workflow.md) |

模板在 [templates/](templates/)：[决策总表](templates/decision-table.md)、[问题档案](templates/problem-report.md)、[资产卡](templates/asset-card.md)。

## 下载后如何用到另一个项目

1. 先读[链路契约与踩坑](references/link-and-contracts.md)，对照目标工程定位公共聊天组件、弹窗组件、request 封装、流式接口的对应物——目录可能搬迁，先查再套，不自动创建同名模块。
2. 按[契约对齐方法](references/contract-alignment.md)列出本需求的歧义点清单（谁生成什么、谁拼什么、字段叫什么），推动一次性拍板，再写代码。
3. 开发沿目标工程的 API 风格、组件库、异常处理方式实现；违反工程规范（如 Options API 硬约束、统一 request 层）即返工。
4. 提测到上线按[灰度与hotfix交付](references/gray-and-hotfix.md)走：每条反馈落问题档案、每个遗留问题带触发条件、分支沿“开发分支→release→灰度分支→master”纪律。
5. 团队想用“AI 做完整版 + 人对照手写”的学习模式时，按[AI辅助开发工作流](references/ai-assisted-workflow.md)组织 walkthrough 与对抗审查。

## 执行中的约束

- 企微官方 JSAPI 与组件（`selectDatazoneDoc`/`selectDatazoneFile`/`ww-open-data`）语义以官方文档为准，本包字段表是已验证的对照，不替代目标版本确认。
- 后端接口名、Redis key、内部服务名在不同部署可能有差异，接入时以目标环境实测为准，文档省略的路径前缀要实测。
- 本包不包含可执行脚本；所有样例需在目标工程中重写验证，样例通过不等于目标业务验收。
- 分享涉及他人时注意：包内流程模板可公开，目标工程的真实接口返回、凭据、租户数据永不入包。

## 一句话主流程

列歧义点→拍板→按契约实现→问题档案收反馈→遗留问题挂起/移交/接力→灰度→上线，全程 AI 实现与人工对照并行。
