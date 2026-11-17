# 链路契约与踩坑

“扫码选文档→分析注入问答”链路在 QV 工程（`WsChatbot/` 公共聊天组件层）已验证过的契约。接入新工程时先定位对应物，再逐条核对；字段语义以目标版本与官方文档实测为准。

## 链路总览

```
PC 输入框「企微文档/微盘」入口
  → PC 请求 authinfo（授权三态 + 域名）
  → PC 自拼 workbench 链接渲染二维码
  → 手机企微扫码进 H5 中间页 → JSAPI 原生选文档
  → H5 submit 选择结果（驼峰字段）
  → PC 轮询 status（WAITING → SUCCESS + 文档ID列表）
  → PC 回显附件卡片（累加去重、ww-open-data 渲染文件名）
  → 发送时 job-create 只传 docJobId，不传文档正文
  → 后端读专区内容透传大模型，分析结果注入流式回答
```

## 授权：三态，不要位运算

- `authinfo` 返回 `status` 三态：`0` 未授权 / `1` 合法 / `2` 试用期已过。提示文案按三态区分。
- **不要**用企业租户标志位（如 `tenantFlag & 524288` 第 19 位）推布尔授权态：试用期已过该位仍可能是 1，且租户标志是企业维度、不含用户级授权——实测有漏判。
- 未授权提示用目标工程统一弹窗（如 `WsDialog`/`$alert`），不要裸黄色提示框；文案带文档说明链接。

## 二维码链接：前端自拼，链接三要素一起拍板

- 最终版方案：后端 `authlink` 类接口**停用**，PC 前端自行拼接工作台链接：
  `https://{authinfo返回的domain}/workbench?cid={corpId}&type=selectDoc&source={1|2}&sessionId={...}&operateId={...}`
- `source`：`1` 在线文档、`2` 微盘文件；`operateId`/`sessionId` 由调用方生成传入。
- **三联绑定教训**：`operateId` 谁生成 → workbench 业务 query 谁拼 → redirectUri/落地参数传什么格式，三件事互相依赖，必须**一次一起拍板**。本项目三者分属不同人且从未共同定论，联调时爆白屏（畸形 URL：落地路径骨架被塞进 query 参数位）。每次只改一处没用。
- 扫码后 URL 出现授权 `code` 说明 OAuth 通，先排除授权层再查参数拼装层。

## JSAPI 字段：对官方契约，不要信参考代码

| JSAPI | 返回 | 关键点 |
| --- | --- | --- |
| `selectDatazoneDoc` | `docList[].docid` | 在线文档 |
| `selectDatazoneFile` | `fileList[].fileId` | **微盘是 `fileId`，不是 `docid`**——读错字段会得到 `undefined`，H5 误判“未选择”直接关页，PC 永远 WAITING |
| `ww-open-data` 组件 | — | `type="fileName" openid={文档url}` 渲染文件标题。**JSAPI 不返回文件名**，全链路找不存在的字段是死结；openid 校验正则要放宽（url 含 `/:`） |

- 调用方式：`$configReady([...])` 鉴权 + `wx.invoke(...)` 调起，不用 `ww.register`。
- 提交字段统一驼峰：`docidList` / `wedriveFileidList`（残留下划线风格会导致后端收不到）。
- 本项目曾因早期参考代码在 `fileList` 上读 `.docid` 被沿用两周才发现——第三方参考代码逐字段对官方文档核验。

## 轮询与状态机

- `status`：`WAITING` / `SUCCESS`（大写字符串）；`WAITING` 时文档列表为 `null`；返回 `code` 是字符串 `"00000"` 不是数字——类型对照要实测，不靠猜。
- 同一轮允许多次扫码：结果**累加**并按 `pickType + id` 去重，集中在一个模块处理（QV 工程对应 `pendingWeDocs.ts`），不散落组件里。
- 发送时前端只传 `docJobId`：文档正文不进前端、不进 message、不进日志；选择结果与分析结果在后端有 TTL（如 1 小时 / 8 小时）。

## 环境与缓存踩坑

- **路径前缀**：文档表格省略、实测必带的接口前缀（本项目是 `/bff/open`），去掉会 404。凡“文档没写”的路径先实测再定。
- **localStorage 键隔离**：引导气泡等本地缓存键必须带 `{corpId}:{userId}` 后缀，全局键会导致切换员工后气泡不再显示。自动化测试页可覆盖 7 类切换场景。
- **Vue runtime patch**：QV 工程用 patch-package 注入 runtime 钩子（见工程内 `VUE_RUNTIME_PATCH.md` 思路），新工程接入前先确认是否已有同类机制，不重复造补丁。

## 跨端问题诊断法

出问题先**端到端诊断划边界**：用真实 token 直接调后端，走完整链路（健康检查 → authinfo → status 假参数 → submit 模拟 → status 回查）。全通则问题锁定在另一端，避免三方互相甩锅。本项目用它一次定位 H5 字段错误，零走弯路。

## 工程规范（QV 硬约束，违者返工）

Options API（非组合式）；request 复用统一封装（如 `@wshoto/lib-base`）并配统一错误提示；弹窗用 `WsDialog`/`WsButton`；提示走 `this.$message`；接口层与组件契约不单独开目录，并入公共聊天组件 `WsChatbot/api.ts`；不写说明书式注释、装饰分隔符与过量日志。
