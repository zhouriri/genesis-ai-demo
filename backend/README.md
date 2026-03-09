# Genesis AI Backend Service (MVP)

首版后端以 FastAPI 为核心，提供前端展示所需的只读接口，便于后续扩展为真实链上/策略服务。

## 功能
- 基础健康检查与平台指标
- 策略广场接口（列表、详情、筛选参数预留）
- 组合/持仓数据、AI 活动 Feed
- Session Key 授权模拟（返回伪令牌）
- 合规/告警信息（受限地区、Session Key 额度）

## 运行
```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app:app --reload --port 8000
```

## 路由总览
| Method | Path | 描述 |
| --- | --- | --- |
| GET | /health | 存活检测 |
| GET | /stats | 平台指标（TVL、策略数等） |
| GET | /strategies | 策略列表（支持 query 筛选） |
| GET | /strategies/{strategy_id} | 策略详情 |
| GET | /portfolio/holdings | 当前持仓 |
| GET | /portfolio/activity | AI Feed / 告警 |
| POST | /session-keys | 生成 Session Key 授权模拟 |
| GET | /compliance/geo-block | 受限地区列表 |

后续可将 mock 数据替换为数据库或链上查询结果，并补充认证、Websocket 推送等能力。
