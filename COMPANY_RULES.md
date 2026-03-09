# 一人公司协作规则（OpenClaw）

## 总则
1) 任何角色只在自己的目录内写入文件（不得改别人的目录）。
2) 任何涉及执行命令/安装依赖/部署，必须先输出「要执行的命令清单」并等待确认。
3) 所有阶段完成必须在 /root/company/tasks.json 写入：
   - deliverables（交付文件路径）
   - decisions（关键决策）
   - risks（风险与缓解）
   - log（进度日志）

## 阶段交付
- strategy：/strategy/RESEARCH.md（竞品/用户/定价/渠道）
- product：/product/PRD.md（验收标准必须可测试）
- design：/design/DESIGN.md（组件清单必须可开发）
- frontend：/frontend/README.md + 源码
- backend：/backend/README.md + 源码
- qa：/qa/TEST_REPORT.md（必须有结论：pass/fail + bug列表）
- devops：/devops/DEPLOY_LOG.md（只给出命令+步骤，不自动执行）
- acceptance：/ACCEPTANCE_REPORT.md（汇总验收）
