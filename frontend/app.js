const screens = document.querySelectorAll('.screen');
const navLinks = document.querySelectorAll('nav a');

navLinks.forEach(link => {
  link.addEventListener('click', (e) => {
    e.preventDefault();
    const target = link.dataset.screen;
    navLinks.forEach(l => l.classList.remove('active'));
    link.classList.add('active');
    screens.forEach(section => {
      section.classList.toggle('active', section.id === target);
    });
    window.scrollTo({ top: 0, behavior: 'smooth' });
  });
});

const strategyData = [
  {
    name: 'Sentient Macro Mix',
    tag: 'AI 官方',
    risk: '平衡',
    roi7d: '+8.4%',
    roi30d: '+26.1%',
    followers: '12.4k',
    description: '实时解析宏观事件，动态调配黄金、美股科技股与稳定币仓位。'
  },
  {
    name: 'Whale Radar X',
    tag: '链上数据',
    risk: '进取',
    roi7d: '+12.1%',
    roi30d: '+32.5%',
    followers: '8.1k',
    description: '跟踪 USDC 巨鲸充提行为，抢先配置加密指数与期货对冲。'
  },
  {
    name: 'Quant Flow 77',
    tag: '技术策略',
    risk: '稳健',
    roi7d: '+4.2%',
    roi30d: '+14.9%',
    followers: '19.3k',
    description: '基于 100+ 回测策略的动态参数调优，自动执行多周期 Gamma 中性。'
  }
];

const tableData = [
  { asset: 'NVDA Synthetic', side: 'Long', amount: '$24,800', pnl: '+$1,920', status: 'Active' },
  { asset: 'XAU Hedge', side: 'Long', amount: '$10,000', pnl: '+$640', status: 'Active' },
  { asset: 'BTC Basis', side: 'Short', amount: '$7,500', pnl: '-$210', status: 'Rebalancing' },
];

const activityFeed = [
  {
    title: 'AI 调仓完成',
    time: '2 分钟前',
    detail: 'Sentient Macro Mix 提高黄金仓位 8%，对冲中东局势风险。'
  },
  {
    title: '合规提醒',
    time: '18 分钟前',
    detail: 'Session Key 额度使用 72%，建议扩容或续约。'
  },
  {
    title: '策略动态',
    time: '今天 09:10',
    detail: 'Whale Radar X 捕捉到 32M USDC 入金，准备进场科技股篮子。'
  }
];

const strategyContainer = document.querySelector('.strategy-grid');
if (strategyContainer) {
  strategyContainer.innerHTML = strategyData.map((item) => `
    <article class="strategy-card">
      <div class="strategy-badges">
        <span class="badge">${item.tag}</span>
        <span class="badge">风险：${item.risk}</span>
      </div>
      <h3>${item.name}</h3>
      <p>${item.description}</p>
      <div class="strategy-metrics">
        <div class="metric">
          7 日收益
          <strong>${item.roi7d}</strong>
        </div>
        <div class="metric">
          30 日收益
          <strong>${item.roi30d}</strong>
        </div>
        <div class="metric">
          跟单
          <strong>${item.followers}</strong>
        </div>
      </div>
      <div class="action-btn">Start with AI</div>
    </article>
  `).join('');
}

const holdingsBody = document.querySelector('.holdings-body');
if (holdingsBody) {
  holdingsBody.innerHTML = tableData.map(row => `
    <tr>
      <td>${row.asset}</td>
      <td>${row.side}</td>
      <td>${row.amount}</td>
      <td>${row.pnl}</td>
      <td>${row.status}</td>
    </tr>
  `).join('');
}

const activityContainer = document.querySelector('.activity-list');
if (activityContainer) {
  activityContainer.innerHTML = activityFeed.map(item => `
    <div class="activity-item">
      <strong>${item.title}</strong>
      <div class="meta">${item.time}</div>
      <p>${item.detail}</p>
    </div>
  `).join('');
}
