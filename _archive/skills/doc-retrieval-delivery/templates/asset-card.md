# 资产卡模板

盘点“可复用资产”用。每个资产一张卡，写到位级，让后来人能直接搬，而不是一句话带过。

```markdown
# 资产卡：二维码中间页轮询（来源：需求二 qv-admin）

## 位置
- PC 弹窗：packages/CaZoneAiCustomerObserve/src/components/DatazoneDocPicker/DocPickerModal.vue
- 轮询接口层：src/components/WsChatbot/api.ts（selection/status、selection/submit）
- 结果暂存：pendingWeDocs.ts（累加去重）

## 原理
PC 渲染 workbench 链接二维码 → 手机 H5 选文档 submit → PC setInterval 轮询
status 直到 WAITING→SUCCESS → 按 pickType+id 去重累加 → 回显卡片。

## 核心代码（行号级）
```ts
// DocPickerModal.vue:startPicker —— 拼链接与起轮询
const link = buildWorkbenchUrl({ cid, type: 'selectDoc', source, sessionId, operateId });
const stop = pollStatus(operateId, { interval: 1500, timeout: 60_000 });
```

## 怎么用
- 直接搬：弹窗结构、轮询循环、去重逻辑（改组件库名即可）
- 需改：workbench 域名取目标环境 authinfo；字段名按目标后端契约核对
- 注意：微盘字段是 fileList[].fileId 不是 docid；localStorage 键带 corpId/userId 后缀

## 验证状态
需求二灰度+上线已验证；搬入新工程后需重做跨端扫码实测，不自动继承验证结论。
```

## 使用纪律

- 「怎么用」三档强制填：**直接搬 / 需改 / 注意**，含糊的资产卡等于没有。
- 核心代码给行号级引用，不给“在某个组件里”这种模糊定位。
- 验证状态如实：来源项目验证过 ≠ 新工程可用，搬入后重验。
- 资产卡指向的代码若可能随版本搬迁，标注盘点日期；使用前先确认位置仍有效。
