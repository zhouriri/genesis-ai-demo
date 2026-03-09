from datetime import datetime, timedelta
from typing import List, Dict, Any


def platform_stats() -> Dict[str, Any]:
    return {
        "tvl": 152_100_000,
        "tvl_change_7d": 0.184,
        "strategy_count": 64,
        "official_strategies": 44,
        "third_party_strategies": 20,
        "execution_success": 0.992,
        "ai_alerts": 3,
    }


def strategy_list() -> List[Dict[str, Any]]:
    return [
        {
            "id": "sentient-macro-mix",
            "name": "Sentient Macro Mix",
            "source": "AI 官方",
            "risk": "平衡",
            "roi_7d": 0.084,
            "roi_30d": 0.261,
            "followers": 12400,
            "summary": "宏观事件 + 黄金/科技股对冲",
            "assets": ["黄金", "美股", "USDC"],
        },
        {
            "id": "whale-radar-x",
            "name": "Whale Radar X",
            "source": "链上数据",
            "risk": "进取",
            "roi_7d": 0.121,
            "roi_30d": 0.325,
            "followers": 8100,
            "summary": "监控 USDC 巨鲸，抢先布局加密指数",
            "assets": ["Crypto", "期货"],
        },
        {
            "id": "quant-flow-77",
            "name": "Quant Flow 77",
            "source": "技术策略",
            "risk": "稳健",
            "roi_7d": 0.042,
            "roi_30d": 0.149,
            "followers": 19300,
            "summary": "100+ 回测组合，Gamma 中性",
            "assets": ["美股", "期权"],
        },
    ]


def strategy_detail(strategy_id: str) -> Dict[str, Any] | None:
    for item in strategy_list():
        if item["id"] == strategy_id:
            detail = item.copy()
            detail.update(
                {
                    "description": "AI 分析宏观、链上与技术指标，动态调仓",
                    "fee_rate": 0.12,
                    "min_deposit": 1_000,
                    "signals": [
                        {
                            "timestamp": datetime.utcnow().isoformat() + "Z",
                            "action": "加仓",
                            "asset": "黄金",
                            "delta": 0.08,
                            "reason": "地缘风险升温",
                        }
                    ],
                }
            )
            return detail
    return None


def holdings() -> List[Dict[str, Any]]:
    return [
        {
            "asset": "NVDA Synthetic",
            "side": "long",
            "amount": 24_800,
            "pnl": 1_920,
            "status": "active",
        },
        {
            "asset": "XAU Hedge",
            "side": "long",
            "amount": 10_000,
            "pnl": 640,
            "status": "active",
        },
        {
            "asset": "BTC Basis",
            "side": "short",
            "amount": 7_500,
            "pnl": -210,
            "status": "rebalancing",
        },
    ]


def activity_feed() -> List[Dict[str, Any]]:
    now = datetime.utcnow()
    return [
        {
            "title": "AI 调仓完成",
            "time": (now - timedelta(minutes=2)).isoformat() + "Z",
            "detail": "Sentient Macro Mix 上调黄金仓位 8%",
        },
        {
            "title": "合规提醒",
            "time": (now - timedelta(minutes=18)).isoformat() + "Z",
            "detail": "Session Key 额度使用 72%，建议扩容",
        },
        {
            "title": "策略动态",
            "time": now.replace(hour=9, minute=10, second=0, microsecond=0).isoformat() + "Z",
            "detail": "Whale Radar X 捕捉 32M USDC 入金",
        },
    ]


def session_key_payload(alias: str, limit: float) -> Dict[str, Any]:
    return {
        "alias": alias,
        "limit": limit,
        "expires_at": (datetime.utcnow() + timedelta(days=7)).isoformat() + "Z",
        "token": f"sess_{alias}_{int(limit)}",
    }


def restricted_regions() -> List[str]:
    return ["US", "UK", "CA", "SG"]
